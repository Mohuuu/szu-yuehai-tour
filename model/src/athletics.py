from placements import *
from grove import addplant
A=42.195
R0=36.5
STEP=1.22
F=TRACK
def oval(r,seg=64):
 return Polygon(arc(0,A,r,0,pi,seg)+arc(0,-A,r,pi,pi*2,seg))
def stripe(b,r,width,z,col):
 for a in S:
  b.box(a*r,0,z, width,2*A,.012,col)
  b.annulus(0,a*A,z+.006,r-width/2,r+width/2,col,0 if a>0 else pi,pi if a>0 else 2*pi,140)
def field():
 b=M(F)
 b.slab(oval(70),.035,.049,'paver','trim',False)
 b.slab(oval(58),.084,.046,'46877B','slate',False)
 b.slab(oval(46.61,128),.13,.04,'track','rust',False)
 for i in range(8):
  if i%2==0:stripe(b,R0+STEP*(i+.5),STEP,.175,'D35546')
 for i in range(9):stripe(b,R0+STEP*i,.079 if i!=0 else .154,.192,'line')
 # extensions on sprint straight
 for j in S:
  b.box(-41.38,j*(A+8.22),.179,9.8,16.46,.009,'track')
  for i in range(9):
   b.box(-R0-STEP*i,j*(A+8.24),.191,.086,16.5,.014,'line')
  for i in range(8):
   u=-R0-(i+.5)*STEP
   for t in [-.12,.15]:b.box(u,j*(A+t),.21,1.2,.083,.015,'line')
   b.box(u,j*(A+11.6),.21,1.19,.124,.015,'line')
 for i in range(8):
  for y in row(9,9.5):
   b.box(-R0-STEP*i-.083,y,.209,.23,.069,.018,'lane')
  a=pi+(2*pi*(STEP*i-.18 if i else 0))/(R0+STEP*(i+.5))
  with b.at(0,-A,0,a):
   b.box(R0+STEP*(i+.5),0,.215,1.18,.097,.012,'white')
  for a in [0,pi]:
   with b.at(0,A,0,a+.23+.021*i):
    b.box(R0+STEP*(i+.5),.25,.205,1.21,.16,.013,'yellow')
 b.slab(oval(36.43,100),.17,.025,'C45443','line',False)
 b.slab(oval(36.2,100).intersection(rect(-36.5,-57.25,36.5,57.25)),.195,.022,'meadow','grass',False)
 for i,yy in enumerate(row(18,6.175)):
  b.box(0,yy,.22,69.3,6.175,.017,'stripe1' if i%2 else 'stripe2')
 # pitch markings
 z=.243
 for s in S:
  b.box(34*s,0,z,.17,105,.018,'line');b.box(0,52.5*s,z,68,.17,.018,'line')
  for w,d in [(40.32,16.5),(18.32,5.5)]:
   b.box(0,(52.5-d)*s,z,w,.163,.017,'line')
   for side in S:b.box(side*w/2,(52.5-d/2)*s,z,.171,d,.016,'line')
  b.cyl(0,41.5*s,z,.25,.018,'white',28)
  ang=acos(5.5/9.15)
  b.annulus(0,41.5*s,z+.009,9.07,9.23,'line',-pi*.5*s-ang,-pi*.5*s+ang,44)
  for side in S:
   a=atan2(-s,-side)
   b.annulus(side*34,52.5*s,z+.013,.94,1.07,'line',a-pi*.25,a+pi*.25,16)
   b.cyl(side*34,52.5*s,1.09,.026,1.8,'yellow',7)
   b.face([(34*side,52.5*s,1.99),(34*side+.46,52.5*s+.18,1.84),(34*side,52.5*s,1.64)],'crimson')
  # steeplechase and jump pads
  b.box(0,69*s,.21,23.4,4.6,.042,'slate')
  b.box(0,69*s,.238,22.8,4.04,.024,'sand')
  for q in S:b.box(q*10.5,64*s,.215,.15,5.62,.012,'line')
  b.box(0,61.2*s,.21,21.1,.11,.014,'line')
 b.box(0,0,z,68,.17,.018,'line');b.annulus(0,0,z+.013,9.07,9.23,'line',n=92);b.cyl(0,0,z,.25,.019,'line',24)
 b.finish('八道四百米跑道与十一人制草坪',8)
 b=M(F)
 for j in S:
  with b.at(0,52.5*j,.24,0 if j==1 else pi):
   for side in S:
    b.rod((side*3.66,0,0),(side*3.66,0,2.44),.071,'white',10)
    b.path([(side*3.66,.0,.04),(side*3.66,2,.04),(side*3.66,.94,2.42),(side*3.66,.0,2.43)],.042,'trim')
    for zz in grid(.12,2.35,14):b.rod((side*3.66,0,zz),(side*3.66,2-zz*.433,zz),.008,'foam',4)
    for yy in grid(.15,1.86,12):b.rod((side*3.66,yy,.08),(side*3.66,yy,min(2.41,(2-yy)/.433)),.008,'foam',4)
   b.rod((-3.66,0,2.44),(3.66,0,2.44),.074,'pure',12)
   for xx in grid(-3.62,3.62,44):b.path([(xx,2.,.07),(xx,.94,2.42),(xx,.02,2.42)],.009,'white',4)
   for zz in grid(0,2.42,15):b.rod((-3.66,2-zz*.433,zz),(3.66,2-zz*.433,zz),.009,'foam',4)
   for yy in grid(0,.94,6):b.rod((-3.66,yy,2.42),(3.66,yy,2.42),.009,'foam',4)
 b.finish('端线球门与网绳',8)
 # use exact tracked lettering lying on start line
 digits='0123456789'
 paths={'1':[(.15,.75),(.5,.97),(.5,0)],'2':[(.05,.74),(.2,.96),(.76,.96),(.93,.82),(.91,.65),(.06,.04),(.97,.04)],'3':[(.07,.89),(.29,.97),(.75,.96),(.95,.83),(.9,.64),(.6,.5),(.37,.5),(.85,.46),(.94,.33),(.9,.13),(.71,.03),(.25,.03),(.03,.15)],'4':[(.76,0),(.76,.97),(.07,.32),(.98,.32)],'5':[(.9,.96),(.16,.96),(.11,.51),(.56,.58),(.85,.53),(.95,.28),(.83,.085),(.47,.02),(.12,.11)],'6':[(.89,.9),(.53,.98),(.2,.81),(.05,.43),(.13,.12),(.41,.015),(.79,.06),(.96,.23),(.84,.45),(.57,.55),(.05,.43)],'7':[(0,.96),(.96,.96),(.35,0)],'8':[(.5,.53),(.16,.61),(.09,.8),(.21,.96),(.75,.96),(.91,.8),(.79,.62),(.5,.53),(.17,.43),(.07,.2),(.29,.03),(.69,.03),(.91,.21),(.8,.45),(.5,.53)]}
 b=M(F)
 for i in range(8):
  xx=-(R0+STEP*(i+.5))
  for y in (A-1.4,-A-.97):
   for a,c in zip(paths[str(i+1)],paths[str(i+1)][1:]):
    p=(xx+(a[0]-.5)*.68,y+(a[1]-.5)*1.27,.226);q=(xx+(c[0]-.5)*.68,y+(c[1]-.5)*1.27,.226)
    b.beam(p,q,.107,.011,'line')
 b.finish('起跑线 · 道次',8)
