"""Modular mesh construction in metres, east/north/up. Front points to local -Y."""
from math import *
import os,random,time,itertools,glob,sys,math,functools
import bpy, mathutils, numpy as np
from mathutils import Vector as V, Matrix, Quaternion
import shapely as shp
from shapely.geometry import Polygon,Point,LineString,box as rect,MultiPolygon
from shapely.affinity import rotate as rotate2,translate as offset2
from shapely.ops import unary_union
import mapbox_earcut as ear
from functools import lru_cache as cache
from contextlib import contextmanager
from collections import defaultdict
from studio import material,scene,coll,log,move,linear,add_parent
pi2=2*pi
D=radians
rnd=random.Random(1983)
R=rnd.uniform
pick=rnd.choice
rand=rnd.random
S=(-1,1)
def cl(v,a=0,b=1):return min(max(v,a),b)
def lerp(a,b,t):return a+(b-a)*t
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def scalept(a,s):return tuple(v*s for v in a)
def mid(a,b,t=.5):return tuple(x+(y-x)*t for x,y in zip(a,b))
def polar(r,a):return r*cos(a),r*sin(a)
def rot(x,y,a):return (x*cos(a)-y*sin(a),x*sin(a)+y*cos(a))
def rot3(p,a):return (*rot(p[0],p[1],a),p[2])
def wh(p,f=(0,0,0,0)):
 x,y=rot(*p[:2],f[3]);return (x+f[0],y+f[1],p[2]+f[2])
def frame(f,c=(0,0,0),a=0):return (*wh(c,f),a+f[3])
def grid(a,b,n):return [a+(b-a)*i/(n-1) for i in range(n)] if n>1 else [(a+b)/2]
def row(n,p,c=0):return [c+p*(i-(n-1)*.5) for i in range(n)]
def arc(cx,cy,r,a=0,b=pi2,n=48,z=None):
 return [(cx+cos(t)*r,cy+sin(t)*r)+((z,) if z!=None else ()) for t in grid(a,b,n+1)]
def owrect(f,x,y,w,h):return Polygon([wh((x+u*w*.5,y+v*h*.5,0),f)[:2] for u,v in ((-1,-1),(1,-1),(1,1),(-1,1))])
def strip(p,w):return LineString(p).buffer(w/2,cap_style='flat',quad_segs=4,join_style='round')
def parts(shape):
 if shape.is_empty:return
 if shape.geom_type=='Polygon':yield shape
 elif hasattr(shape,'geoms'):
  for p in shape.geoms:yield from parts(p)
def lineparts(shape):
 if shape.is_empty:return
 if shape.geom_type in ('LineString','LinearRing'):yield shape
 elif hasattr(shape,'geoms'):
  for p in shape.geoms:yield from lineparts(p)
def triangles(p):
 polys=[p.exterior,*p.interiors];rs=[len(b.coords)-1 for b in polys]
 points=np.array([xy[:2] for b in polys for xy in list(b.coords)[:-1]],dtype=np.float64)
 ind=ear.triangulate_float64(points,np.cumsum(rs,dtype=np.uint32))
 return points.tolist(),ind.reshape((-1,3)).tolist()
@cache(maxsize=128)
def ring(n,rot=0):return [(cos(i*pi2/n+rot),sin(i*pi2/n+rot)) for i in range(n)]
@cache(maxsize=12)
def icobase(lev):
 import bmesh
 bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=lev,radius=1.0);bm.verts.index_update()
 a=[tuple(v.co) for v in bm.verts];b=[tuple(v.index for v in f.verts) for f in bm.faces];bm.free()
 return a,b
@cache(maxsize=128)
def ringsides(n,cap=True):
 out=[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]
 if cap:out.extend([tuple(reversed(range(n))),tuple(range(n,2*n))])
 return out
