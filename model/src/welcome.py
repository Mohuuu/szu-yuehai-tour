from placements import *
from furniture import *
from grove import plant,addplant
def schoolname():
 # stone marker in the central lawn looking onto Nanhai boulevard
 b=M(LIDE)
 b.box(0,21.17,.199,17.22,5.106,.338,'stone')
 b.rectround(0,21.17,.419,16.89,4.763,.279,.45,'grass')
 b.box(0,21.29,.826,14.915,1.629,.67,'concrete')
 b.box(0,21.354,2.36,14.774,1.372,2.803,'E6DFD1')
 b.box(0,21.354,3.822,14.806,1.395,.139,'ivory')
 for x in row(8,1.831):b.box(x,20.663,2.36,.015,.013,2.734,'stone')
 b.text('深圳大学',0,20.582,2.777,1.756,'szu','kai',.627,.181)
 b.text('SHENZHEN   UNIVERSITY',0,20.588,1.445,.337,'bronze','en',.339,.063)
 for u in S:
  for ix in range(3):addplant(b,u*(7.6+.466*ix),21.16,.5,1.22,'yucca',lv=1)
  for i in range(2):
   for x in row(6,1.23,4.221*u):addplant(b,x,19.68+.53*i,.43,.796,'bloom',(3 if i==0 else 0),2)
  for x in row(4,1.62,3.89*u):
   b.box(x,19.811,.72,.41,.46,.365,'slate')
   b.box(x,20.02,.898,.368,.113,.316,'light')
 b.finish('立德门 · 深圳大学校名石',1,.026)
def gate():
 # silver twin pylons folded from staggered fins, framed with bougainvillea
 b=M(LIDE)
 b.box(0,-5.5,.071,34.2,49.126,.07,'asphalt')
 for x in row(3,6.1):
  for y in row(4,6.67,-15.):b.box(x,y,.122,.102,3.067,.012,'line')
 for u in S:
  for ix in row(6,1.21,u*6.99):b.box(ix,-9,.129,.58,4.55,.011,'white')
  for j in range(3):
   x=u*(11.224+j*1.71);z=13.362+1.48*j
   b.box(x,.864*j,z/2,1.946,3.07,z,'roof2')
   b.box(x,-1.541+.864*j,z/2,1.886,.11,z,'silver')
   for t in np.arange(.16,z,.213):b.box(x,-1.651+.864*j,t,1.89,.129,.166,'D4D7D2')
   for sd in S:b.box(x+sd*.879,.875*j,z/2,.143,3.16,z+.141,'trim')
   b.box(x,.86*j,z,1.989,3.257,.127,'foam')
  # lower curving wall fins
  for k in range(31):
   x=15.63+k*.309;h=3.081+8.8*exp(-.67*(x-15.63))
   b.box(u*x,1.56,h/2,.321,1.71,h,'steel')
   b.box(u*x,.651,h/2,.298,.117,h,'foam')
   if k<30:b.beam((u*x,.749,h),(u*(x+.309),.749,3.081+8.8*exp(-.67*(x+.309-15.63))),.19,.139,'white')
  # pass gate and cantilevered sunshades
  b.box(12.37*u,0,1.954,4.36,4.51,3.876,'slate')
  b.box(12.48*u,-2.323,2.322,3.95,.237,1.54,'glass')
  b.box(12.33*u,-2.49,1.416,4.26,.481,.201,'stone')
  b.box(11.347*u,-.06,4.067,6.91,7.921,.53,'foam')
  b.box(11.347*u,-.06,3.751,6.67,7.76,.106,'gray')
  b.box(10.89*u,-2.246,1.846,1.172,1.026,3.691,'porcelain')
  for i,ch in enumerate('深圳大学'):b.text(ch,u*10.933,-2.815,3.189-i*.811,.741,'ink','kai',.02,.035)
  b.text('立德门',u*13.064,-2.458,.785,.464,'dark','cn',.148,.041)
  b.box(11.1*u,-5.57,.172,3.94,2.416,.169,'concrete')
  b.box(17.7*u,-.67,.122,12.83,11.28,.133,'paver')
  for v in [-4.3,3.08]:
   for xx in [8.84,9.73]:b.cyl(u*xx,v,.596,.086,1.052,'silver',12);b.cyl(u*xx,v,.915,.091,.11,'szu',12)
  planter(b,17.69*u,-3.663,.146,5.762,2.056,.57,'stone',3,lv=2)
  for j in range(4):
   addplant(b,u*(19.64+j*.95),-.746+.429*j,.18,R(.68,.974),'flower',3,2)
  for j in range(10):
   addplant(b,u*R(21.4,29),R(2,24),-.05,R(.89,1.37),'tree',lv=1)
  for k in range(7):
   addplant(b,u*R(16.64,22.53),R(-18,-6),.0,R(.65,1.26),'hedge',lv=1)
  for j in range(10):
   addplant(b,u*R(20.2,28.53),R(-18.11,-5),-.01,R(.753,1.49),'tree',lv=1)
  streetlight(b,15.88*u,-15.37,.092,pi*.5,6.29)
  streetlight(b,14.67*u,8.21,.125,-u*pi*.5,6.29)
  b.box(u*7.63,0,.319,.751,7.32,.309,'stone')
  for v in row(5,1.415):
   b.cyl(u*7.63,v,.743,.081,1.041,'steel',8);b.cyl(u*7.63,v,1.041,.086,.132,'yellow',8)
 for u in S:
  b.rectround(u*2.43,0,.26,1.031,7.347,.39,.49,'concrete')
  b.box(u*2.43,-.55,1.052,.801,1.36,1.29,'foam')
  b.box(u*2.43,-.55,1.66,.81,1.4,.269,'blue')
  b.box(u*2.43,-1.241,1.003,.49,.045,.6,'glass3')
  for k in [-2.42,1.69]:b.cyl(u*2.43,k,.917,.081,1.073,'silver',10)
  # lifted striped entrance arm
  for j in range(12):b.cyl(u*2.43,-.55,1.93+j*.316,.039,.317,'white' if j%2 else 'crimson',8)
 b.finish('立德门 · 双侧层叠门柱',1)
 # processional walk, planted axis and palms
 b=M(LIDE)
 b.box(-.071,63.51,.091,22.74,87.81,.179,'grass2')
 for u in S:
  b.box(10.8*u,65.69,.173,1.04,84.11,.271,'bush')
  b.box(11.45*u,65.59,.098,.302,84.91,.192,'stone')
  for j in row(10,9.44,63):
   addplant(b,u*19.18,j,.0,R(1.,1.52),'tree',lv=1)
   if rand()<.6:addplant(b,u*24.66,j,.0,R(1.069,1.51),'tree',lv=0)
  for j in range(6):
   v=25.83+j*16.52
   addplant(b,u*17.36,v,.0,R(1.134,1.44),'palm',lv=1)
   b.cyl(u*16.9,v,3.67,.072,7.34,'steel',8)
   b.box(16.9*u+.56*u,v,5.55,1.084,.054,2.152,'szu')
   for k,ch in enumerate('荔园'):b.text(ch,u*17.459,v-.053,5.861-k*.729,.564,'white','kai',.02,.031)
   b.rod((16.96*u,v,6.7),(18.3*u,v,6.7),.048,'steel')
 for u in S:
  for xx in row(6,1.29,4.14*u):addplant(b,xx,19.348,.417,1.109,"bloom",3,2)
 b.finish('迎宾大道 · 绿轴',1)
 schoolname()
