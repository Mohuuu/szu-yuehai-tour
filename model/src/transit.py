from placements import *
from people import student,buildperson
from residence import SHOP
from grove import addplant,plant
from furniture import streetlight
from timing import ft,cuts
@cache(None)
def rims():
 m=M()
 m.torus(0,0,0,.319,.025,'tire','yz',32,7)
 m.torus(0,0,0,.292,.015,'steel','yz',32,5)
 for c,s in ring(14):m.rod((0,0,0),(0,c*.29,s*.29),.0055,'rail',4)
 m.rod((-.066,0,0),(.066,0,0),.043,'rail',8)
 m.box(0,.193,0,.017,.106,.027,'yellow')
 return m.finish('单车轮圈',13,hidden=True)
@cache(None)
def pedal():
 m=M()
 for s in S:
  m.rod((s*.107,0,0),(s*.113,0,.176*s),.016,'steel',7)
  m.rod((s*.113,0,.176*s),(s*.203,0,.176*s),.019,'ink',8)
 return m.finish('曲柄踏板',13,hidden=True)
@cache(None)
def bicycle(color='bike',parked=False):
 m=M()
 # frame
 rear=(0,.337,.344);front=(0,-.681,.344);bb=(0,-.24,.334);saddle=(0,.017,.882);head=(0,-.573,.936)
 for s in S:
  for i in [saddle,bb]:m.rod((s*.073,.338,.344),i,.018,color,7)
  m.rod((s*.074,-.681,.344),(s*.018,-.625,.716),.023,color,8)
  m.rod((s*.074,-.681,.344),(s*.191,-.924,.781),.011,'slate',5)
  for x,y in [(.337,1),(-.681,-1)]:
   m.path([(s*.033,x+.336*cos(t),.344+.336*sin(t)) for t in grid(.26,2.72,16)],.019,color,6)
 m.rod(bb,saddle,.032,color,9)
 m.path([bb,(0,-.416,.514),(0,-.614,.77)],.043,color,9)
 m.rod((0,-.628,.71),head,.038,color,9)
 m.rod(head,(0,-.591,1.125),.024,'silver')
 m.rod((0,-.575,1.135),(0,-.627,1.15),.031,'dark')
 m.rod((-.291,-.604,1.145),(.291,-.604,1.145),.019,'rail')
 for s in S:m.rod((s*.172,-.604,1.145),(s*.316,-.604,1.145),.027,'ink')
 m.ball(.0,-.02,.889,(.104,.154,.042),'ink',2)
 m.rod((-.117,-.24,.334),(.117,-.24,.334),.065,'silver')
 m.rod((.078,-.24,.334),(.102,-.24,.334),.111,color,12)
 m.rod((.089,-.24,.334),(.087,.337,.344),.058,color,7)
 m.box(0,.32,.745,.279,.37,.057,color)
 # open basket
 for z in [.787,.84,.925,1.023]:
  for s in S:
   m.box(0,-.851+s*.135,z,.412,.014,.021,'slate')
   m.box(.201*s,-.855,z,.018,.279,.018,'slate')
 for s in S:
  for x in row(8,.055):m.box(x,-.85+s*.135,.905,.008,.012,.237,'dark')
  for y in row(5,.062,-.85):m.box(s*.202,y,.905,.009,.01,.25,'dark')
 m.box(0,-.851,.78,.386,.234,.02,'dark')
 m.box(0,-.996,.912,.197,.021,.065,color)
 if parked:
  m.rod((0,.12,.41),(-.25,.09,.011),.015,'slate',6)
  for y in [.337,-.681]:
   m.torus(0,y,.344,.313,.031,'tire','yz',24,6)
   m.torus(0,y,.344,.291,.013,'silver','yz',24,5)
   for c,s in ring(10):m.rod((0,y,.344),(0,y+c*.29,.344+s*.29),.006,'rail',4)
  m.box(0,-.24,.334,.355,.066,.049,'slate')
 return m.finish('单车 · '+color,13,hidden=True)
def cyclist(f,p,a,k,code,spd=3.61,period=22,phase=0,s=1,first=-.14,final=1.18):
 color=['bike','aqua','teal','skyglass'][k%4]
 dist=spd*period/24
 ob=student(f,p,a,k,'ride',code,period,s=s,phase=phase,step=dist,first=first,final=final,quality=13)
 bike=put(bicycle(color),'骑行 · '+color,13,parent=ob)
 for j,n in enumerate([rims(),rims(),pedal()]):
  wheel=put(n,'踏板' if j==2 else '车轮',13,(0,[.337,-.681,-.24][j],.334 if j==2 else .344,0),parent=bike)
  def angle(t):return -pi2*(phase+t/period) if j==2 else -spd*t/(.344*24*s)
  move(wheel,'rotation_euler',[(u,(angle(u-ft(code)),0,0)) for u in (ft(code,first),ft(code,final))])