cube_faces=((3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7))
ORIGIN=(0.,0.,0.,0.)
class M:
 def __init__(self,f=ORIGIN):
  self.verts=[];self.faces=[];self.idx=[];self.mats={};self.smooth=[];self.f=f;self.o=ORIGIN
 def __len__(self):return len(self.faces)
 def __bool__(self):return True
 def index(self,m):
  if m not in self.mats:self.mats[m]=len(self.mats)
  return self.mats[m]
 def pos(self,x=0,y=0,z=0):return wh(wh((x,y,z),self.o),self.f)
 def world(self,x=0,y=0,z=0,a=0):return (*self.pos(x,y,z),self.f[3]+self.o[3]+a)
 @contextmanager
 def at(self,x=0,y=0,z=0,a=0):
  old=self.o
  self.o=frame(old,(x,y,z),a)
  try:yield self
  finally:self.o=old
 def raw(self,vs,fs,m,smooth=False):
  j=len(self.verts)
  if self.o!=ORIGIN:
   ox,oy,oz,oa=self.o;c=cos(oa);s=sin(oa)
   self.verts.extend([(ox+c*x-s*y,oy+s*x+c*y,oz+z) for x,y,z in vs])
  else:self.verts.extend(vs)
  if smooth:self.smooth.extend(range(len(self.faces),len(self.faces)+len(fs)))
  self.faces.extend([tuple(j+i for i in face) for face in fs])
  if isinstance(m,(list,tuple)):self.idx.extend(self.index(mi) for mi in m)
  else:self.idx.extend([self.index(m)]*len(fs))
 def face(self,vs,m,smooth=False):self.raw(vs,[tuple(range(len(vs)))],m,smooth)
 def box(self,x,y,z,w,d,h,m,a=0):
  if w<=0 or h<=0 or d<=0:return
  u=w*.5;v=d*.5;g=h*.5
  if a:
   c,s=cos(a),sin(a);corners=[(x+c*i-s*j,y+c*j+s*i) for i,j in ((-u,-v),(u,-v),(u,v),(-u,v))]
  else:corners=[(x-u,y-v),(x+u,y-v),(x+u,y+v),(x-u,y+v)]
  self.raw([(i,j,k) for k in (z-g,z+g) for i,j in corners],cube_faces,m)
 def slab(self,poly,z,h,m,side=None,base=True):
  if isinstance(poly,(list,tuple)):poly=Polygon(poly)
  for p in parts(poly):
   if p.area<1e-6:continue
   verts,faces=triangles(p);self.raw([(x,y,z+h) for x,y in verts],faces,m)
   if h>0:
    if base:self.raw([(x,y,z) for x,y in verts],[f[::-1] for f in faces],side or m)
    for r in [p.exterior,*p.interiors]:
     xy=list(r.coords)[:-1];n=len(xy)
     fs=ringsides(n,False)
     if (r.is_ccw and r is not p.exterior and r!=p.exterior) or (not r.is_ccw and r==p.exterior):fs=[f[::-1] for f in fs]
     self.raw([(x,y,k) for k in (z,z+h) for x,y in xy],fs,side or m)
 def polyXZ(self,poly,y,d,m):
  if isinstance(poly,(list,tuple)):poly=Polygon(poly)
  for p in parts(poly):
   xy,fs=triangles(p)
   self.raw([(x,y,z) for x,z in xy],fs,m)
   if d>0:
    self.raw([(x,y+d,z) for x,z in xy],[f[::-1] for f in fs],m)
    for i,r in enumerate([p.exterior,*p.interiors]):
     pts=list(r.coords)[:-1];n=len(pts)
     fs=ringsides(n,False)
     if r.is_ccw==(i==0):fs=[q[::-1] for q in fs]
     self.raw([(x,k,z) for k in (y,y+d) for x,z in pts],fs,m)
 def cyl(self,x,y,z,r,h,m,n=16,r2=None,smooth=True,a=0):
  if r2==None:r2=r
  if h<=0:return
  pts=ring(n,a)
  self.raw([(x+v*i,y+v*j,k) for v,k in [(r,z-h*.5),(r2,z+h*.5)] for i,j in pts],ringsides(n),m,False)
  if smooth:self.smooth.extend(range(len(self.faces)-n-2,len(self.faces)-2))
 def ball(self,x,y,z,r,m,lev=2,smooth=True,jig=0,a=0):
  v,f=icobase(lev)
  if isinstance(r,(list,tuple,np.ndarray)):u,w,h=r
  else:u=w=h=r
  if jig:v=[scalept(p,R(1-jig,1+jig)) for p in v]
  if a:
   c,s=cos(a),sin(a)
   self.raw([(x+u*i*c-w*j*s,y+u*i*s+w*j*c,z+h*k) for i,j,k in v],f,m,smooth)
  else:self.raw([(x+u*i,y+w*j,z+h*k) for i,j,k in v],f,m,smooth)
 def rod(self,P,Q,r,m,n=8,r2=None,smooth=True,cap=True):
  d=V(Q)-V(P)
  if d.length_squared<1e-11:return
  d.normalize()
  u=d.cross(V((0,0,1) if abs(d.z)<.97 else (1,0,0))).normalized()
  v=d.cross(u);r2=r if r2==None else r2
  verts=[(x+t*(u.x*c+v.x*s),y+t*(u.y*c+v.y*s),z+t*(u.z*c+v.z*s)) for (x,y,z),t in ((P,r),(Q,r2)) for c,s in ring(n)]
  self.raw(verts,ringsides(n,cap),m,False)
  if smooth:self.smooth.extend(range(len(self.faces)-n-2*int(cap),len(self.faces)-2*int(cap)))
 def beam(self,P,Q,w,h,m):
  d=V(Q)-V(P)
  if d.length_squared<1e-10:return
  d.normalize();u=d.cross(V((0,0,1) if abs(d.z)<.97 else (1,0,0))).normalized()
  v=d.cross(u);u*=w*.5;v*=h*.5
  self.raw([tuple(V(t)+i*u+j*v) for t in (P,Q) for i,j in ((-1,-1),(1,-1),(1,1),(-1,1))],cube_faces,m)
 def path(self,points,r,m,n=6,smooth=True,loop=False):
  if len(points)<2:return
  if (V(points[0])-V(points[-1])).length<1e-5:points=points[:-1];loop=True
  npt=len(points)
  if npt<2:return
  verts=[];faces=[];old=None
  for i,p in enumerate(points):
   delta=(V(points[(i+1)%npt] if loop or i+1<npt else p)-V(points[i-1] if loop or i>0 else p)).normalized()
   if old is None or abs(delta.dot(old))>.995:
    u=delta.cross(V((0,0,1) if abs(delta.z)<.98 else (1,0,0))).normalized()
   else:u=(old-delta*delta.dot(old)).normalized()
   v=delta.cross(u);old=u
   rad=r[i] if isinstance(r,(list,tuple)) else r
   verts.extend([(p[0]+rad*(u.x*c+v.x*s),p[1]+rad*(u.y*c+v.y*s),p[2]+rad*(u.z*c+v.z*s)) for c,s in ring(n)])
   if i<npt-1 or loop:
    b=i*n;e=((i+1)%npt)*n
    faces.extend([(b+j,b+(j+1)%n,e+(j+1)%n,e+j) for j in range(n)])
  self.raw(verts,faces,m,smooth)
 def torus(self,x,y,z,r,t,m,plane='xy',n=40,k=6,a=0):
  def point(c,s):
   if plane=='xy':return (x+r*c,y+r*s,z)
   u,v=rot(r*c,0,a+(pi/2 if plane=='yz' else 0))
   return (x+u,y+v,z+r*s)
  self.path([point(c,s) for c,s in ring(n)],t,m,k,True,True)
 def annulus(self,x,y,z,r1,r2,m,a=0,b=pi2,n=64):
  pts=[(x+r*cos(t),y+r*sin(t),z) for t in grid(a,b,n+1) for r in (r1,r2)]
  self.raw(pts,[(i,i+1,i+3,i+2) for i in range(0,n*2,2)],m)
 def rectround(self,x,y,z,w,d,h,r,m,res=3):
  self.slab(rect(x-w/2+r,y-d/2+r,x+w/2-r,y+d/2-r).buffer(r,quad_segs=res),z-h/2,h,m)
 def patch(self,fn,n,k,m,smooth=True,flip=False):
  vs=[fn(i/n,j/k) for i in range(n+1) for j in range(k+1)]
  fs=[(t,t+k+1,t+k+2,t+1) for i in range(n) for j in range(k) for t in [i*(k+1)+j]]
  self.raw(vs,[f[::-1] for f in fs] if flip else fs,m,smooth)
 def text(self,txt,x,y,z,H,m,style='cn',space=.05,depth=.02,a=0,stretch=1,outline=0):
  glyphs=[glyph(t,style) for t in txt]
  w=sum(g[1]+space for g in glyphs)-space
  left=-w*.5
  with self.at(x,y,z,a):
   for polys,adv in glyphs:
    for poly in polys:
     if outline:poly=poly.buffer(outline,quad_segs=1)
     vs,fs=triangles(poly)
     verts=[((u+left)*H*stretch,0,(v-.5)*H) for u,v in vs]
     self.raw(verts,fs,m)
     if depth>0:
      for ix,ringp in enumerate([poly.exterior,*poly.interiors]):
       pts=list(ringp.coords)[:-1];N=len(pts);faces=ringsides(N,False)
       if ringp.is_ccw==(ix==0):faces=[f[::-1] for f in faces]
       self.raw([((u+left)*H*stretch,q,(v-.5)*H) for q in (0,depth) for u,v in pts],faces,m)
    left+=adv+space
 def finish(self,name,col,bevel=0,parent=None,hidden=False):
  if not self.faces:return
  assert len(self.faces)==len(self.idx),(name,len(self.faces),len(self.idx))
  me=bpy.data.meshes.new(name)
  me.from_pydata(self.verts,[],self.faces)
  for mat in self.mats:me.materials.append(material(mat))
  if len(self.mats)>1:me.polygons.foreach_set('material_index',np.asarray(self.idx,dtype=np.int32))
  if self.smooth:
   sm=np.zeros(len(self.faces),dtype=np.bool_);sm[self.smooth]=True;me.polygons.foreach_set('use_smooth',sm)
  me.update()
  if hidden:return me
  ob=put(me,name,col,self.f,parent=parent)
  if bevel:
   mod=ob.modifiers.new('柔化边缘','BEVEL');mod.width=bevel;mod.segments=2;mod.limit_method='ANGLE';mod.harden_normals=True
   mod=ob.modifiers.new('平滑法线','WEIGHTED_NORMAL');mod.keep_sharp=True
  return ob
