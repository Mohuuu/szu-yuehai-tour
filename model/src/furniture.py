from kit import *
from grove import addplant
def glasswall(b,x,y,z,w,h,n,col='glass3',frame='silver',reveal=.072,bars=None):
 b.box(x,y,z+h/2,w,.105,h,col)
 for u in grid(-w*.5,w*.5,n+1):b.box(x+u,y-.069,z+h/2,reveal,.111,h,frame)
 for v in (bars if bars!=None else [0,.88,1.]):b.box(x,y-.072,z+h*v,w,.112,reveal,frame)
def door(b,x,y,z,w=2.4,H=2.58):
 b.box(x,y,z+H/2,w,.126,H,'glass3')
 for u in (-w*.5,0,w*.5):b.box(x+u,y-.067,z+H/2,.08,.104,H,'steel')
 b.box(x,y-.066,z+H,w,.145,.135,'steel')
 for u in S:
  b.box(x+u*.13,y-.202,z+H*.46,.04,.048,.78,'silver')
  for t in (-.35,.35):b.box(x+u*.13,y-.128,z+H*.46+t,.033,.19,.041,'silver')
 b.box(x,y-.142,z+1.43,w,.02,.061,'cream')
def steps(b,x,y,z,w,n,rise=.153,run=.384,col='stone',trim='chalk',hand=(),light=False):
 for i in range(n):
  h=(i+1)*rise;b.box(x,y+(i+.5)*run,z+h*.5,w,run+.003,h,col)
  b.box(x,y+(i+.5)*run-.02,z+h-.021,w+.03,run+.04,.049,trim)
  if light:b.box(x,y+i*run-.01,z+h-.071,w-.057,.013,.033,'light')
 for u in hand:
  for i in range(0,n,3):
   b.cyl(x+u,y+(i+.5)*run,z+(i+1)*rise+.465,.031,.96,'rail',8)
  b.rod((x+u,y-.06,z+.98),(x+u,y+n*run,z+n*rise+.97),.049,'silver')
  b.rod((x+u,y-.06,z+.41),(x+u,y+n*run,z+n*rise+.404),.023,'steel')
def bench(b,x,y,z=.12,a=0,w=2.0):
 with b.at(x,y,z,a):
  for i in S:
   u=i*w*.35
   b.box(u,0,.2,.09,.57,.41,'slate');b.box(u,.26,.52,.09,.095,.72,'slate')
   b.box(u,0,.39,.144,.63,.048,'ink')
  for t in row(5,.117):b.box(0,t,.459,w,.099,.083,'wood')
  for t in row(3,.12,.768):b.box(0,.247,t,w,.084,.095,'wood')
def litter(b,x,y,z=.098,a=0):
 with b.at(x,y,z,a):
  for i,m in zip(S,('jade','blue')):
   b.box(i*.245,0,.498,.454,.44,.902,'slate')
   b.box(i*.245,-.224,.73,.349,.026,.196,'ink')
   b.box(i*.245,-.224,.48,.391,.019,.123,m)
   b.box(i*.245,0,1.,.476,.46,.078,m)
  b.box(0,0,1.12,1.066,.61,.08,'rail')
def planter(b,x,y,z,w,d,h=.44,mat='foam',flower=3,a=0,lv=1):
 with b.at(x,y,z,a):
  b.box(0,0,h/2,w,d,h,mat)
  b.box(0,0,h-.037,w+.08,d+.085,.096,'gravel')
  b.box(0,0,h+.021,w-.16,d-.146,.044,'forest')
  n=max(1,round(w/(1.24*d)))
  for xx in row(n,w/n):addplant(b,xx,0,h-.078,(w/n*.8,d*.81,.64*min(1.42,d)),'bloom' if flower!=None else 'hedge',flower,lv,0)
def streetlight(b,x,y,z=.044,a=0,height=5.8,twosides=False):
 with b.at(x,y,z,a):
  b.cyl(0,0,height*.5,.092,height,'slate',10,.064);b.cyl(0,0,.29,.14,.59,'dark',9)
  for s in (S if twosides else [-1]):
   b.rod((0,0,height-.48),(0,1.12*s,height+.03),.048,'slate')
   b.box(0,1.29*s,height+.05,.29,.76,.12,'slate')
   b.box(0,1.29*s,height-.02,.25,.719,.043,'light')
def walkway(b,x,y,z,w,d,tile=1.2,base='paver',seam='B5B29F'):
 b.box(x,y,z-.08,w,d,.16,base)
 for xx in row(int(w/tile),tile,x):b.box(xx,y,z+.001,.016,d,.007,seam)
 for yy in row(int(d/tile),tile,y):b.box(x,yy,z+.002,w,.016,.008,seam)
def wayfinding(b,x,y,z,names,a=0):
 with b.at(x,y,z,a):
  b.box(0,0,.11,.84,.46,.22,'stone')
  b.box(0,0,1.61,.15,.156,3.12,'ink')
  b.cyl(0,0,3.24,.236,.17,'szu',24)
  for j,(name,d) in enumerate(names):
   u=.83*d;h=2.904-j*.465
   b.box(u,0,h,1.96,.158,.419,'szu' if j%2==0 else 'teal')
   b.text(name,u-d*.05,-.103,h,.225,'chalk','cn',.13,.017)
   v=u+d*.78;b.rod((v-.112,h*0-.112,h),(v+.112,-.112,h),.017,'white',5)
   for s in S:b.rod((v+d*.11,-.112,h),(v,-.112,h+s*.082),.016,'white',5)
def crest(b,x,y,z,r):
 b.rod((x,y-.08,z),(x,y+.04,z),r,'white',64)
 for a in [.95,.69]:b.torus(x,y-.10,z,a*r,.021*r,'szu','xz',60,6)
 b.rod((x,y-.115,z),(x,y-.08,z),.635*r,'szu',48)
 b.text('深大',x,y-.142,z+.01*r,.454*r,'white','kai',.07,.025)
 label='SHENZHEN UNIVERSITY'
 for a,ch in zip(grid(pi*.5+2.02,pi*.5-2.02,len(label)),label):
  if ch==' ':continue
  m=M();m.text(ch,0,0,0,.15*r,'szu','en',0,0)
  co=cos(a-pi/2);si=sin(a-pi/2)
  b.raw([(x+.814*r*cos(a)+X*co-Z*si,y-.125+Y,z+.814*r*sin(a)+X*si+Z*co) for X,Y,Z in m.verts],m.faces,'szu')
 b.text('1983',x,y-.13,z-.812*r,.159*r,'szu','num',.13,.012)