def parking(f,p,n,a,w=1.03):
 for x in row(n,w):
  col=pick(['bike','FFB42A','aqua','3696C9','E7AD38','1CB5B6'])
  put(bicycle(col,True),'停放单车',13,frame(frame(f,p,a),(x+R(-.084,.084),R(-.165,.165),0),R(-.17,.16)),R(.959,1.05))
def twowheels():
 parking(ZIWEI,(-32.145,-24.48,.151),7,D(-20))
 parking(ZIWEI,(-23.8,-29.56,.145),5,D(148))
 parking(ZIWEI,(34.206,-23.43,.148),9,D(-31),.917)
 parking(NORTH,(-31.13,-55.41,.141),7,D(155))
 parking(NORTH,(30.82,-54.92,.141),6,D(-12))
 parking(STARS,(39.29,-6.78,.139),7,D(0))
 parking(GYM,(23.9,-60.38,.154),4,D(162))
 parking(GYM,(-24.63,-58.92,.155),4,D(-170))
 for side in S:parking(LIDE,(side*18.06,-4.94,.195),5,D(-1))
 cyclist(LIDE,(5.56,1.2,.119),pi,6,'gate',3.76,24,.13,.954)
 cyclist(LIDE,(-5.26,-7.77,.115),0,4,'gate',3.46,23,.78,.978)
 cyclist(LIDE,(12.55,62,.051),pi,11,'time',3.13,26,.23,.917)
 cyclist(GYM,(.264,-62.152,.163),-pi/2,5,'arena',3.164,26,.12,.943,first=-.01,final=1.093)
 cyclist(NORTH,(2.64,-67.813,.142),pi/2,8,'library',3.859,25,.43,.925)
 cyclist(STARS,(27.31,-1.11,.135),-pi/2,7,'stars',3.18,27,.1,.942,first=.072,final=.863)
 cyclist(ZIWEI,(1.12,-36.12,.124),-pi/2,1,'dorm',4.53,23,.26,1.0)
def wheelset(m,w,d1,d2,r,hub='silver'):
 for s in S:
  for d in [d1,d2]:
   m.rod((s*(w-.206),d,r),(s*(w+.044),d,r),r,'tire',14)
   m.rod((s*(w+.041),d,r),(s*(w+.071),d,r),r*.58,hub,12)
   m.rod((s*(w+.067),d,r),(s*(w+.084),d,r),r*.22,'gray',10)
def shuttle():
 m=M()
 wheelset(m,.848,-1.61,1.687,.277)
 m.rectround(0,0,.53,1.737,4.876,.423,.248,'jade',5)
 m.rectround(0,-.082,.759,1.793,4.841,.227,.216,'white',5)
 m.rectround(0,.046,2.186,1.962,5.241,.215,.246,'white',5)
 m.rectround(0,.046,2.124,1.97,5.25,.078,.246,'mint',5)
 m.box(0,-2.321,1.327,1.591,.197,1.153,'glass')
 m.box(0,2.116,1.356,1.622,.21,1.29,'glass3')
 m.box(0,2.24,.852,1.655,.209,.56,'white')
 for j in S:
  m.box(j*.843,0,.93,.067,4.319,.274,'jade')
  m.box(j*.856,-1.798,1.003,.126,.878,.566,'white')
  m.box(j*.853,1.82,1.05,.143,.94,.932,'white')
  m.box(j*.89,.013,1.59,.068,4.38,1.046,'glass')
  for q in row(6,.836):m.box(j*.882,q,1.499,.105,.119,1.182,'white')
  m.box(j*.955,0,.581,.13,4.336,.104,'trim')
  m.box(j*.83,-2.25,1.414,.103,.126,1.286,'white')
  m.box(j*.625,-2.441,.651,.322,.049,.194,'light')
  m.box(j*.651,2.377,.78,.203,.054,.16,'red')
  m.rod((j*.84,-2.211,1.66),(j*1.086,-2.276,1.566),.029,'slate')
  m.box(j*1.071,-2.261,1.532,.124,.166,.26,'slate')
  m.text('深圳大学',j*.932,.021,.931,.21,'white','cn',.38,.022,j*pi*.5)
 m.box(0,-2.456,.553,.71,.088,.162,'teal')
 m.box(0,-2.46,1.94,1.61,.11,.34,'teal')
 m.text('荔园小巴',0,-2.53,1.944,.245,'white','cn',.171,.034)
 m.box(0,-2.43,1.007,1.68,.16,.246,'porcelain')
 m.torus(0,-2.526,1.018,.092,.019,'szu','xz',20,6)
 m.box(0,.231,2.303,.924,.943,.104,'steel')
 return m.finish('荔园小巴',13,hidden=True)