def put(mesh,name,col,f=ORIGIN,s=1,parent=None):
 ob=bpy.data.objects.new(name,mesh);coll(col).objects.link(ob)
 if parent:ob.parent=parent
 ob.location=f[:3];ob.rotation_euler[2]=f[3] if len(f)>3 else 0
 ob.scale=(s,s,s) if isinstance(s,(float,int)) else s
 return ob
def empty(name,col,f=ORIGIN,parent=None):
 ob=put(None,name,col,f,parent=parent);ob.empty_display_size=.2;return ob
def ico_obj(name,col,p,r,m):
 b=M((*p,0));b.ball(0,0,0,r,m);return b.finish(name,col)
from fontTools.ttLib import TTFont
from fontTools.pens.basePen import BasePen
@cache(None)
def getfont(style):
 loc={'cn':('/System/Library/Fonts/Hiragino Sans GB.ttc',2),'song':('/System/Library/Fonts/Supplemental/Songti.ttc',0),'en':('/System/Library/Fonts/Avenir Next.ttc',0),'kai':((glob.glob('/System/Library/AssetsV2/*/*/AssetData/Kaiti.ttc') or [''])[0],0),'num':('/System/Library/Fonts/Supplemental/DIN Alternate Bold.ttf',0)}[style]
 if os.getenv('CAMPUS_FONT'):loc=(os.environ['CAMPUS_FONT'],0)
 ff=TTFont(loc[0],fontNumber=loc[1],lazy=True)
 return ff,ff.getGlyphSet(),ff.getBestCmap(),ff['head'].unitsPerEm