def bleachers():
 # Teardrop footprint around two semicircles. Local x runs along the seats, y outwards.
 b=M(F);seats=M(F);rails=M(F)
 def seat_block(x,y,a,width,side,col,nrows,sector,back=False):
  with b.at(x,y,.135,a),seats.at(x,y,.135,a),rails.at(x,y,.135,a):
   inc=.79;rise=.435
   h0=.61
   for j in range(nrows):
    z=h0+j*rise
    w=width*(1+(.0143*j if back else 0))
    b.box(0,(j+.5)*inc,z/2,w,inc+.006,z,'concrete')
    # steps and stepped aisles
    b.box(w/2-.49,j*inc+.225,z-.074,.98,.426,.165,'gravel')
    b.box(w/2-.49,j*inc+.615,z+.035,.98,.39,.083,'cream')
    nc=max(2,int((w-1.11)/.572))
    pitch=(w-1.11)/nc
    chaircol=('seatblue' if col=='B' else 'seatred')
    if j==nrows-1:chaircol=('azure' if col=='B' else 'red')
    for k,u in enumerate(row(nc,pitch,-.47)):
     if sector in [0,5] and w>8 and j<6 and abs(u)<1.38:continue
     shade=chaircol if (j+2*k)%17 else ('3788C7' if col=='B' else 'DA392F')
     seats.box(u,(j+.46)*inc,z+.156,pitch*.916,.488,.216,shade)
     seats.box(u,(j+.74)*inc,z+.32,pitch*.887,.118,.371,shade)
   h=h0+rise*(nrows-1)
   b.box(0,nrows*inc+1.06,h*.5,w,2.16,h+.01,'foam')
   b.box(0,nrows*inc+2.11,h-.55,w+.04,.39,1.22,'porcelain')
   b.box(0,nrows*inc+2.3,(h-1.28)/2,w-.17,.11,h-1.28,'roof')
   b.box(0,nrows*inc+2.38,h-.89,w,.058,.38,'teal')
   for u in row(4,w/4):
    b.box(u,nrows*inc+2.43,(h-1.14)/2,.52,.38,h-1.08,'foam')
    b.cyl(u,nrows*inc+2.12,h+.52,.05,1.13,'steel',6)
   b.rod((-w/2,nrows*inc+2.11,h+1.06),(w/2,nrows*inc+2.11,h+1.06),.063,'steel',6)
   rails.rod((-width*.5,-.13,1.43),(width*.5,-.13,1.43),.057,'white')
   for u in row(5,width/5):rails.cyl(u,-.13,.79,.043,1.43,'rail',6)
   if not side:
    for j in range(1,nrows-1,3):
     xx=width*.5-.49;y=(j+.64)*inc
     rails.cyl(xx,y,h0+j*rise+.47,.039,1.04,'rail',6)
     rails.rod((xx,y,h0+j*rise+.99),(xx,y+2.3,h0+(j+3)*rise+.99),.038,'rail',6)
 # west grandstand
 for side in S:
  for j,y in enumerate(row(10,A/5)):
   n=16 if side<0 else 10
   seat_block(52.3*side,y,(-pi*.5 if side>0 else pi*.5),A/5-.035,side>0,'R',n,j)
 for end in S:
  n=20
  for j in range(n):
   a=(0 if end>0 else pi)+(j+.5)*pi/n
   if (j==0 and end<0) or (j==19 and end>0):continue
   seat_block(52.3*cos(a),A*end+52.3*sin(a),a-pi/2,(2*52.3*tan(pi/(n*2))-.016),True,'B' if j in [0,1,2,3,4,5,6,12,13,14,15,16,17,18,19] else 'R',11,j,True)
 b.finish('阶梯看台 · 混凝土环廊',8)
 seats.finish('红蓝分区 · 看台座椅',8)
 rails.finish('通道与安全栏杆',8)
