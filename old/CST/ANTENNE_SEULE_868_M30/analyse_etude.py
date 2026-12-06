"""Summarise native CST exports; no predicted/constructed S11 samples."""
import json,math,re,csv,argparse
from pathlib import Path
def load(path):
    out=[]
    for line in path.read_text().splitlines():
        try:f,v=map(float,line.split()[:2]);out.append((f,v))
        except ValueError:pass
    return out
def analyse(d):
    s=json.loads((d/'etat.json').read_text(encoding='utf-8-sig'))
    logpath=d/s['label']/'Result/Model.log'
    if not logpath.exists():logpath=d/'journal_CST.log'
    log=logpath.read_text(errors='replace') if logpath.exists() else ''
    cells=re.findall(r'Number of mesh cells\s*:\s*(\d+)',log)
    delta=re.findall(r'All S-Parameters\s*:\s*([\d.eE+-]+)',log)
    s['mesh_cells']=int(cells[-1]) if cells else None
    s['last_adaptation_delta_S']=float(delta[-1]) if delta else None
    s['max_passes_warning']='maximum number of passes is reached' in log
    s['licence_limit_failure']='licensed for up to' in log
    if s['solver_return']!=1:return s
    real=load(d/'S11_real.txt');imag=load(d/'S11_imaginary.txt');db=load(d/'S11_magnitudedb.txt')
    assert len(real)==len(imag)==len(db)>0
    curve=[]
    for (f,r),(fi,i),(fd,v) in zip(real,imag,db):
        assert abs(f-fi)<1e-10 and abs(f-fd)<1e-10
        g=complex(r,i);calc=20*math.log10(abs(g))
        assert abs(calc-v)<2e-5,'Native magnitude inconsistent with complex export'
        curve.append((f,g,calc))
    exact=[v for v in curve if abs(v[0]-.868)<1e-9]
    assert len(exact)==1, 'Target sample must actually be present'
    f,g,v=exact[0];z=50*(1+g)/(1-g)
    s.update(S11_real=g.real,S11_imag=g.imag,S11_dB=v,Z_real_ohm=z.real,Z_imag_ohm=z.imag,target_met_on_this_mesh=v<=-30,samples=len(curve),minimum_sampled={'GHz':min(curve,key=lambda r:r[2])[0],'dB':min(curve,key=lambda r:r[2])[2]})
    return s
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--root',type=Path,default=Path(__file__).parent);a=ap.parse_args();root=a.root
    search=json.loads((root/'recherche_geometrie.json').read_text());best=search['best_trial']
    runs=[analyse(d) for d in sorted((root/'essais').iterdir()) if (d/'etat.json').exists()]
    same=[r for r in runs if abs(r['feed_x_mm']-best['feed_x_mm'])<1e-8 and abs(r['tip_trim_mm']-best['tip_trim_mm'])<1e-8]
    same=[r for r in same if r['label'].startswith('controle') or r['label']==best['label']]
    valid=[r for r in same if r['solver_return']==1]
    gamma_diffs=[abs(complex(x['S11_real'],x['S11_imag'])-complex(y['S11_real'],y['S11_imag'])) for x,y in zip(sorted(valid,key=lambda r:r['passes_max']),sorted(valid,key=lambda r:r['passes_max'])[1:])]
    converged=len(valid)>=3 and gamma_diffs and max(gamma_diffs)<.001 and not any(r['licence_limit_failure'] for r in same)
    report={'scope':'isolated IFA radiator, support and reference ground only; no electronic PCB routing','frequency_GHz':.868,'reference_ohm':50,'objective':'Best physically credible S11 at868MHz; initial target-30dB, user now requests-40dB or better if achievable','stretch_objective_S11_dB':-40,'geometry_search_best':best,'same_geometry_mesh_controls':same,'mesh_gamma_differences':gamma_diffs,'mesh_convergence_demonstrated':bool(converged),'minus30_dB_validated':bool(converged and all(r['target_met_on_this_mesh'] for r in valid)),'minus40_dB_validated':bool(converged and all(r['S11_dB']<=-40 for r in valid)),'all_runs':runs}
    (root/'bilan_etude.json').write_text(json.dumps(report,indent=2,ensure_ascii=False),encoding='utf8')
    out=root/'figures';out.mkdir(exist_ok=True)
    import matplotlib;matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle
    fig,ax=plt.subplots(figsize=(8,4))
    evaluated=[r for r in runs if r['label'].startswith('geo_') and r['solver_return']==1]
    ax.plot(range(1,len(evaluated)+1),[r['S11_dB'] for r in evaluated],'o-',label='Calculs CST, maillage de recherche')
    ax.axhline(-30,color='red',ls='--',label='Consigne −30 dB')
    ax.set(xlabel='Essai géométrique',ylabel='S11 à 868 MHz (dB)',title='Antenne seule — essais non validés en convergence')
    ax.grid(alpha=.25);ax.legend(fontsize=8);fig.tight_layout();fig.savefig(out/'recherche_S11.png',dpi=180);plt.close(fig)
    x=best['feed_x_mm'];t=best['tip_trim_mm']
    rects=[(50,-110,30,49.5),(50.499999,-60.5,1.046392,10),(x-.5,-58.4,1,7),(55.482817,-58.05,1.09622,4.55),(55.482818,-54.55,14.051546-t,1.05),(50.499999,-51.5,29,1),(55.482817,-58.05,24.017182,1.05),(78.403779,-58.05,1.09622,7.55)]
    fig,ax=plt.subplots(figsize=(11,4.8));ax.add_patch(Rectangle((50,-64),30,14,facecolor='#e5eddb'))
    for x0,y0,w,h in rects:ax.add_patch(Rectangle((x0,y0),w,h,facecolor='#bd732f',edgecolor='#5d380d',lw=.6))
    ax.plot([x,x],[-58.3,-60.75],color='#c51d2d',lw=2,marker='o',ms=4)
    ax.annotate('Port 50 Ω\nentre alimentation et masse',xy=(x,-59.5),xytext=(58,-62),arrowprops={'arrowstyle':'->'},fontsize=9)
    ax.annotate(f'Extrémité raccourcie de {t:.4f} mm',xy=(69.534364-t,-54),xytext=(63,-52.6),arrowprops={'arrowstyle':'->'},fontsize=9)
    ax.text(65,-63.7,'Masse de référence (elle se poursuit jusqu’à Y = −110 mm)',ha='center',fontsize=8)
    ax.set(xlim=(49.5,80.5),ylim=(-64.5,-49.5),xlabel='X (mm)',ylabel='Y (mm)',title='Géométrie du candidat — schéma, pas une capture CST');ax.set_aspect('equal');fig.tight_layout();fig.savefig(out/'geometrie_et_port.png',dpi=180);plt.close(fig)
    sweep=root/'essais'/'balayage_candidat'
    if (sweep/'S11_real.txt').exists():
        r=load(sweep/'S11_real.txt');im=load(sweep/'S11_imaginary.txt')
        fig,ax=plt.subplots(figsize=(8,4))
        ax.plot([f*1000 for f,v in r],[20*math.log10(abs(complex(rv,iv))) for (_,rv),(_,iv) in zip(r,im)],label='CST — candidat, convergence non démontrée')
        ax.axhline(-30,color='red',ls='--',label='Cible initiale −30 dB');ax.axhline(-40,color='purple',ls='--',label='Nouvelle cible −40 dB');ax.axvline(868,color='grey',ls=':');ax.set(xlabel='Fréquence (MHz)',ylabel='S11 (dB)',title='Antenne seule — balayage du candidat');ax.grid(alpha=.25);ax.legend(fontsize=8);fig.tight_layout();fig.savefig(out/'S11_candidat.png',dpi=180);plt.close(fig)
        with (root/'S11_candidat.csv').open('w',newline='') as h:
            w=csv.writer(h);w.writerow(['frequency_Hz','S11_real','S11_imag','S11_dB'])
            for (f,rv),(fi,iv) in zip(r,im):w.writerow([f*1e9,rv,iv,20*math.log10(abs(complex(rv,iv)))])
        with (root/'S11_candidat.s1p').open('w') as h:
            h.write('! Derived from native CST complex exports; mesh convergence NOT demonstrated\n# GHz S RI R 50\n')
            for (f,rv),(_,iv) in zip(r,im):h.write(f'{f:.9g} {rv:.12g} {iv:.12g}\n')
    print(json.dumps({k:v for k,v in report.items() if k!='all_runs'},indent=2))
if __name__=='__main__':main()