class PolyPen(BasePen):
 def __init__(self,gs):super().__init__(gs);self.contours=[]
 def _moveTo(self,p):self.path=[p]
 def _lineTo(self,p):self.path.append(p)
 def _curveToOne(self,q,r,s):
  p=self.path[-1]
  for t in (.25,.5,.75,1):
   self.path.append(tuple((1-t)**3*a+3*t*(1-t)**2*b+3*t*t*(1-t)*c+t**3*d for a,b,c,d in zip(p,q,r,s)))
 def _qCurveToOne(self,q,r):
  p=self.path[-1]
  for t in (.333333,.666667,1):self.path.append(tuple((1-t)**2*a+2*t*(1-t)*b+t*t*c for a,b,c in zip(p,q,r)))
 def _closePath(self):
  if len(self.path)>=3:self.contours.append(self.path)
 def _endPath(self):self._closePath()
@cache(None)
def glyph(ch,style):
 ff,gs,cm,em=getfont(style);nm=cm.get(ord(ch))
 if not nm:
  if style!='cn':return glyph(ch,'cn')
  return [],.5
 pen=PolyPen(gs);gs[nm].draw(pen)
 advance=ff['hmtx'][nm][0]/em
 norm=.71 if style in ('en','num') else .92
 offset=.14 if style in ('cn','song','kai') else 0
 area=Polygon()
 for c in pen.contours:
  poly=Polygon([(x/em/norm,(y/em+offset)/norm) for x,y in c])
  if not poly.is_valid:poly=poly.buffer(0)
  area=area.symmetric_difference(poly)
 return list(parts(area.simplify(.0012))),advance/norm
