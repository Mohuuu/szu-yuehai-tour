from kit import *
from foliage import spray
# Each tree silhouette is built once and instanced. Precalculated spacing lets
# the same garden be edited directly in the viewport as real named point meshes.
clumps=defaultdict(list);cachemeshes={}
crowns=[
 ['42794A','50874F','65A356','72AE5A','96BF57','A9CA6C'],
 ['226855','2E7E57','388E5E','53A764','79B661','AACD70'],
 ['316A43','3E864F','57984D','62A74D','86BC57','A3CE68'],
 ['4D824B','62944E','77A643','96BC50','A9CE5E','C6DA76'],
 ['2A6750','377F53','459458','68A953','8EC35A','B5D06C'],
 ['43744A','56904C','659F53','7CA953','A1C263','BBD879'],
 ['1F6E54','2D8057','4D9360','68A256','7DB557','9DC862'],
 ['588044','689142','79AB4A','8FB64F','A5CC5A','B6D36B']]
flowerpal=[['5B7940','739843','AF4675','DF6098','F492AE','FFB7BA'],['446B48','4D9758','AE6AA3','D676B6','EB9EC7','FABFD2'],['3B7442','6B923B','CE4536','F15D3D','F5883F','FFC968'],['7B4162','9F2E63','C83373','EB4682','FC6898','FF8FBC']]
def crown(m,x,y,z,r,ht,colors,level=1,blossom=False):
 leafcolors=colors
 base=2 if blossom else int(R(.55,2.4))
 m.ball(x,y,z,(r,r*.95,ht),leafcolors[base],2,True,.13)
 lobes=8 if level==0 else 14
 for j in range(lobes):
  a=j*2.39996;u=R(.55,.85);e=R(-.34,.65) if j<lobes-3 else R(.65,.94)
  px=x+r*u*cos(a)*sqrt(1-e*e);py=y+r*u*sin(a)*sqrt(1-e*e);pz=z+ht*e
  radius=R(.38,.66)*r
  ix=max(0,min(5,round(1.5+e*2.3+R(-1.05,1.05))))
  if blossom:ix=min(5,max(2,ix+1))
  m.ball(px,py,pz,(radius,radius*R(.77,1.1),radius*ht/r*R(.9,1.15)),leafcolors[ix],2 if level else 1,True,.20)
  spray(m,px,py,pz,radius,radius*ht/r,colors,ix,level,a,e,blossom)
  if level:
   for k in range(6 if level==1 else 11):
    b=R(0,pi2);jz=R(-.32,1.04);rad=R(.15,.43)*radius;dist=R(.72,1.04)*radius*sqrt(max(.05,1-jz*jz))
    qx=px+cos(b)*dist;qy=py+sin(b)*dist;qz=pz+ht/r*jz*radius
    col=leafcolors[cl(ix+(1 if jz>0 else 0)+pick([-1,0,0,1]),2 if blossom else 0,5)]
    m.ball(qx,qy,qz,(rad,rad,rad*.81),col,1,True,.23)
    if level>1 and k<6:
     for l in range(5):
      th=R(0,pi2);dx=cos(th)*rad;dy=sin(th)*rad;bz=qz+R(-.35,.85)*rad
      sz=R(.04,.12)*r;t=th+pi*.5
      m.face([(qx+dx,qy+dy,bz),(qx+dx*1.2+cos(t)*sz*.5,qy+dy*1.2+sin(t)*sz*.5,bz+sz*.4),(qx+dx+cos(th)*sz*1.4,qy+dy+sin(th)*sz*1.4,bz+sz),(qx+dx*1.2-cos(t)*sz*.5,qy+dy*1.2-sin(t)*sz*.5,bz+sz*.26)],col)
def broadleaf(k,lv=0,flower=False):
 m=M();colors=(flowerpal[k%len(flowerpal)] if flower else crowns[k%8])
 h=R(3.3,4.2);r=R(.28,.39);dx=R(-.45,.45);dy=R(-.42,.42);wood=pick(['bark','775440','756450','6C533F'])
 m.path([(0,0,-.15),(0,0,.64),(dx*.5,dy*.5,h*.65),(dx,dy,h),(dx+.12,dy,6.6)],[r*1.7,r,r*.89,r*.74,r*.32],wood,8)
 if lv:
  for a in grid(0,pi2,7)[:-1]:m.rod((cos(a)*r*3,sin(a)*r*3,-.06),(.1*dx,.1*dy,1),r*.43,wood,6,r*.64)
 width=R(1.88,2.62)
 count=4 if lv==0 else 6
 for j in range(count):
  ang=j*pi2/count+.25+R(-.2,.2)
  L=width*R(.62,1.2)
  px=L*cos(ang)+dx;py=L*sin(ang)+dy;u=R(5.3,6.7)
  q=mid((dx,dy,h-R(0,1.3)),(px,py,u),.66)
  m.path([(dx*.8,dy*.8,h-R(.1,1.7)),(q[0],q[1],q[2]-.54),(px,py,u)], [r*.67,r*.47,r*.15],wood,7)
  if lv:
   for a in S:
    m.rod((q[0],q[1],q[2]-.54),(px+cos(ang+1.25*a),py+sin(ang+1.25*a),u+.33),.09,wood,6,.036)
  crown(m,px,py,u,R(1.43,2.15),R(1.35,1.89),colors,lv,flower)
 crown(m,dx,dy,R(7.0,7.7),R(2.16,2.85),R(1.76,2.45),colors,lv,flower)
 return m
