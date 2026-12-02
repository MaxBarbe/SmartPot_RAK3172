import json,math,bisect,re,argparse
from pathlib import Path
def load(p):
    out=[]
    for line in p.read_text().splitlines():
        try:f,v=map(float,line.split()[:2]);out.append((f,v))
        except ValueError:pass
    return out
def analyse(d):
    d=Path(d);s=json.loads((d/'etat.json').read_text(encoding='utf-8-sig'))
    if s['solver_return']!=1:return s
    r=load(d/'S11_real.txt');im=load(d/'S11_imaginary.txt');db=load(d/'S11_magnitudedb.txt')
    assert len(r)==len(im)==len(db)>1
    g=[complex(x,y) for (f,x),(fi,y) in zip(r,im)]
    assert max(abs(f-fi) for (f,x),(fi,y) in zip(r,im))<1e-10
    errors=[abs(20*math.log10(abs(z))-v) for z,(_,v) in zip(g,db)]
    assert max(errors)<.0001,'Native S11 exports inconsistent'
    i=bisect.bisect_left([f for f,v in r],.868)
    a=(.868-r[i-1][0])/(r[i][0]-r[i-1][0]);at=g[i-1]*(1-a)+g[i]*a
    j=min(range(len(g)),key=lambda i:abs(g[i]));z=50*(1+at)/(1-at)
    log=(d/'journal_CST.log').read_text(errors='replace')
    s.update(S11_at_868_dB=20*math.log10(abs(at)),S11_at_868_real=at.real,S11_at_868_imag=at.imag,Z_at_868_ohm=[z.real,z.imag],minimum_sampled={'frequency_MHz':r[j][0]*1000,'S11_dB':20*math.log10(abs(g[j]))},samples=len(r),native_complex_vs_dB_max_error=max(errors),energy_criterion_met='Steady state energy criterion met' in log,spatial_convergence_demonstrated=False)
    (d/'analyse.json').write_text(json.dumps(s,indent=2),encoding='utf8')
    return s
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('trial',type=Path);a=ap.parse_args();print(json.dumps(analyse(a.trial),indent=2))
