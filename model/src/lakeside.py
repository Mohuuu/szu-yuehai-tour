from placements import *
from grove import plant,addplant,instancegroup,clumps
from furniture import *
import timing as tm
def bridges():
 for id in [231304733,1275154044,231304732]:
  ls=W[id][1]
  base=.59 if id==231304732 else .4
  m=M()
  if id==1275154044:
   ln=LineString(ls).offset_curve(1.)
   ls=list(ln.coords)
  for i,(p,q) in enumerate(zip(ls,ls[1:])):
   dx,dy=sub(q,p);w=2.66 if id!=231304732 else 2.3
   ang=atan2(dy,dx);ln=hypot(dx,dy)
   with m.at(*mid(p,q),base,ang):
    m.box(0,0,-.165,ln+.06,w,.26,'73503A')
    n=ceil(ln/.21)
    for j,x in enumerate(row(n,ln/n)):
     m.box(x,0,0,ln/n-.013,w,.089,pick(['A7754F','wood','B28662','B37A51']))
    for s in S:
     y=(w/2-.12)*s
     for u in [1.06,.72,.36]:m.box(0,y,u,ln+.13,.11 if u==1.06 else .06,.076 if u==1.06 else .046,'wood' if u==1.06 else 'slate')
     for j,x in enumerate(grid(-ln*.5,ln*.5,round(ln/1.49)+1)):
      if 0<j<round(ln/1.49) or id!=231304732:
       m.box(x,y,.471,.131,.131,1.15,'cedar')
       m.box(x,y,1.079,.182,.182,.091,'slate')
       if j%2==0:m.cyl(x,y,-.34,.105,.83,'cedar',8)
    if i==0 or i==len(ls)-2:
     for s in S:
      if (s==-1 and i>0) or (s==1 and i<len(ls)-2):continue
      n=round(base/.128)
      for j in range(n):m.box(s*(ln*.5+.175+j*.35),0,-(j+1)*base/n-.054,w*.162,w,.205,'stone')
  if id==231304732:
   for p in ls[1:-1]:
    m.cyl(*p,base-.117,1.52,.354,'wood',8)
    m.cyl(*p,.27,.54,.47,'stone',9)
  m.finish('文山湖 · '+{231304732:'九曲桥',231304733:'小拱桥',1275154044:'亲水长廊'}[id],3)
def deck():
 # Low stilted bird shelter and pavilion on the sheltered spit.
 global dock
 dock=(-506.83,56.8,.0,D(-149))
 m=M(dock)
 m.box(0,0,.322,21,6.2,.22,'cedar')
 for x in row(89,.236):m.box(x,0,.478,.224,6.3,.101,pick(['AD7955','B7906F','C19671']))
 for x in row(9,2.53):
  for y in (-2.61,0,2.61):m.cyl(x,y,.18,.177,.53,'70533D',10)
 for x in row(15,1.46):
  m.box(x,2.96,1.03,.14,.14,1.114,'936B49')
 for z in [.86,1.5]:m.box(0,2.96,z,20.71,.114,.142,'wood')
 for i in range(4):m.box(-8.12,3.32+.33*i,.439-.115*i,3.2,.364,.185,'wood')
 with m.at(5.86,0,.537,pi/6):
  for c,s in ring(6):
   m.cyl(2.68*c,2.68*s,1.44,.119,2.9,'cedar')
   m.cyl(2.68*c,2.68*s,.23,.195,.42,'slate')
  for z,r,top,h in ((2.9,3.74,1.39,.95),(3.95,2.16,.092,.82)):
   m.cyl(0,0,z-.06,r,.16,'silver',6,smooth=False)
   m.cyl(0,0,z+h*.5,r,h,'slate',6,top,False)
   for c,s in ring(6):m.rod((r*c,r*s,z),(top*c,top*s,z+h),.042,'steel',6)
  m.cyl(0,0,3.854,1.56,.46,'wood',6)
  m.ball(0,0,4.837,.134,'gray')
  bench(m,0,.8,0)
 with m.at(-2.88,.3,.537):
  m.box(0,0,1.25,5.81,3.65,2.5,'wood')
  for xx in row(35,.167):m.box(xx,-1.823,1.28,.045,.04,2.5,'cedar')
  for x in (-1.43,1.43):
   m.box(x,-1.862,.9,1.36,.076,1.82,'ink')
   m.box(x,-2.015,1.78,1.52,.37,.15,'cedar')
   for s in S:m.box(x+s*.756,-1.883,.89,.095,.096,1.82,'cream')
   m.beam((x,-1.91,.02),(x,-4.33,-.389),1.1,.098,'wood')
   for yy in np.arange(2,4.32,.24):m.box(x,-yy,-(yy-1.91)*.17+.116,1.04,.072,.042,'cedar')
  for s in S:
   m.face([(s*2.9,-1.84,2.47),(s*2.9,1.84,2.47),(s*2.9,0,3.52)],'wood')
   m.beam((0,s*2.4,2.24),(0,0,3.59),7.16,.19,'slate')
   m.box(0,2.42*s,2.24,7.24,.162,.21,'silver')
   for xx in row(24,.304):m.rod((xx,s*2.43,2.36),(xx,0,3.67),.032,'steel',5)
 m.finish('湖畔鸟舍与观鸟亭',3)
 # Eastern strolling terrace
 m=M((-451,64,0,D(9)))
 m.box(0,0,.095,10.,31.,.15,'paver')
 for y in row(13,2.31):m.box(0,y,.168,10,.034,.015,'chalk')
 for y in (-10,-2,6,12):
  bench(m,.44,y,.175,-pi*.5,2.36);addplant(m,3,y-.8,.14,1.13,'palm')
  if y in (-10,6):streetlight(m,4,y-2,.12,pi*.5,4.4)
 m.finish('湖岸石阶与长椅',3)