def palm(k=0,lv=1):
 m=M();h=R(7.5,10.8);dx,dy=R(-.39,.39),R(-.45,.45)
 def pos(u):return dx*u**1.7,dy*u**1.7,h*u
 m.path([(0,0,-.13),pos(.05),pos(.2),pos(.66),pos(.88),pos(1.)],[.37,.26,.21,.18,.21,.18],'8B795F',10)
 if lv:
  for u in grid(.1,.93,31):m.rod(pos(u),pos(u+.0042),.237-.054*u,'AD9D80',9)
 m.rod(pos(.89),pos(1.055),.275,'779141',10,.17)
 for j in range(8):
  a=R(0,pi2);m.ball(dx+.18*cos(a),dy+.18*sin(a),h-.13+R(-.18,.14),(.14,.14,.22),pick(['A68549','8B633B','797A41']),1,True)
 for j in range(19):
  a=j*2.39996+R(-.18,.18);f=j/18;L=R(2.8,3.85)*(1-.45*f**3)
  tip=-2.56+4.95*f+R(-.27,.28);w=R(.35,.56)
  mat=pick(['357B48','448F50','589C4A','709E40'] if f<.6 else ['5EAB46','74AC4F','93B94F','81B456'])
  with m.at(dx,dy,h-.36+.68*f,a):
   def spine(u):return (L*u,.18*sin(u*4+f*12)*u,tip*u+4.82*u*(1-u))
   m.path([spine(u) for u in grid(0,1,9)],grid(.068,.012,9),'859F4B',5)
   T=15 if lv else 7
   for sd in S:
    for k in range(T):
     t=.08+.9*k/T;v=t+.9/T
     def edge(u,e):
      x,y,z=spine(u);r=w*sin(pi*(u*.91+.037))**.55*e
      return (x+r*(.43+.3*u),y+sd*r,z-r*(.55+u*.5))
     shade=mat if k%4!=1 else pick([mat,'569446','87B75A'])
     m.face([edge(t,0),edge(t+.01,1),edge(v,.93),edge(v,0)][::(-sd)],shade)
 return m
def shrub(k,l,flower):
 m=M();p=(flowerpal[k%4] if flower else crowns[k%8]);p0=p[0]
 for j in range(7):
  x=R(-.42,.42);y=R(-.34,.34);z=R(.28,.56)
  m.ball(x,y,z,(.55,.43,.41),pick(p[:3]),2,True,.22)
  if l:
   for a in range(20):
    dx,dy=polar(R(.17,.58),R(0,pi2))
    u=x+dx;v=y+dy;h=z+sqrt(max(0,.23-(dx**2+dy**2)*.66))*.81+R(-.038,.069)
    if flower and rand()<.64:
     col=pick(p[2:]);m.ball(u,v,h,(.09,.088,.075),col,1,True,.19)
     if l>1:
      for k in range(3):
       q=k*pi*2/3;m.ball(u+.062*cos(q),v+.062*sin(q),h+.045,(.063,.044,.04),pick(p[3:]),1,True,.2,q)
      m.ball(u,v,h+.078,.023,'cream',1)
    else:m.ball(u,v,h,(.133,.071,.082),pick(p[:3] if flower else p[2:]),1,True,.2,R(0,pi))
 return m
def yucca(k):
 m=M()
 for j in range(33):
  a=2.39996*j;u=R(.5,.95);h=R(.35,1.24);w=R(.045,.125);mat=pick(['5A873C','61863A','84AB4A','8EB442','61853E'])
  with m.at(0,0,.0,a):
   m.patch(lambda s,t:(u*s**1.3,(t-.5)*w*2*sin(pi*s)**.67,h*(1.63*s-s*s*.86)-abs(t-.5)*.058*sin(s*pi)),5,2,mat)
 return m