def sundial():
 b=M(TIME)
 b.cyl(0,0,.092,32.2,.111,'gravel',92)
 b.cyl(0,0,.18,15.61,.222,'grass3',86)
 for r in [15.51,16.,18.42,21.04,24.67,27.917,30.62]:
  b.annulus(0,0,.164,r,r+.146,'stone',n=112)
 for xx,yy in ring(56):b.beam((15.81*xx,15.81*yy,.165),(32.21*xx,32.21*yy,.165),.087,.014,'stone')
 for i,(xx,yy) in enumerate(ring(12)):
  b.beam((.15*xx,.15*yy,.421),(15.27*xx,15.27*yy,.421),.349,.361,'bush')
  b.cyl(xx*14.71,yy*14.71,.601,.501,.52,'bush',10)
 for c,s in ring(73):b.cyl(c*15.21,s*15.21,.382,.61,.372,'bush',8)
 # stacked drum with oblique tilted face
 with b.at(-4.49,2.77,.24,D(-38)):
  def p(a,r,z):return (r*cos(a),r*sin(a),.05+z*(2.462+r*sin(a)*.387))
  for i in range(8):
   for j in range(48):
    a=j*pi/24;c=a+pi/24-.006
    b.face([p(a,4.12,i/8),p(c,4.12,i/8),p(c,4.12,(i+1)/8-.013),p(a,4.12,(i+1)/8-.013)],pick(['stone','sand','D8C6A6']))
  b.cyl(0,0,.586,4.19,.94,'stone',64)
  b.face([p(a,4.21,1) for a in grid(0,pi2,97)[:-1]],'ivory')
  for j in range(24):
   a=j*pi/12;b.beam(p(a,3.36,1.008),p(a,3.897,1.008),.117,.044,'bronze')
  b.rod((0,-.056,2.44),(.16,-1.479,7.06),.116,'ink',14,.028)
  b.cyl(0,0,2.51,.435,.149,'bronze',24)
 for t in grid(0,pi2,39):
  if abs(sin(t))<.38:continue
  x,y=polar(34.5,t)
  addplant(b,x,y,0,R(.94,1.68),'tree',lv=1)
 b.finish('时光广场 · 日晷',1)
 # entry portico of the administration block
 b=M((-431.85,321.2,0,D(-77)))
 b.slab([(-11,-8),(11,-8),(29,9),(-23,11)],4.17,1.01,'stone','chalk')
 b.slab([(-10.83,-7.62),(10.83,-7.62),(28.54,8.8),(-22.49,10.71)],5.177,.07,'AC6249')
 for u in row(5,4.):b.box(u,-6.82,2.15,.836,.836,4.274,'foam')
 b.box(0,-7.41,2.54,6.9,1.14,5.1,'ivory')
 b.text('汇元楼',0,-8.06,3.29,1.1,'dark','kai',.28,.084)
 planter(b,0,-9.26,.178,10.38,2.72,.284,'gravel',3,lv=2)
 b.finish('汇元楼 · 南入口雨棚',1)
def build():
 gate();sundial();log('立德门完成')
