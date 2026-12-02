"""Export the user-selected GEO010 reference as a KiCad footprint.

No modification of any KiCad board. The CST port is not exported as copper.
"""
import json,uuid,hashlib,argparse
from pathlib import Path
def uid():return str(uuid.uuid4())
def n(v):return f'{v:.9f}'.rstrip('0').rstrip('.') or '0'
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--repo',type=Path,required=True);a=ap.parse_args();root=a.repo
    param_data=json.loads((root/'CST/ANTENNE_GEO010_REFERENCE/modeles/Antenne_GEO010_REFERENCE/Model/Parameters.json').read_text(encoding='utf-8-sig'))
    params={p['name']:float(p['value']) for p in param_data['parameters']}
    assert params['feed_length']==7
    best={'source':'user_selected_geo_010_p5_temporal_run_2026_12_02','feed_x_mm':params['feed_x'],'tip_trim_mm':params['tip_trim'],'S11_at_868_dB':-8.983609817137255,'minimum_sampled_dB':-41.629691,'minimum_sampled_GHz':.87370002,'mesh_cells':30240,'validation':'not_mesh_converged'}
    fx=best['feed_x_mm'];trim=best['tip_trim_mm'];fy=58.4
    rects=[('Court_circuit_IFA',50.499999,51.546391,50.5,60.5),('Alimentation',fx-.5,fx+.5,51.4,58.4),('Branche_interieure',55.482817,56.579037,53.5,58.05),('Extremite_ouverte',55.482818,69.534364-trim,53.5,54.55),('Brin_superieur',50.499999,79.499999,50.5,51.5),('Brin_inferieur',55.482817,79.499999,57,58.05),('Brin_droit',78.403779,79.499999,50.5,58.05)]
    out=root/'ANTENNE_KICAD/GEO010';lib=out/'SmartPot_Antenne_GEO010.pretty';lib.mkdir(parents=True,exist_ok=True)
    name='IFA_GEO010_REFERENCE_A_VALIDER'
    lines=[f'(footprint "{name}"','  (version 20240108)','  (generator "pcbnew")','  (layer "F.Cu")','  (descr "User-selected GEO010: native TD minimum -41.63dB at873.70MHz; S11at868MHz about-8.98dB. NOT mesh-converged. Pad1RF pad2GND intentional IFA short.")','  (tags "antenna IFA 868MHz provisional net-tie")','  (attr smd exclude_from_pos_files exclude_from_bom)','  (net_tie_pad_groups "1,2")',f'  (fp_text reference "A1" (at 0 4.7) (layer "F.Fab") (effects (font (size 1 1) (thickness 0.15))))',f'  (fp_text value "{name}" (at 10 5.9) (layer "F.Fab") hide (effects (font (size 1 1) (thickness 0.15))))']
    pads=[]
    def pad(number,x0,x1,y0,y1,zone_connect):
        x=(x0+x1)/2-fx;y=(y0+y1)/2-fy;w=x1-x0;h=y1-y0
        lines.append(f'  (pad "{number}" smd rect (at {n(x)} {n(y)}) (size {n(w)} {n(h)}) (layers "F.Cu" "F.Mask") (zone_connect {zone_connect}) (uuid "{uid()}"))')
        pads.append({'number':str(number),'rect_global_kicad_mm':[x0,x1,y0,y1],'center_local_mm':[x,y],'size_mm':[w,h]})
    # First pad is the routing anchor at the bottom of the physical feed strip.
    pad(1,fx-.5,fx+.5,58.2,58.4,0)
    for label,x0,x1,y0,y1 in rects:pad(1,x0,x1,y0,y1,0)
    pad(2,50.499999,51.546391,60.3,61.8,2)
    # Keep every plane out of the antenna, including the RF routing corridor.
    full=[(50,50),(80,50),(80,60.5),(50,60.5)]
    # Tracks/vias may approach pad1 through a 1.3mm-wide corridor only.
    notched=[(50,50),(80,50),(80,60.5),(fx+.65,60.5),(fx+.65,58.4),(fx-.65,58.4),(fx-.65,60.5),(50,60.5)]
    for layer in ['F.Cu','In1.Cu','In2.Cu','B.Cu']:
        for label,poly,tracks,vias in [('RF_NO_PLANES',full,'allowed','allowed'),('RF_KEEP_CLEAR',notched,'not_allowed','not_allowed')]:
            pts=' '.join(f'(xy {n(x-fx)} {n(y-fy)})' for x,y in poly)
            lines.extend([f'  (zone (net 0) (net_name "") (layer "{layer}") (uuid "{uid()}") (name "{label}") (hatch edge 0.5)', '    (connect_pads (clearance 0)) (min_thickness 0.25)',f'    (keepout (tracks {tracks}) (vias {vias}) (pads allowed) (copperpour not_allowed) (footprints allowed))','    (fill (thermal_gap 0.5) (thermal_bridge_width 0.5))',f'    (polygon (pts {pts})))'])
    # Reference ground boundary is a drawing only, never a conductor or port.
    lines.extend([f'  (fp_line (start {n(50-fx)} 2.1) (end {n(80-fx)} 2.1) (stroke (width 0.1) (type dash)) (layer "Dwgs.User") (uuid "{uid()}"))', '  (fp_text user "GND reference: Y=+2.1mm" (at 13 3.8) (layer "Dwgs.User") (effects (font (size 0.8 0.8) (thickness 0.12))))',f'  (fp_rect (start {n(49.8-fx)} -8.6) (end {n(80.2-fx)} 3.6) (stroke (width 0.05) (type solid)) (fill none) (layer "F.CrtYd") (uuid "{uid()}"))',')'])
    p=lib/(name+'.kicad_mod');p.write_text('\n'.join(lines)+'\n',encoding='utf8')
    manifest={'status':'importable_geometry_candidate_RF_NOT_validated','footprint':p.name,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'source_trial':best,'origin_global_KiCad_mm':[fx,fy],'local_axes':'KiCad X right, Y down; do not mirror on top layer','RF_pin':'1','GND_pin':'2','net_tie':'1,2: intentional IFA DC short','pad_rectangles':pads,'reference_support_global_mm':{'X':[50,80],'Y':[50,110],'thickness':.8},'reference_ground_global_mm':{'X':[50,80],'Y':[60.5,110]},'physical_feed_port_gap_mm':2.1,'CST_port_exported_as_copper':False,'target_minus30_or_minus40_validated':False,'native_KiCad_open_and_DRC_tested':False,'checks_required':['Open footprint in KiCad and review rule areas for configured board layers','Assign RF to1 and GND to2; preserve net-tie declaration','Review physical RF feed route and ground connection; no fabricated port bridge','Re-simulate integrated board: full-board stackup and routing differ from isolated antenna']}
    (out/'geometrie_et_brochage.json').write_text(json.dumps(manifest,indent=2,ensure_ascii=False),encoding='utf8')
    print(p)
if __name__=='__main__':main()