def cache_mesh(cl,idx,lv):
 key=cl,idx,lv
 if key not in cachemeshes:
  state=rnd.getstate();rnd.seed(9721+idx*174+lv*160+sum(map(ord,cl)))
  if cl in ('tree','flower'):m=broadleaf(idx,lv,cl=='flower')
  elif cl=='palm':m=palm(idx,lv)
  elif cl in ('hedge','bloom'):m=shrub(idx,lv,cl=='bloom')
  else:m=yucca(idx)
  name={'tree':'细叶榕','flower':'花树','palm':'王棕','hedge':'绿篱','bloom':'簕杜鹃','yucca':'龙舌兰'}[cl]+'%02d.%d'%(idx+1,lv)
  cachemeshes[key]=m.finish(name,11,hidden=True)
  rnd.setstate(state)
 return cachemeshes[key]
def plant(x,y,z=0,s=1,kind='tree',k=None,lv=0,a=None):
 if k is None:k=rnd.randrange({'tree':8,'palm':3,'flower':3,'hedge':4,'bloom':4,'yucca':2}[kind])
 if a==None:a=R(0,pi2)
 clumps[(kind,k,lv)].append(((x,y,z),a,(s,s,s) if isinstance(s,(float,int)) else tuple(s)))
def addplant(m,x,y,z,s,kind='tree',k=None,lv=1,a=None):plant(*m.pos(x,y,z),s,kind,k,lv,None if a==None else m.world()[3]+a)
def instancegroup(me,points,name,co):
 # Native, live Geometry Nodes instances avoid a heavy outliner.
 mesh=bpy.data.meshes.new(name+' · 点位');mesh.from_pydata([p[0] for p in points],[],[])
 arr=mesh.attributes.new(name='size',type='FLOAT_VECTOR',domain='POINT')
 arr.data.foreach_set('vector',np.array([p[2] for p in points],np.float32).ravel())
 arr=mesh.attributes.new(name='direction',type='FLOAT_VECTOR',domain='POINT')
 arr.data.foreach_set('vector',np.array([(0.,0.,p[1]) for p in points],np.float32).ravel())
 mesh.update();obj=put(mesh,name,co)
 proto=bpy.data.objects.new('样本 · '+me.name,me)
 # Referenced via Object Info only, so the source never appears at (0,0).
 mod=obj.modifiers.new('实景布植 · '+name,'NODES')
 group=bpy.data.node_groups.new('布植 · '+name,'GeometryNodeTree');mod.node_group=group
 for k in ['INPUT','OUTPUT']:group.interface.new_socket(name='Geometry',in_out=k,socket_type='NodeSocketGeometry')
 def node(kind,x,y):
  n=group.nodes.new(kind);n.location=x,y;return n
 inp=node('NodeGroupInput',-430,150);out=node('NodeGroupOutput',370,140)
 info=node('GeometryNodeObjectInfo',-460,-30)
 info.inputs['Object'].default_value=proto;info.inputs['As Instance'].default_value=True
 inst=node('GeometryNodeInstanceOnPoints',70,119)
 lk=group.links.new;lk(inp.outputs[0],inst.inputs['Points']);lk(info.outputs['Geometry'],inst.inputs['Instance'])
 for i,(at,name) in enumerate([('size','Scale'),('direction','Rotation')]):
  n=node('GeometryNodeInputNamedAttribute',-170,-230+160*i)
  n.data_type='FLOAT_VECTOR';n.inputs['Name'].default_value=at;lk(n.outputs['Attribute'],inst.inputs[name])
 lk(inst.outputs[0],out.inputs[0])
 return obj
def prune():
 from placements import sitebuilt,water,zones,owrect
 from places import ZIWEI,GYM,STARS
 import siteplan
 # Automatically remove trees where supplementary buildings overlie the botanical map.
 mask=unary_union([*siteplan.spare,sitebuilt.buffer(-.02),owrect(STARS,33.,0,20.7,23.1),siteplan.bridgeaxis.buffer(4.3)])
 shp.prepare(mask)
 for key,pts in clumps.items():
  if key[0] in ('tree','flower','palm'):
   clumps[key]=[(p,a,s) for p,a,s in pts if p[2]>.26 or not shp.contains_xy(mask,p[0],p[1])]
def flush():
 prune()
 log('绿植布点',sum(map(len,clumps.values())),'共',len(clumps),'种')
 for (cl,k,l),pts in clumps.items():
  me=cache_mesh(cl,k,l);name=me.name+' · %d 株'%len(pts)
  if len(pts)>5:instancegroup(me,pts,name,11)
  else:
   for p,a,s in pts:put(me,me.name,11,(*p,a),s=s)
