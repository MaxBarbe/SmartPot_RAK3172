"""Modèle coloré dérivé des maillages réels, sans retouche d'image."""
from pathlib import Path
import xml.etree.ElementTree as E,zipfile,json,struct
import numpy as np
D=Path(__file__).parent
ns={'m':'http://schemas.microsoft.com/3dmanufacturing/core/2015/02'}
def read(path):
 z=zipfile.ZipFile(path);return E.fromstring(z.read('3D/3dmodel.model'))
r=read(D/'Terre_plante_STEMMA4026.3mf');res=r.find('m:resources',ns);mat=res.find('m:basematerials',ns);build=r.find('m:build',ns)
# Pot original, aucune déformation : seule sa couleur et son orientation d'affichage changent.
pot=read(D.parent/'Pot_fleur/Pot_fleur.3mf').find('.//m:object',ns)
idx=len(mat);E.SubElement(mat,'base',{'name':'Pot terre cuite','displaycolor':'#B86D48FF'})
pot.set('id','100');pot.set('pid','1');pot.set('pindex',str(idx));pot.set('name','Pot_original_terre_cuite');res.append(pot);E.SubElement(build,'item',{'objectid':'100'})
with zipfile.ZipFile(D/'SmartPot_scene_couleur.3mf','w',zipfile.ZIP_DEFLATED) as z:
 z.writestr('3D/3dmodel.model',E.tostring(r,encoding='utf-8',xml_declaration=True))
 src=zipfile.ZipFile(D/'Terre_plante_STEMMA4026.3mf')
 for name in ['[Content_Types].xml','_rels/.rels']:z.writestr(name,src.read(name))
colors=[b.attrib['displaycolor'][:7] for b in mat];objs=[]
for o in res.findall('m:object',ns):
 v=np.array([[float(p.attrib[a]) for a in ('x','y','z')] for p in o.findall('.//m:vertex',ns)])
 f=np.array([[int(t.attrib[a]) for a in ('v1','v2','v3')] for t in o.findall('.//m:triangle',ns)])
 objs.append((o.attrib.get('name','Objet'),colors[int(o.attrib['pindex'])],v,f))
# GLB standard, Y vertical, mètres.
g={'asset':{'version':'2.0','generator':'SmartPot - geometry-derived colors'},'scene':0,'scenes':[{'nodes':[]}],'nodes':[],'meshes':[],'materials':[],'buffers':[{}],'bufferViews':[],'accessors':[]};binary=bytearray()
def buf(a,target,component,typ):
 while len(binary)%4:binary.append(0)
 off=len(binary);raw=a.tobytes();binary.extend(raw);vi=len(g['bufferViews']);g['bufferViews'].append({'buffer':0,'byteOffset':off,'byteLength':len(raw),'target':target});ai=len(g['accessors']);ac={'bufferView':vi,'componentType':component,'count':len(a),'type':typ}
 if typ=='VEC3':ac.update(min=a.min(axis=0).tolist(),max=a.max(axis=0).tolist())
 g['accessors'].append(ac);return ai
for name,col,v,f in objs:
 pos=np.column_stack((v[:,1],v[:,0]-6.770767,v[:,2]-62.881866)).astype('<f4')/1000
 # Above mapping swaps X/Y: reverse winding to retain outward normals.
 face=f[:,[0,2,1]].astype('<u4');mi=len(g['materials']);rgb=[int(col[i:i+2],16)/255 for i in (1,3,5)];g['materials'].append({'name':name,'pbrMetallicRoughness':{'baseColorFactor':rgb+[1],'metallicFactor':0,'roughnessFactor':.85},'doubleSided':True})
 pa=buf(pos,34962,5126,'VEC3');ia=buf(face.reshape(-1),34963,5125,'SCALAR');idx=len(g['meshes']);g['meshes'].append({'name':name,'primitives':[{'attributes':{'POSITION':pa},'indices':ia,'material':mi}]});g['nodes'].append({'name':name,'mesh':idx});g['scenes'][0]['nodes'].append(idx)
g['buffers'][0]['byteLength']=len(binary)
js=json.dumps(g,separators=(',',':')).encode();js+=b' '*((-len(js))%4);binary+=b'\0'*((-len(binary))%4)
(D/'SmartPot_scene_couleur.glb').write_bytes(struct.pack('<III',0x46546C67,2,12+8+len(js)+8+len(binary))+struct.pack('<II',len(js),0x4E4F534A)+js+struct.pack('<II',len(binary),0x004E4942)+binary)
# Rendu orthographique des triangles avec normales interpolées et tampon de profondeur.
from PIL import Image
W,H=1000,1200
canvas=np.empty((H,W,3),float);canvas[:]=[244,241,235];depth=np.full((H,W),-np.inf)
az,el=np.deg2rad(35),np.deg2rad(18)
right=np.array([-np.sin(az),np.cos(az),0]);up=np.array([-np.sin(el)*np.cos(az),-np.sin(el)*np.sin(az),np.cos(el)]);toward=np.array([np.cos(el)*np.cos(az),np.cos(el)*np.sin(az),np.sin(el)])
rot=np.array([right,up,toward]);light=np.array([-.45,-.55,.8]);light/=np.linalg.norm(light)
scale=3.65
for name,col,v,f in objs:
 vv=np.column_stack((v[:,1],v[:,2]-62.881866,v[:,0]-6.770767));norm=np.zeros_like(vv)
 for tri in f:
  a,b,c=vv[tri];n=np.cross(b-a,c-a);n/=max(np.linalg.norm(n),1e-12)
  for j in tri:norm[j]+=n
 norm/=np.maximum(np.linalg.norm(norm,axis=1)[:,None],1e-12)
 cam=(vv-[0,0,120])@rot.T;xy=np.column_stack((W/2+cam[:,0]*scale,H/2-cam[:,1]*scale));rgb=np.array([int(col[j:j+2],16) for j in (1,3,5)])
 for tri in f:
  pp=xy[tri];zz=cam[tri,2];nn=norm[tri];xmin,ymin=np.maximum(np.floor(pp.min(axis=0)).astype(int),[0,0]);xmax,ymax=np.minimum(np.ceil(pp.max(axis=0)).astype(int),[W-1,H-1])
  if xmax<xmin or ymax<ymin:continue
  yy,xx=np.mgrid[ymin:ymax+1,xmin:xmax+1];a,b,c=pp;den=(b[1]-c[1])*(a[0]-c[0])+(c[0]-b[0])*(a[1]-c[1])
  if abs(den)<1e-10:continue
  wa=((b[1]-c[1])*(xx-c[0])+(c[0]-b[0])*(yy-c[1]))/den;wb=((c[1]-a[1])*(xx-c[0])+(a[0]-c[0])*(yy-c[1]))/den;wc=1-wa-wb;z=wa*zz[0]+wb*zz[1]+wc*zz[2];sl=depth[ymin:ymax+1,xmin:xmax+1];mask=(wa>=-1e-6)&(wb>=-1e-6)&(wc>=-1e-6)&(z>sl)
  normals=wa[...,None]*nn[0]+wb[...,None]*nn[1]+wc[...,None]*nn[2];normals/=np.maximum(np.linalg.norm(normals,axis=-1)[...,None],1e-12);shade=.50+.50*np.abs(normals@light)
  patch=canvas[ymin:ymax+1,xmin:xmax+1];patch[mask]=(shade[...,None]*rgb)[mask];sl[mask]=z[mask]
Image.fromarray(np.uint8(np.clip(canvas,0,255))).save(D/'SmartPot_couleur.png')
print('3MF, GLB et rendu colorés créés')
