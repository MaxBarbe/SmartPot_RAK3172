"""Geometry search using fresh, native CST single-frequency solves (not a surrogate).

Every exported complex S11 and native solver log remains under essais/.
The search stopping condition is numerical only; mesh validation is separate.
"""
import argparse,json,math,re,subprocess,shutil
from pathlib import Path
def read_export(path):
    rows=[]
    for line in path.read_text().splitlines():
        try:
            a,b=map(float,line.split()[:2]);rows.append((a,b))
        except ValueError:pass
    rows=[r for r in rows if abs(r[0]-.868)<1e-10]
    if len(rows)!=1:raise ValueError('Expected exactly one native 868MHz sample')
    return rows[0][1]
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--root',type=Path,default=Path(__file__).parent);ap.add_argument('--pwsh',default=shutil.which('pwsh'));ap.add_argument('--passes',type=int,default=5);ap.add_argument('--iterations',type=int,default=10);ap.add_argument('--feed-x',type=float,default=52.95);ap.add_argument('--tip-trim',type=float,default=0);ap.add_argument('--prefix',default='geo');ap.add_argument('--face-port',action='store_true');ap.add_argument('--stop-gamma',type=float,default=.003);a=ap.parse_args()
    root=a.root;records=[];cache={};counter=0
    trace=root/('recherche_geometrie.json' if a.prefix=='geo' else f'recherche_{a.prefix}.json')
    def evaluate(x,t):
        nonlocal counter
        x=round(max(52.2,min(54.6,x)),6);t=round(max(-6,min(10,t)),6)
        key=(x,t,a.passes)
        if key in cache:return cache[key]
        label=f'{a.prefix}_{counter:03d}_p{a.passes}';counter+=1
        d=root/'essais'/label
        if d.exists():raise RuntimeError('Trial exists; archive prior search first')
        cmd=[a.pwsh,'-NoProfile','-File',str(root/'run_antenna.ps1'),'-FeedX',str(x),'-TipTrim',str(t),'-Passes',str(a.passes),'-Label',label]
        if a.face_port:cmd.append('-FacePort')
        p=subprocess.run(cmd,capture_output=True,text=True)
        rec={'label':label,'feed_x_mm':x,'tip_trim_mm':t,'passes_max':a.passes,'returncode':p.returncode}
        if p.returncode==0:
            g=complex(read_export(d/'S11_real.txt'),read_export(d/'S11_imaginary.txt'))
            rec.update(S11_real=g.real,S11_imag=g.imag,S11_dB=20*math.log10(abs(g)))
            print(json.dumps(rec),flush=True)
        else:
            rec['error']=p.stderr[-1500:];g=None
            print(json.dumps(rec),flush=True)
        records.append(rec);trace.write_text(json.dumps({'status':'search_not_mesh_validated','target_GHz':.868,'target_S11_dB':-30,'evaluations':records},indent=2))
        cache[key]=(g,(x,t));return cache[key]
    g,pt=evaluate(a.feed_x,a.tip_trim)
    if g is None:raise RuntimeError('Initial solve failed')
    for iteration in range(a.iterations):
        x,t=pt
        if abs(g)<a.stop_gamma:break
        gx,px=evaluate(x+(.15 if x<54.4 else -.15),t)
        gt,pt2=evaluate(x,t+(1 if t<9 else -1))
        if gx is None or gt is None:break
        dx=(gx-g)/(px[0]-x);dt=(gt-g)/(pt2[1]-t)
        det=dx.real*dt.imag-dt.real*dx.imag
        if abs(det)<1e-10:break
        sx=(-g.real*dt.imag+dt.real*g.imag)/det
        st=(-dx.real*g.imag+g.real*dx.imag)/det
        scale=max(1,abs(sx)/.5,abs(st)/3)
        accepted=False
        for alpha in [1,.5,.25]:
            gn,pn=evaluate(x+alpha*sx/scale,t+alpha*st/scale)
            if gn is not None and abs(gn)<abs(g):
                g,pt=gn,pn;accepted=True;break
        if not accepted:break
    good=[r for r in records if 'S11_dB' in r]
    best=min(good,key=lambda r:r['S11_dB'])
    result={'status':'geometry_search_complete_mesh_validation_required','target_met_on_search_mesh':best['S11_dB']<=-30,'best_trial':best,'evaluations':records}
    trace.write_text(json.dumps(result,indent=2));print(json.dumps(result['best_trial']),flush=True)
if __name__=='__main__':main()