def canopy():
 m=M(F);st=M(F)
 # seven joined, peaked membrane sails, tensioned over the main grandstand
 with m.at(-59.25,.2,0,pi/2),st.at(-59.25,.2,0,pi/2):
  for j,x in enumerate(row(7,9.16)):
   def roof(u,v):
    rx=(u-.5)*9.16;ry=21.1*(v-.5)
    r=sqrt((rx/4.58)**2+((v-.68)/.42)**2+.001)
    h=13.43+5.05*exp(-r*1.46)+.74*(v-.5)**2+.25*cos(v*pi*2)
    return x+rx,ry,h
   m.patch(roof,18,22,'white',True)
   st.rod((x,3.81,7.3),(x,3.81,19.42),.107,'silver',10)
   st.ball(x,3.81,19.49,.154,'chalk')
   for v in [0,1]:
    st.path([roof(u,v) for u in grid(0,1,26)],.087,'foam',6)
    for u in [0,1]:st.rod((x,3.81,19.36),roof(u,v),.027,'gray',5)
   for u in [0,1]:
    st.path([roof(u,v) for v in grid(0,1,18)],.073,'foam',6)
   st.rod((x,8.65,.1),(x,6.86,13.98),.209,'white',9,.155)
   st.rod((x,7.2,9.),(x,-9.64,13.41),.113,'white')
   st.rod((x,-9.64,13.41),roof(.5,0),.11,'white')
   st.rod((x,6.87,13.02),(x,-9.64,13.41),.098,'silver')
   st.rod((x,8.36,4.42),(x,3.81,19.35),.07,'steel')
   if j>0:st.rod((x-9.16,3.81,19.38),(x,3.81,19.38),.033,'steel')
   for p in S:st.rod((x,7.53,6.8),(x+p*3.9,6.88,13.42),.092,'white')
  st.box(0,5.23,6.16,64.,5.3,5.37,'chalk')
  st.box(0,2.48,7.93,63.4,.35,1.58,'glass3')
  for xx in row(30,2.15):st.box(xx,2.27,7.98,.124,.19,1.71,'silver')
  st.box(0,2.1,9,65,1.31,.38,'white')
  st.box(0,3.3,6.92,64,2.71,.36,'trim')
  st.box(0,6.76,9,64.6,6.32,.26,'roof2')
  st.box(0,-1.94,4.08,24,.74,1.63,'szu')
  st.text('深圳大学',0,-2.335,4.135,.99,'white','kai',.35,.04)
  for d in S:st.text('SHENZHEN UNIVERSITY',d*7.74,-2.343,4.12,.382,'porcelain','en',.14,.03)
 m.finish('七峰白色张拉膜顶棚',8);st.finish('主看台 · 转播席与钢索',8)
