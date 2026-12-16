from placements import *
from furniture import *
from grove import plant,addplant
from siteplan import patch
def libnorth():
 # Deep recessed glazing behind white vertical piers and a roof-lit central court.
 m=M(NORTH)
 m.box(0,0,1.981,56.7,53.4,3.898,'window')
 m.box(0,0,4.06,61.7,58.29,.681,'porcelain')
 pattern=rect(-30.4,-28.84,30.4,28.84).difference(rect(-12.8,-10.4,12.8,10.4))
 m.slab(pattern,4.,19.92,'F0EDE3','chalk')
 m.slab(pattern.buffer(.422,join_style='mitre'),23.93,.581,'roof','porcelain',False)
 m.box(0,0,23.21,26,21.7,.45,'glass2')
 for x in row(11,2.5):m.box(x,0,23.53,.137,21.66,.25,'foam')
 for y in row(7,3.4):m.box(0,y,23.54,26,.165,.24,'foam')
 for a in [0,pi,pi/2,-pi/2]:
  w=61.1 if a in (0,pi) else 57.83
  dy=28.83 if a in (0,pi) else 30.35
  with m.at(0,0,0,a):
   for x in row(14,w/14):m.box(x,-dy+.18,2.21,.573,1.14,4.41,'concrete')
   m.box(0,-dy-.096,14.06,w,.263,19.42,'window')
   for k in range(5):
    hh=4.58+k*3.848
    m.box(0,-dy-.319,hh,w,.256,.458,'gray')
    m.box(0,-dy-.269,hh+2.98,w,.082,.097,'foam')
    for j,u in enumerate(row(22,w/22)):
     m.box(u,-dy-.27,hh+1.997,w/22-.11,.141,3.43,pick(['glass','glass2','window','glass3','6595A4','6F98A6','48758A']))
     if k%2==0:m.box(u,-dy-.336,hh+2.12,.1,.117,3.81,'steel')
   for i,x in enumerate(grid(-w*.5,w*.5,23)):
    m.box(x,-dy-.771,14.16,.351 if i%2 else .69,1.696,20.244,'porcelain')
    if not i%2:m.box(x,-dy-1.551,14.081,1.81,.433,20.099,'chalk')
   for x in S:m.box(x*(w/2-.56),-dy-1.04,14.46,1.54,1.85,21.01,'white')
   m.box(0,-dy-.112,24.34,w+1.34,3.41,.63,'chalk')
   m.box(0,-dy+.15,24.86,w+.7,.152,.73,'foam')
   if a==0:
    m.box(0,-30.77,8.64,30.16,2.32,8.333,'chalk')
    glasswall(m,0,-32.013,4.25,27.94,8.02,14,'glass','silver',.133,[0,.456,.803,1])
    for xx in row(6,3.79):door(m,xx,-32.22,4.49,3.4,3.31)
    m.box(0,-33.79,9.06,32.01,4.76,1.92,'porcelain')
    m.text('深圳大学图书馆',0,-36.32,9.19,1.41,'ink','kai',.285,.171)
    m.box(0,-34.5,7.973,32.16,3.677,.284,'slate')
    for u in S:
     m.box(u*14.96,-34.12,6.11,.689,.824,4.11,'foam')
     planter(m,u*19.27,-34.,4.29,7.11,2.69,.514,'porcelain',3)
    m.box(0,-29.2,3.823,76.08,20.136,.97,'chalk')
    for u in row(12,6.3):m.box(u,-36.21,1.78,.713,.713,3.542,'foam')
    m.box(0,-37.586,1.64,32.,1.691,3.286,'slate')
    m.text('汇典楼',0,-38.504,1.85,1.07,'white','kai',.266,.118)
    for u in S:
     steps(m,u*23.15,-50.3,.143,10.451,27,.156,.413,'stone','ivory',hand=(-4.96,0,4.96))
     for j in range(27):
      m.box(u*28.392,-50.3+(j+.5)*.413,.438+(j+1)*.078,.452,.414,.594+(j+1)*.156,'ivory')
     m.box(u*15.54,-39.14,4.56,5.16,.44,.59,'stone')
    for u in row(19,1.82):m.cyl(u,-39.224,4.992,.038,1.13,'silver',7)
    for zz in [4.91,5.45]:m.box(0,-39.23,zz,34.1,.07,.082,'silver')
 for sd in S:
  # covered upper-level passage to adjacent units
  m.box(sd*38.9,-16.2,4.08,18.,5.62,.696,'foam')
  for u in [-18.95,-13.45]:m.box(sd*38.9,u,4.9,18.,.237,1.185,'chalk')
  m.box(sd*38.91,-16.25,7.89,18.8,6.15,.463,'porcelain')
  for x in row(4,5.072,sd*39.033):
   for y in [-18.82,-13.49]:m.box(x,y,3.791,.415,.401,7.63,'stone')
  m.box(sd*20.49,-17.,25.86,8.7,9.41,3.08,'foam')
  m.box(sd*20.49,-17.,27.55,9.19,9.74,.234,'roof2')
  for j in range(4):
   m.box(sd*(8.02+j*3.76),19,25.34,2.86,4.65,1.77,'concrete')
   for y in row(2,1.889,19):m.cyl(sd*(8.02+j*3.76),y,26.36,.837,.241,'slate',12)
 m.finish('汇典楼 · 图书馆北馆与架空连廊',2)
 m=M(NORTH)
 walkway(m,0,-56.83,.127,83.,39.74,2.41,'D9D7C9')
 for u in S:
  for i in range(5):
   x=u*(8.6+i*6.754)
   m.box(x,-60.1,.429,5.766,3.87,.613,'grass3')
   for xx in row(2,1.5,x):m.torus(xx,-60.113,.794,.828,.158,'porcelain','xy',24,7)
  for k in [-49.,-58.,-68.]:addplant(m,u*36.6,k,.04,1.45,'palm',lv=1)
  addplant(m,u*30,-73,.04,1.51,'tree',lv=1)
  # old stones
  m.ball(u*8.49,-47.3,1.23,(1.939,1.3,1.44),'slate',1,False,.1)
  planter(m,u*13.526,-48.83,.118,4.695,2.03,.445,'stone',0)
 for u in row(4,4.53):bench(m,u,-55.6,.14,pi,3.31)
 m.finish('汇典楼 · 阅览台阶前广场',2)