@cache(None)
def car(k):
 m=M()
 c=['white','gray','navy','teal','foam','red','chalk','yellow'][k%8]
 wheelset(m,.872,-1.363,1.34,.308)
 m.rectround(0,0,.595,1.81,4.48,.538,.24,c)
 m.rectround(0,-.55,.874,1.757,3.087,.184,.29,c)
 m.rectround(0,.237,1.107,1.706,2.784,.609,.199,'glass3')
 m.rectround(0,.277,1.421,1.659,2.477,.085,.199,c)
 m.beam((0,-1.563,.922),(0,-.896,1.421),1.537,.083,'window')
 m.box(0,-2.246,.617,.766,.052,.219,'ink')
 m.box(0,-2.268,.443,.456,.059,.106,'blue')
 for s in S:
  m.box(s*.559,-2.237,.767,.51,.037,.156,'paper')
  m.box(s*.559,2.235,.736,.497,.043,.237,'seatred')
  m.box(s*.844,.258,1.102,.04,.139,.578,'dark')
  m.box(s*.954,-.86,1.082,.195,.199,.118,c)
  m.beam((s*.762,-1.551,.921),(s*.762,-.901,1.426),.084,.097,c)
 return m.finish('城市小车 '+c,13,hidden=True)
def along(me,name,path,code,speed,ctr,h=.043,begin=-.24,end=1.223,offset=0):
 ob=put(me,name,13)
 loc=[];rot=[];last=None
 start=ft(code,begin);stop=ft(code,end)
 for u in list(range(start,stop,10))+[stop]:
  d=cl(ctr+speed*(u-ft(code))/24.,.3,path.length-.31)
  x,y=path.interpolate(d).coords[0]
  dx,dy=sub(path.interpolate(min(path.length,d+2)).coords[0],path.interpolate(max(0,d-2)).coords[0])
  a=atan2(dx,-dy)
  if last is not None:a+=pi2*round((last-a)/pi2)
  last=a
  rot.append((u,(0,0,a)))
  loc.append((u,(x+offset*cos(a),y+offset*sin(a),h)))
 move(ob,'rotation_euler',rot);move(ob,'location',loc)
 return ob
def commute():
 bus=shuttle()
 # two sides of the palm avenue and its clock roundabout
 for side in S:
  line=LineString([wh((side*14.01,y,0),LIDE)[:2] for y in ([27,103] if side==1 else [104,26])])
  along(bus,'荔园小巴 · 迎宾道',line,'gate' if side==1 else 'time',4.33,31.,.066,begin=-.6,end=1.4)
 track=LineString(arc(TIME[0],TIME[1],26.77,-pi*1.458,pi*1.786,197))
 along(bus,'荔园小巴 · 时光广场',track,'time',4.19,189.66,.175,begin=-1.22,end=1.495)
 campusline=LineString([wh((x,-33.88,0),ZIWEI)[:2] for x in [43,-29]])
 along(bus,'荔园小巴 · 宿舍区',campusline,'dorm',4.45,34,.109,begin=-.4,end=1.4)
 for i in (328900405,1466225963):
  ln=LineString(W[i][1])
  d=ln.project(Point(-44,-67))
  for j in range(-6,7):
   t=R(.85,1.14)
   along(car(rnd.randrange(8)),'白石路',ln,'bridge',10.51,d+29.*j+t*14.6,.046,offset=pick([-3.97,0,0,3.971]))
 # boulevard planted verges and paired street lighting
 m=M()
 for id in (328900405,1466225963):
  path=LineString(W[id][1])
  for j,pt in enumerate(np.arange(26,path.length-10,21.8)):
   x,y=path.interpolate(pt).coords[0]
   if -137<x<3 and -140<y<19 and LineString(W[776358616][1]).distance(Point(x,y))<7.:continue
   a=atan2(*sub(path.interpolate(pt+2).coords[0],(x,y))[::-1])
   with m.at(x,y,.078,a):
    streetlight(m,0,-7.29,.0,pi,8.91)
    for q in [-5,5]:
     for t in [-2.6,-.67,.95,2.71]:addplant(m,q+t,-8.86,0,(1.61,1.03,.95),'hedge',lv=0)
 m.finish('白石路 · 中央绿带与路灯',10)
def build():
 twowheels();commute();log('通勤与单车')