def lights():
 m=M(F)
 for i in S:
  for j in S:
   x=i*56;y=j*68
   with m.at(x,y,0,atan2(y,x)-pi/2):
    m.cyl(0,0,1.1,1.36,2.2,'stone',10)
    m.cyl(0,0,18.8,.64,37,'steel',12,.31)
    m.box(0,0,37.2,8.94,.4,3.64,'slate')
    for a in row(11,.784):
     for z in row(4,.83,37.2):
      m.rod((a,-.14,z),(a,-.59,z-.18),.329,'steel',8,.34)
      m.rod((a,-.59,z-.18),(a,-.611,z-.188),.29,'paper',8)
    m.box(0,.45,35.4,9.56,1.52,.16,'steel')
    for a in S:
     m.rod((0,.12,31.2),(a*3.57,.12,35.7),.161,'steel')
     m.cyl(a*4.4,0,37.3,.105,4.2,'trim',7)
 # LED clock beyond north curve
 with m.at(0,108.3,0,0):
  for x in S:m.cyl(x*4.6,0,5.92,.266,11.92,'steel')
  m.box(0,0,12.2,14.5,.8,5.85,'ink');m.box(0,-.44,12.2,14.12,.14,5.49,'navy')
  m.text('深圳大学',0,-.56,12.91,1.34,'white','kai',.26,.044)
  m.text('SHENZHEN  UNIVERSITY',0,-.57,11.15,.554,'cream','en',.12,.045)
 # training and team benches
 for s in S:
  with m.at(-49.5,s*13.6,.12,pi/2):
   for u in row(12,.67):
    m.box(u,0,.25,.608,.5,.43,'seatblue');m.box(u,.22,.59,.607,.12,.65,'azure')
   for x in row(6,1.67):m.path([(x,.69,.04),(x,.69,1.72),(x,.46,2),(x,.05,2.11),(x,-.9,2.11)],.044,'steel')
   m.box(0,0,2.15,8.53,1.96,.114,'aqua');m.box(0,.75,1.1,8.53,.089,1.95,'glass2')
  # clearance for athletes
  for i in range(9):
   x=50.25;y=4.5+i*8.21
   m.box(x,y*s,.67,.35,7.68,1.1,'szu' if i%2 else 'teal')
   m.text('深圳大学' if i%2 else 'SHENZHEN UNIVERSITY',x-.2,y*s,.69,.57 if i%2 else .30,'white','kai' if i%2 else 'en',.11,.02,-pi/2)
 m.finish('球场灯架 · 记分牌 · 替补席',8)
def perimeter():
 b=M(F)
 for s in S:
  for xx in row(15,8.65):
   y=A+sqrt(max(1,72**2-xx**2))
   if xx<-49 and s==1:continue
   addplant(b,xx,y*s,-.09,R(.77,1.16),'tree',lv=0)
  for y in row(13,8.35):addplant(b,72.9*s,y,0,R(.77,1.225),'palm' if s==-1 else 'tree',lv=0)
 for d in S:
  for j in range(5):
   y=d*(j*6.63+14.)
   b.box(-69.73,y,1.12,.2,6.6,2.03,'glass')
   b.box(-69.82,y+3.28,1.18,.48,.3,2.25,'chalk')
 b.finish('场外连廊',8)
def build():
 field();bleachers();canopy();lights();perimeter();log('田径场完成')
