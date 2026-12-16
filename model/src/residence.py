from placements import *
from furniture import *
from grove import plant,addplant
Z=ZIWEI
CONCOURSE=4.48
BASE=8.65
FLOOR=3.12
OUT=-10.54
OUTER=Y=-13.91
SHOP=frame(Z,(-15.1,Y,0))
colors=['4F717E','5B8892','395769','486474','A4B7B5','5999A8','577C88']
def facade(b,L,faces,floors,high=True,light='EAECE7'):
 # Dormitory elevation looking south. Balconies separate into laundry and AC bays.
 pitch=L/faces;Top=BASE+FLOOR*floors
 b.box(0,1.93,(Top+BASE)/2,L,.28,Top-BASE,'CBD1CC')
 for ix,u in enumerate(row(faces,pitch)):
  sign=1 if ix%2==0 else -1
  with b.at(u):
   for j in range(floors):
    h=BASE+FLOOR*j;surface=light if j>1 else '687476'
    b.box(0,.873,h+.114,pitch+.026,1.91,.222,'trim' if j>1 else '596569')
    b.box(0,1.712,h+1.47,pitch-.19,.15,2.598,pick(colors))
    b.box(0,1.59,h+1.52,.095,.113,2.79,'steel')
    b.box(0,1.59,h+2.42,pitch-.22,.097,.076,'foam')
    b.box(-sign*pitch*.163,-.02,h+.692,pitch*.658,.244,1.08,surface)
    b.box(-sign*pitch*.163,-.024,h+1.272,pitch*.658,.249,.091,'silver')
    b.box(sign*pitch*.32,.12,h+1.138,pitch*.324,.28,2.272,surface)
    b.box(sign*pitch*.32,-.043,h+1.69,pitch*.262,.113,.96,'A0BFC0')
    b.box(sign*pitch*.32,-.125,h+1.7,.051,.092,.978,'white')
    b.box(sign*pitch*.32,-.12,h+2.19,pitch*.323,.123,.102,'foam')
    if high:
     # inset AC cabinet and blades
     b.box(sign*pitch*.321,.32,h+.626,pitch*.303,.727,.833,'B4BEB8')
     for t in row(5,.145,h+.639):b.box(sign*pitch*.321,-.055,t,pitch*.296,.113,.077,'trim')
     # rails, drain pipe, shade at transom
     b.box(-sign*pitch*.176,.021,h+1.473,pitch*.637,.065,.073,'rail')
     for a in (-.44,-.14,.118):b.box(a*sign*pitch,.01,h+1.365,.04,.053,.241,'rail')
     b.box(-sign*pitch*.32,1.58,h+1.49,.09,.08,2.65,'white')
     b.rod((-.42*pitch,.76,h+2.766),(.42*pitch,.76,h+2.766),.025,'silver',5)
    if rand()<.25:
     # towels or shirts in the recessed balconies
     for uu in row(rnd.randint(1,3),.49,-.146*sign*pitch):
      mat=pick(['ivory','B6D3CE','8BABD5','C87B68','slate','F0DFBE','navy','steel','FAACAE'])
      b.box(uu,.746,h+2.182,.416,.066,R(.62,1.08),mat,R(-.15,.15))
      b.box(uu,.746,h+2.523,.631,.101,.225,mat)
    if rand()<.083:
     x0=-sign*R(.05,.79);b.cyl(x0,.17,h+1.374,.138,.262,'terra',6,.21)
     b.ball(x0,.17,h+1.638,(.271,.25,.287),'leaf',1)
   b.box(-pitch/2,.91,(Top+BASE)/2,.175,1.935,Top-BASE,'foam')
   if high:b.cyl(pitch*.446,.241,(Top+BASE)/2,.066,Top-BASE,'trim',7)
 # a light grid wrapping groups of four rooms
 for j in range(2,floors+1,2):
  h=BASE+j*FLOOR
  b.box(0,-.199,h,L+.63,.777,.311,'white')
 for k in range(0,faces+1,2):
  b.box(-L/2+pitch*k,-.197,(Top+BASE+2*FLOOR)/2,.21,.613,Top-BASE-2*FLOOR,'chalk')
  if k%4==0:b.box(-L/2+pitch*k,-.269,(Top+BASE+2*FLOOR)/2,.275,.79,Top-BASE-2*FLOOR,'white')
 for u in S:b.box(L*.5*u,.704,(Top+BASE)/2,.44,2.1,Top-BASE,'porcelain')
 b.box(0,.649,Top+.086,L+.45,2.41,.299,'porcelain')