def reeds(k):
 m=M()
 # small, broad canna leaves
 for t in range(19):
  a=R(0,pi2);r=R(.04,.49)
  with m.at(r*cos(a),r*sin(a),0,a+R(-1.,1.)):
   h=R(.47,1.29);w=R(.06,.139);l=R(.24,.57)
   m.patch(lambda u,v:(l*u**1.47,w*(v-.5)*2*sin(pi*u)**.8,h*u*(1.51-.522*u)-abs(v-.5)*.08*sin(pi*u)),5,2,pick(['46925F','4B9D60','689E4E','6AAB59','94B34D']))
 for t in range(4):
  x,y=R(-.28,.28),R(-.23,.23);z=R(.98,1.56)
  m.rod((0,0,0),(x,y,z),.022,'699957',5)
  if k!=0:
   for h in range(4):
    dx,dy=polar(.064,h*2.4);col=pick(['F8783C','F54A36','FF8B51'] if k==1 else ['F49F90','EB506B','EF7F79','FA8B7A'])
    m.ball(x+dx,y+dy,z+h*.063,(.056,.057,.11),col,1,True,.18)
 return m.finish('水生美人蕉 '+str(k+1),3,hidden=True)
def shore():
 m=M()
 pts=defaultdict(list)
 for poly in [lake,*parts(lower)]:
  ln=poly.exterior;up=poly==lake
  for d in np.arange(.42,ln.length,1.12 if up else 1.89):
   x,y=ln.interpolate(d).coords[0]
   tx,ty=ln.interpolate(d+.65).coords[0]
   theta=atan2(ty-y,tx-x)
   a=theta+pi/2*(1 if ln.is_ccw else -1)
   # reserves for bridges/boardwalk
   if up and ((-492<x<-458 and 59<y<82) or (-519<x<-493 and 50<y<68) or (-527<x<-518 and y<33)):continue
   if rand()<.76:
    u,v=add((x,y),polar(R(-.16,.24),a));sz=R(.32,.93)
    m.ball(u,v,.081,(sz,sz*.67,sz*R(.39,.84)),pick(['9C9484','BDB6A5','BAA798','838780','B2AA99']),2,False,.22,theta)
   p=sin(d*.11)-.69*cos(d*.27)+.216*sin(d*.97)
   if up and p<-.18:
    for j in range(2 if p<-.47 else 1):
     u,v=add((x,y),polar(R(.06,.88),a+R(-.33,.33)));sz=R(.53,.94)
     pts[pick([0,0,1,2])].append(((u,v,.015),R(0,pi2),(sz,sz,sz)))
   if rand()<.53:
    u,v=add((x,y),polar(R(1.1,2.28),a+pi))
    if not water.contains(Point(u,v)):plant(u,v,.026,R(.77,1.66),'bloom' if rand()<.14 else 'hedge',lv=0)
   if rand()<.108:
    u,v=add((x,y),polar(R(2.38,4.32),a+pi))
    if up and (Point(u,v).distance(Point(-507,56))<14 or Point(u,v).distance(Point(-449,64))<17 or -531<u<-518 and v<47):continue
    if not water.contains(Point(u,v)) and sitebuilt.distance(Point(u,v))>1.2:plant(u,v,-.05,R(.74,1.26),pick(['palm','tree','tree','flower','tree']),lv=int(up))
 m.finish('文山湖 · 叠石驳岸',3)
 for k,b in pts.items():instancegroup(reeds(k),b,'美人蕉 · %d 丛'%len(b),3)
def build():
 bridges();deck();shore()
