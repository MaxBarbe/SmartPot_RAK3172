"""Décor illustratif en mm, repère natif Shapr3D du pot : hauteur X."""
from pathlib import Path
import math,zipfile,xml.etree.ElementTree as E
D=Path(__file__).parent
objects=[]
def add(name,color,v,f): objects.append((name,color,v,f))
def frustum(name,color,x0,x1,r0,r1,cy=0,cz=62.881866,n=64):
 v=[(x,cy+r*math.cos(2*math.pi*i/n),cz+r*math.sin(2*math.pi*i/n)) for x,r in [(x0,r0),(x1,r1)] for i in range(n)]
 v += [(x0,cy,cz),(x1,cy,cz)]; f=[]
 for i in range(n):
  j=(i+1)%n;f += [(i,j,n+j),(i,n+j,n+i),(2*n,j,i),(2*n+1,n+i,n+j)]
 add(name,color,v,f)
def box(name,color,x0,x1,y0,y1,z0,z1):
 v=[(x,y,z) for x in (x0,x1) for y in (y0,y1) for z in (z0,z1)]
 f=[(0,1,3),(0,3,2),(4,6,7),(4,7,5),(0,4,5),(0,5,1),(2,3,7),(2,7,6),(0,2,6),(0,6,4),(1,5,7),(1,7,3)]
 add(name,color,v,f)
frustum('Terre illustrative','#69432C',28,94,34,63)
frustum('Tige centrale','#39783B',93,238,2.4,1.1)
# Feuilles en volumes lenticulaires, pointues, sans modèle tiers.
for k in range(9):
 a=k*2.39996; h=111+k*12; length=48+9*math.sin(k); rise=22
 axis=(math.cos(a),math.sin(a)); side=(-math.sin(a),math.cos(a));v=[]; n=16
 for layer in (-1,1):
  for i in range(n+1):
   t=i/n;w=12*math.sin(math.pi*t);r=length*t
   for s in (-1,1):
    v.append((h+rise*t+9*math.sin(math.pi*t)+layer*.65*math.sin(math.pi*t),axis[0]*r+side[0]*w*s,62.881866+axis[1]*r+side[1]*w*s))
 m=2*(n+1);f=[]
 for i in range(n):
  q=2*i;f += [(q,q+2,q+3),(q,q+3,q+1),(m+q,m+q+3,m+q+2),(m+q,m+q+1,m+q+3)]
  f += [(q,m+q,m+q+2),(q,m+q+2,q+2),(q+1,q+3,m+q+3),(q+1,m+q+3,m+q+1)]
 f += [(0,1,m+1),(0,m+1,m),(2*n,m+2*n,m+2*n+1),(2*n,m+2*n+1,2*n+1)]
 add('Feuille_%02d'%k,'#4A923E' if k%2 else '#2E7138',v,f)
# Enveloppe simplifiée : 76.2 x 14 x 7mm, capteur vertical, tête hors terre.
box('STEMMA_4026_PCB_illustratif','#183F27',45,121.2,28,42,62.081866,63.681866)
box('STEMMA_4026_JST_illustratif','#E8E2CD',113.2,121.2,28,42,63.681866,69.081866)
box('STEMMA_4026_CI_illustratif','#24282B',105,111,32,38,63.681866,65.1)
ns='http://schemas.microsoft.com/3dmanufacturing/core/2015/02';E.register_namespace('',ns)
r=E.Element('{%s}model'%ns,{'unit':'millimeter','xml:lang':'fr-FR'});res=E.SubElement(r,'resources');mat=E.SubElement(res,'basematerials',{'id':'1'})
build=E.SubElement(r,'build')
for i,(name,col,v,f) in enumerate(objects):
 E.SubElement(mat,'base',{'name':name,'displaycolor':col+'FF'})
 o=E.SubElement(res,'object',{'id':str(i+2),'type':'model','name':name,'pid':'1','pindex':str(i)})
 mesh=E.SubElement(o,'mesh');vs=E.SubElement(mesh,'vertices');ts=E.SubElement(mesh,'triangles')
 for p in v:E.SubElement(vs,'vertex',{a:str(b) for a,b in zip(('x','y','z'),p)})
 for p in f:E.SubElement(ts,'triangle',{a:str(b) for a,b in zip(('v1','v2','v3'),p)})
 E.SubElement(build,'item',{'objectid':str(i+2)})
with zipfile.ZipFile(D/'Terre_plante_STEMMA4026.3mf','w',zipfile.ZIP_DEFLATED) as z:
 z.writestr('3D/3dmodel.model',E.tostring(r,encoding='utf-8',xml_declaration=True))
 z.writestr('[Content_Types].xml','<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>')
 z.writestr('_rels/.rels','<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
print('Scene créée :',len(objects),'objets')
# STL compatible avec l'import Shapr3D ; le 3MF conserve les couleurs hors Shapr3D.
import struct
tri=[]
for name,col,v,f in objects:
 for t in f:
  A,B,C=[v[j] for j in t];ab=[B[j]-A[j] for j in range(3)];ac=[C[j]-A[j] for j in range(3)];n=[ab[1]*ac[2]-ab[2]*ac[1],ab[2]*ac[0]-ab[0]*ac[2],ab[0]*ac[1]-ab[1]*ac[0]];l=math.sqrt(sum(q*q for q in n))
  if l>1e-8:tri.append(([q/l for q in n],A,B,C))
with (D/'Terre_plante_STEMMA4026.stl').open('wb') as out:
 out.write(b'SmartPot illustrative soil plant STEMMA4026'.ljust(80,b' '));out.write(struct.pack('<I',len(tri)))
 for n,A,B,C in tri:out.write(struct.pack('<12fH',*n,*A,*B,*C,0))