def core(b,x,y,wid,dep,ht,levels,side=0):
 with b.at(x,y,0,side):
  b.box(0,0,(ht+.24)/2,wid,dep,ht-.22,'chalk')
  b.box(0,0,5.37,wid+.07,dep+.099,10.4,'5A6468')
  for s in S:
   with b.at(0,0,0,pi if s<0 else 0):
    for j in range(levels):
     h=BASE+j*FLOOR+1.57
     b.box(.31*wid,-dep/2-.02,h,wid*.154,.104,1.67,'glass')
     b.box(.31*wid,-dep/2-.04,h+.27,wid*.16,.126,.06,'white')
     b.box(.078*wid,-dep/2-.01,h,.54,.102,1.137,'glass3')
    b.box(-wid*.31,-dep/2-.054,(BASE+ht)*.5,.129,.148,ht-BASE,'foam')
def dorm(frame0,index,name,X1,X2,depth,floors,n,style,high=False,end=True):
 p=Polygon(W[index][1])
 ht=BASE+floors*FLOOR
 m=M(frame0);L=X2-X1;cx=(X1+X2)/2
 m.box(cx,0,CONCOURSE/2,L,depth-.51,CONCOURSE,'6C8F48')
 m.box(cx,0,(CONCOURSE+BASE)*.5,L-1.34,depth-5.87,BASE-CONCOURSE,'glass3')
 m.box(cx,0,BASE-.21,L,depth,.498,'535F61')
 for s in S:
  with m.at(cx,s*(-depth/2+1.16),0,0 if s==1 else pi):
   glasswall(m,0,1.675,CONCOURSE+.036,L-1.54,3.68,n*2,'glass3','gray',.106)
   for u in row(n+1,L/n):m.box(u,0,6.38,.804,.818,4.24,'stone')
   if not high and s>0:
    m.box(0,-.82,7.22,11.,.43,1.46,'slate')
    m.text(name,0,-1.066,7.23,1.02,'white','kai',.18,.038)
 m.box(cx,0,(BASE+ht)/2,L,depth-3.43,ht-BASE,'D6D8CE')
 for s in S:
  with m.at(cx,-depth/2*s,0,0 if s==1 else pi):
   facade(m,L,n,floors,high and s==1,style)
 for sign in S:
  if (end or sign==-1) and not high:
   with m.at(cx+sign*L/2,0,0,pi*.5*sign):
    core(m,0,-.085,depth-2.3,.815,ht,floors)
 # Roof plant screens and open ventilated loggia
 m.box(cx,0,ht+.25,L+.43,depth+.44,.284,'roof')
 for s in S:
  for xx in row(n//2+1,L/(n//2),cx):m.box(xx,s*(depth/2-.32),ht+2.16,.28,.375,3.62,'foam')
  m.box(cx,s*(depth/2-.27),ht+.58,L,.281,.389,'white')
 for xx in row(3,L*.312,cx):
  m.box(xx,0,ht+1.732,6.136,depth-4.53,2.937,'concrete')
  m.box(xx,0,ht+3.25,6.544,depth-4.24,.226,'foam')
  for s in S:
   for u in row(3,1.84,xx):
    m.box(u,s*(depth/2-1.51),ht+1.49,1.54,1.47,2.29,'trim')
    for z in row(5,.348,ht+1.488):m.box(u,s*(depth/2-.74),z,1.405,.177,.186,'gray')
 m.box(cx,0,ht+3.86,L+.89,depth+.84,.326,'white')
 m.box(cx,0,ht+4.04,L-.42,depth-.43,.076,'B9C4C4')
 for s in S:
  m.box(cx,s*depth/2,ht+4.209,L,.18,.55,'chalk')
  m.box(cx+s*L/2,0,ht+4.209,.189,depth-.04,.55,'chalk')
  for xx in row(2,L*.57,cx):
   x=xx+2.4*s
   m.box(x,3.61*s,ht+4.74,5.31,4.61,1.395,'foam')
   m.box(x,3.61*s,ht+5.49,5.66,4.97,.14,'roof2')
 for u in row(max(6,int(L//5)),4.272,cx):
  for v in row(2,2.62):
   m.box(u,v,ht+4.36,4.1,2.38,.21,'466775')
   m.box(u,v,ht+4.485,4.1,.064,.052,'silver')
   for xx in (-1,0,1):m.box(u+xx,v,ht+4.498,.046,2.39,.061,'silver')
 ob=m.finish(name+' · 阳台、架空层和屋面',5)
 ob['OSM way']=str(index);ob['用途']='学生宿舍'
def build_dorms():
 dorm(ZIWEI,1558576825,'紫薇斋',-38.04,42.57,21.16,14,20,'DBCFC9',True,False)
 # service core at the angled joint
 b=M(Z)
 core(b,-41.04,.56,6.16,20.55,55.9,14)
 b.box(-43.46,.98,30.09,4.01,18.59,51.32,'EBE8DC')
 b.finish('紫薇斋 · 转角楼梯间',5)
 dorm(JUHAN,1558576826,'聚翰斋',-35.65,27.5,20.58,14,16,'DEE3DD')
 # L-shaped Hongdou formed by two linked arms.
 dorm(frame(HONGDOU,(0,1.8,0)),1558576824,'红豆斋',-29.72,26.,20.42,14,14,'D8DDD9')
 dorm((39.25,399.15,.0,D(-7.04)),1558576824,'红豆斋南翼',-18.55,24.43,20.28,14,10,'D3DDD8')
 # A raised forecourt, pale stone stair and green plinth, per the residence reference.
 m=M(Z)
 for a,c in [(-43.75,-24.27),(-5.93,45.75)]:m.box((a+c)/2,-9.83,2.22,c-a,8.17,4.45,'6F9B49')
 m.box(1,-9.89,4.296,90.02,8.55,.35,'D9DDD3')
 m.box(1,-11.2,4.476,89.,5.81,.084,'D5D2C7')
 m.box(3.26,-7.7,6.35,20.09,1.24,3.88,'glass')
 for x in row(14,1.45,3.26):m.box(x,-8.355,6.41,.059,.15,3.65,'steel')
 for xx in row(4,2.54,5.5):door(m,xx,-8.37,4.535,2.48,2.94)
 for xx in [-5.56,16.64]:m.box(xx,-10.32,6.44,.844,.968,4.1,'concrete')
 # broad stairs
 steps(m,8.46,-25.296,.142,23.94,28,.1563,.413,'D1CBBF','E9E3D5',hand=(-11.17,-5.72,.23,5.52,11.19))
 for u in S:
  m.box(8.46+u*12.181,-12.06,2.241,.61,4.24,4.458,'concrete')
  for i in range(28):
   m.box(8.46+u*12.181,-25.296+(i+.5)*.413,.416+(i+1)*.07815,.576,.414,.56+(i+1)*.1563,'foam')
 for xx,i,ft in [(16.22,7,3),(.17,17,None),(14.42,23,0)]:
  z=.145+.1563*(i+1);y=-25.296+(i+.52)*.413;planter(m,xx,y,z-.12,2.424,1.196,.68,'stone',ft,lv=1)
 # entry marquee with the name engraved as real geometry
 m.box(8.24,-11.307,7.649,19.9,4.76,.47,'dark')
 m.box(8.24,-13.657,7.681,20.189,.48,1.883,'475658')
 m.box(8.24,-13.728,8.62,20.236,.76,.114,'ivory')
 m.box(8.24,-13.87,6.831,20.12,.14,.076,'gold')
 m.text('紫薇斋',8.28,-13.975,8.013,1.128,'white','kai',.254,.101)
 m.text('ZIWEI   HALL',8.28,-13.981,7.059,.224,'cream','en',.24,.12)
 m.text('荔苑一号',.681,-13.962,7.731,.458,'trim','cn',.2,.091)
 m.text('B',16.594,-13.982,7.7,.937,'white','en',.05,.112)
 for xx in [.155,16.72]:
  m.box(xx,-12.356,5.823,.39,.423,2.79,'slate')
  planter(m,xx,-12.941,4.541,2.39,1.168,.555,'stone',3)
 for xx in row(7,2.76,8.24):m.cyl(xx,-13.04,7.354,.139,.155,'light',12)
 for u,w in [(-18.21,29.13),(32.71,23.81)]:
  m.box(u,-13.91,4.7,w,.273,.399,'chalk')
  for h in [5.,5.44]:m.box(u,-13.928,h,w,.069,.068,'silver')
  for xx in row(int(w/1.65),1.65,u):m.cyl(xx,-13.91,5.108,.039,.729,'rail',6)
  for xx in row(round(w/4.7),4.34,u):planter(m,xx,-12.933,4.53,3.58,1.3,.305,'stone',pick([3,0,None]))
 # exposed green tile and tall lettering
 for xx in row(22,1.1,32.875):m.box(xx,-13.936,2.127,.028,.036,4.12,'628845')
 for zz in row(5,.81,2.18):m.box(32.875,-13.942,zz,24.17,.033,.025,'638C47')
 m.box(25.01,-13.997,2.065,4.45,.248,3.984,'6E984D')
 m.text('B',25.02,-14.16,2.465,2.242,'ivory','en',.15,.17)
 m.text('紫薇斋',25.02,-14.161,.907,.542,'white','cn',.21,.133)
 glasswall(m,36.56,-13.984,.217,13.8,3.778,8,'glass2','white',.138)
 # site and a street-level pedestrian plaza
 walkway(m,4.5,-22.,.139,88.,20.11,1.23,'D7D4C7','B4B9AE')
 for x in [-30.37,-4.609,21.58,30.61,40.62]:
  planter(m,x,-27.5,.143,3.61,2.41,.43,'ivory',None)
  addplant(m,x,-27.62,.37,R(.91,1.32),'palm',lv=1)
 for x in [-25.41,-20.15,-9.338,17.78,27.08]:
  bench(m,x,-28.59,.15,pi,2.815)
 for xx in [-33.28,-4.78,21.41,39.24]:streetlight(m,xx,-29.06,.14,pi)
 wayfinding(m,22.22,-22.45,.14,[('菜鸟驿站',-1),('荔山餐厅',1),('体育馆',-1)],-.31)
 litter(m,-5.16,-19.48,.14)
 # Use a quieter service loop opposite the stepped plinth.
 for xx in [-34.37,15.75,38.38]:planter(m,xx,-31.162,.13,4.655,1.56,.452,'foam',3,lv=2)
 m.box(7.75,-35.23,.066,90,7.07,.087,'asphalt')
 for u in row(14,6.3,7.75):m.box(u,-35.23,.118,2.579,.117,.018,'lane')
 for v in (-38.85,-31.69):m.box(7.75,v,.132,90.72,.24,.13,'concrete')
 for xx in row(9,9.11,6):
  if xx<-27 or 11<xx<29:continue
  addplant(m,xx,-41.55,.05,R(.77,1.1),'tree' if xx>1 else 'flower',lv=1)
 m.finish('紫薇斋 · 入户大台阶与商业裙房',5)
 # back garden
 b=M(Z);b.box(-21.,28.22,.08,119.,32.54,.108,'grass3')
 b.box(0,15.,.165,82.48,5.4,.081,'paver')
 b.box(7.,24.53,.179,3.43,23.,.118,'gravel')
 for u in row(8,9.5):
  for j in range(2):addplant(b,u,R(19.,34.),.09,R(.77,1.3),'flower' if j==0 and rand()<.28 else 'tree',lv=0)
 b.finish('荔苑内园',5)