def fountain():
 b=M(FOUNTAIN)
 b.cyl(0,0,.128,15.52,.159,'grass3',96)
 for j in range(104):
  u=pi2*j/104
  b.annulus(0,0,.221,7.14,15.49,'F3E6CD',u+.00249,u+pi2/104-.00249,3)
 for r in [7.115,9.677,15.62]:b.annulus(0,0,.224,r,r+.124,'stone',n=128)
 for a in [0,pi/2,pi,-pi/4]:
  with b.at(0,0,0,a):
   L=54.077 if a in (0,-pi/4) else 36.6 if a==pi/2 else 30.24
   b.box(0,15+L/2,.14,3.34,L+.72,.094,'gravel')
   for y in np.arange(16,15+L,1.51):b.box(0,y,.195,3.398,.035,.011,'stone')
   if a==0:
    for k,y in enumerate(np.arange(20,63,6.847)):
     for sd in S:
      b.box(sd*4.381,y,.122,5.369,.372,.103,'ivory')
      b.box(sd*3.227,y+.658,.122,3.052,.215,.105,'ivory')
 b.cyl(0,0,.233,7.167,.286,'stone',128)
 b.cyl(0,0,.383,6.89,.3,'porcelain',128)
 b.cyl(0,0,.554,6.439,.076,'pond',128)
 b.torus(0,0,.596,6.481,.094,'trim','xy',120,8)
 for j in range(3):b.box(0,0,.61+.224*j,4.14-j*.504,4.14-j*.504,.243,'slate' if j!=1 else 'bronze',pi/4*(j%2))
 b.cyl(0,0,1.366,.69,.887,'bronze',20,.447)
 for u,v in ring(9):
  b.cyl(5.41*u,5.41*v,.622,.18,.631,'dark',8,.104)
  b.path([((5.41-3.23*t)*u,(5.41-3.23*t)*v,.938+6.91*t*(1-t)+.239*t) for t in grid(0,1,21)],grid(.043,.026,21),'9DDDE2',6)
  for tt in range(21):
   t=R(.54,1);b.ball((5.41-3.23*t)*u+R(-.111,.111),(5.41-3.23*t)*v+R(-.111,.111),.911+6.91*t*(1-t)+R(-.255,.343),R(.011,.047),'paper',1)
 b.finish('天人广场 · 放射铺装与水池',2)
 b=M(FOUNTAIN)
 # nested stainless-steel rings and inclined meridians
 for r,tilt,az,thick in [(2.667,.0,0,.143),(2.677,pi/2,pi*.39,.104),(2.66,pi/2,.0,.109),(2.7,1.03,2.61,.11),(2.68,1.84,2.35,.091),(1.89,pi/2,1.572,.069)]:
  mat=Matrix.Rotation(az,3,'Z')@Matrix.Rotation(tilt,3,'X')
  pts=[tuple(mat@V((r*u,r*v,0))+V((0,0,4.306))) for u,v in ring(88)]
  b.path(pts,thick,'bronze' if r!=1.89 else 'gold',10,True,True)
 b.ball(0,0,4.307,.641,'gold',3)
 b.rod((-.456,.09,1.265),(.535,-.07,7.427),.053,'bronze',9)
 b.finish('天人合一 · 浑天仪',2)
 # paths around pond, tall palms and banks of lawn
 m=M(FOUNTAIN)
 for x,y in [(-17,-4),(-7.6,-17.1),(4.23,-23.8),(15.8,-22.86),(-4.4,-22),(9.65,-26.3),(16.64,-28.17),(-4.6,-26.8),(6.7,-28.9),(-6.2,-32.4),(4.65,-34.1),(-15.7,11.5)]:
  addplant(m,x,y,.035,R(1.21,1.65),'palm',lv=1)
 # flags running along the lawn
 for i in range(12):
  t=i*pi2/12
  x=19.144+4.688*cos(t);y=36.729+4.688*sin(t);h=R(6.868,8.555)
  m.cyl(x,y,h/2,.057,h,'silver',7,.038)
  m.ball(x,y,h,.087,'silver',1)
  m.patch(lambda u,v:(x+u*.35+.129*sin(5*u+4*v)-.13,y+u*1.47,h-.29-1.953*v-.28*u+.122*cos(7*u+v)),6,4,pick(['crimson','szu','aqua','yellow','blue','jade']))
 for x,y in [(-29,42),(-23,54),(-36,39),(-31,59),(-44,56),(32,6),(36,-22),(38,-28),(46,-18),(31,46),(35,39)]:
  addplant(m,x,y,0,R(1.175,1.53),'tree',lv=1)
 for s in S:
  for j in range(6):
   x=s*(36.62-4.722*j)
   if s==1 and j<5:addplant(m,x,64.62,.05,R(.855,1.38),'tree',lv=1)
  for y in row(6,8.5,40):
   m.cyl(2.27*s,y,.547,.036,1.122,'ink',6)
   m.cyl(2.27*s,y,.986,.065,.235,'light',6)
  for x,y in [(-7,16),(-12.,12.),(19,10),(13.5,-15.55)]:
   if s==-1:continue
   m.cyl(x,y,.446,.656,.648,'white',15,.86);addplant(m,x,y,.671,.817,'bloom',3,lv=2)
 # curved, stepping-stone path across grass
 for j in range(2):
  if j==0:path=[(-24+60*u,27.2+sin(1.36*pi*u)*9.5+u*29) for u in grid(0,1,88)]
  else:path=[(17.11+17.27*sin(pi*.94*u),-31+u*58.12) for u in grid(0,1,80)]
  for u,v in zip(path,path[1:]):
   if abs(u[0])<2.21 or abs(u[1]-u[0])<2.25 and u[0]>1:continue
   m.beam((*u,.101),(*mid(u,v,.87),.101),.97,.087,'foam')
 m.finish('天人广场 · 跳石、棕榈与彩旗',2)
 b=M()
 for i in [231311761,231311762]:
  p=Polygon(W[i][1]);b.slab(p.buffer(1.715).difference(p),.061,.124,'ivory','stone',False)
  for c in [83.51,112.89,125.]:
   xy=p.exterior.interpolate(c).coords[0];addplant(b,*xy,.184,.903,'yucca')
 b.finish('天人广场 · 池畔',2)
