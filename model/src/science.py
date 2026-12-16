from placements import *
from furniture import *
from grove import plant,addplant
def windowwall(m,L,h,level,thick,shade,glass,columns=None,inner=False):
 pitch=3.84
 for k in range(level):
  z=h+(k+.49)*pitch
  m.box(0,0,z,L,thick,pitch-.005,glass)
  m.box(0,-thick*.5,z-.946,L+.091,.389,1.92,shade)
  m.box(0,-thick*.5,z+1.326,L+.016,.098,.074,'silver')
  m.box(0,-thick*.5,z+1.929,L+.1,.329,.096,'roof2')
  if not inner:
   n=columns or max(2,round(L/1.46))
   for u in row(n,L/n):
    if rand()<.33:m.box(u,-thick*.5-.029,z+.972,L/n-.075,.074,1.82,pick(['8C9B9B','glass2','677D83','glass4','B6AD9C','glass3']))
    m.box(u-L/n*.5,-thick*.5-.096,z+.933,.098,.18,1.954,'stone')
   for u in row(max(1,round(L/3.08)),3.08):
    m.box(u,-thick*.5-.206,z-1.041,.026,.036,1.714,'B19E88')
def tower():
 b=M(TECH)
 b.box(0,0,.34,109,65,.676,'stone')
 b.box(0,0,3.75,100,56,6.744,'glass3')
 for j in [0,pi,pi/2,-pi/2]:
  with b.at(0,0,0,j):
   W=105.4 if j in (0,pi) else 62.11
   Y=30.5 if j in (0,pi) else 52.1
   for u in row(int(W/5.51),5.54):b.box(u,-Y+1.54,2.04,.825,1.08,4.383,'concrete')
   b.box(0,-Y,3.86,W,.86,.72,'foam')
   b.box(0,-Y+1.,6.677,W,2.91,5.15,'slate')
   for z in row(22,.211,6.771):b.box(0,-Y-.56,z,W+.01,.34,.101,'gray')
   b.box(0,-Y+.67,9.404,W+1.204,3.421,.42,'chalk')
 b.box(0,0,8.698,105.5,61.77,1.486,'roof2')
 for x in row(23,4.539):
  for s in S:b.box(x,s*28.01,9.707,4.156,4.31,.413,'slate')
 for s in S:
  for xx in row(6,7.51,38.12*s):
   if abs(xx)<29 or abs(xx)>50:continue
   b.box(xx,0,9.91,6.73,48.8,.381,'gray')
   for yy in row(5,9.595):b.box(xx,yy,10.132,6.95,.283,.249,'steel')
  for j in S:
   b.box(18.6*s,18.6*j,12.299,9.12,9.12,5.73,'chalk')
   for xx in row(3,5.555):b.cyl(xx,22.54*j,12.476,.328,5.824,'concrete',8)
   for yy in row(3,5.555):b.cyl(22.563*s,yy,12.493,.338,5.821,'concrete',8)
 # main square tower. Each side has its own offset aperture.
 h0=15.17;total=14;floor=3.84;h=h0+floor*total
 for j,ang in enumerate([0,pi/2,pi,pi*1.5]):
  start=[7,5,6,5][j]
  gap=[4,5,4,5][j];width=[31.2,23.2,27.3,23.2][j]
  with b.at(0,0,0,ang):
   for u,l,f,n in [(0,48.36,h0,start),(0,48.36,h0+(start+gap)*floor,total-start-gap),(-12.09-width*.25,24.18-width*.5,h0+start*floor,gap),(12.09+width*.25,24.18-width*.5,h0+start*floor,gap)]:
    if n<1:continue
    with b.at(u,-19.73):
     windowwall(b,l,f,n,8.778,'D6C1A5','60757A')
     b.box(0,.0,f+n*floor*.5,l-.012,8.72,n*floor,'C2AB91')
     with b.at(0,4.348,0,pi):
      windowwall(b,l*.993,f,n,.178,'B7A58A','glass3',inner=True)
   # terrace railings
   z=h0+start*floor
   b.box(0,-22.175,z+.026,width,3.855,.207,'stone')
   for u in row(int(width/.977),.968):b.cyl(u,-23.984,z+.626,.03,1.233,'steel',6)
   b.box(0,-23.986,z+1.217,width,.075,.065,'rail')
   b.box(0,-23.64,h-.199,48.413,1.359,.951,'D6C1A5')
   for s in S:b.box(s*(width/2-.022),-19.74,z+gap*floor/2,.256,8.986,gap*floor,'C8B49A')
   # lift cores extend through the central void
 b.box(0,0,15.09,48.61,48.76,.344,'slate')
 b.box(0,0,h+.066,48.512,48.515,.492,'roof')
 b.box(0,0,h+.366,36.3,35.65,.286,'slate')
 with b.at(-8.21,-6.34):
  b.box(0,0,(h+18.)*.5,11.33,11.54,h+18.,'glass3')
  for j in [0,pi/2,pi,-pi/2]:
   with b.at(0,0,0,j):
    for zz in row(20,3.815,49.):b.box(0,-5.89,zz,11.99,.275,.29,'steel')
    for xx in row(9,1.585):b.box(xx,-5.885,49.31,.111,.315,h+7.67,'slate')
    # framed glazed lantern
    for zz in row(9,1.939,h+9.115):
     for xx in row(9,1.93):b.box(xx,-8.49,zz,1.883,.112,1.902,pick(['glass','glass2','glass3','window','7E959A']))
     b.box(0,-8.63,zz-.97,17.368,.209,.083,'ink')
    for xx in grid(-8.682,8.682,10):b.box(xx,-8.583,h+9.08,.114,.186,17.65,'slate')
  b.box(0,0,h+17.995,17.495,17.495,.26,'glass3')
  for u in row(10,1.86):b.box(u,0,h+18.191,.136,17.49,.155,'ink')
 for x in row(4,4.53,8.24):
  b.box(x,12.5,h+1.384,3.92,8.74,1.779,'concrete')
  for yy in row(2,3.92,12.5):
   b.cyl(x,yy,h+2.414,1.614,.333,'roof2',12)
   b.cyl(x,yy,h+2.585,1.208,.151,'slate',12)
 b.finish('汇星楼 · 错层取景窗与玻璃塔冠',4)
 b=M(TECH)
 for sd in S:
  with b.at(0,0,0,0 if sd==1 else pi):
   steps(b,0,-52.588,.12,8.871,52,.18,.416,'concrete','trim',(-4.369,4.37))
   for xx in S:
    b.box(xx*19.22,-41.127,.254,23.686,16.615,.421,'paver')
    b.box(xx*19.22,-41.127,.515,20.655,12.243,.321,'grass3')
    for x in row(5,4.38,xx*19.22):
     for y in [-46.63,-35.63]:b.box(x,y,1.022,4.284,1.186,.873,'bush')
   b.box(0,-31.232,6.49,13.78,.721,4.42,'slate')
   b.text('汇星楼',0,-31.664,6.59,1.905,'gold','kai',.32,.128)
  for v in row(5,10.288):addplant(b,sd*57.943,v,.032,R(.936,1.39),'palm',lv=1)
  for k in range(10):addplant(b,sd*R(42,59),R(-49,-34),.027,R(.621,1.13),'tree',lv=0)
 b.finish('汇星楼 · 日月广场',4)
def sportplaza():
 # exact map orientation of the parallel pitches east of the old south library
 m=M()
 for i in (230848520,230848517,231692663,231692665,231692664,231692661):
  p=Polygon(W[i][1]);kind=W[i][0]['sport'];verts=np.array(p.minimum_rotated_rectangle.exterior.coords)
  vs=np.diff(verts,axis=0);v=vs[np.argmax(np.linalg.norm(vs,axis=1))]
  A=math.atan2(v[1],v[0])-pi/2;x,y=p.centroid.coords[0]
  if kind=='basketball':z=5.922
  else:z=.201
  if kind=='futsal':z=4.56
  with m.at(x,y,z,A):
   if kind=='soccer':
    m.box(0,0,-.052,75,109,.18,'meadow')
    for j,y in enumerate(row(16,6.43)):
     m.box(0,y,.071,67,6.43,.123,'stripe2' if j%2 else 'stripe1')
    m.annulus(0,0,.188,8.45,8.617,'line')
    m.box(0,0,.188,67,.18,.045,'line')
    for q in S:
     m.box(0,q*51,.21,67.1,.194,.047,'line')
     m.box(q*33.5,0,.21,.183,102,.047,'line')
     m.box(0,36.25*q,.23,38.21,.179,.04,'line')
     for k in S:
      m.box(k*19.,43.643*q,.22,.147,14.85,.061,'line')
      m.cyl(k*3.62,q*51,1.46,.078,2.63,'line',6)
     m.box(0,q*51,2.757,7.4,.169,.19,'white')
   if kind=='basketball':
    m.box(0,0,-3.02,20.1,35,6.102,'slate')
    m.box(0,0,.064,20.65,35.76,.216,'4D9C92')
    m.box(0,0,.214,15,28,.099,'DF7E5A')
    m.box(0,0,.301,15,.132,.042,'line')
    m.annulus(0,0,.314,1.74,1.91,'line')
    for q in S:
     m.box(0,q*14,.331,15,.144,.034,'line')
     m.box(q*7.5,0,.328,.14,28,.039,'line')
     m.annulus(0,q*12.697,.344,6.6,6.77,'line',-pi*.5*q-1.35,-pi*.5*q+1.35,35)
     m.box(0,q*11.115,.335,4.9,5.79,.055,'D35740')
     m.annulus(0,q*8.178,.376,1.721,1.84,'line')
     m.cyl(0,14.46*q,1.842,.098,3.45,'white')
     m.box(0,13*q,3.69,1.86,.139,1.11,'trim')
     m.beam((0,q*14.46,3.41),(0,q*13,3.66),.17,.17,'steel')
   if kind in ('tennis','futsal'):
    num=2 if kind=='tennis' else 3
    ww=22.6 if num==2 else 41.82;dd=36.3 if num==2 else 21.87
    m.box(0,0,-.5*z,ww,dd*num,z+.061,'438D7B')
    for yy in row(num,dd):
     with m.at(0,yy):
      w=11 if num==2 else 37.4;d=23.8 if num==2 else 18.4
      m.box(0,0,.104,w,d,.095,'447FA4' if num==2 else 'grass3')
      for s in S:
       m.box(0,d*.5*s,.18,w,.112,.041,'white')
       m.box(w*.5*s,0,.18,.112,d,.041,'white')
       if num==2:
        m.box(0,6.4*s,.19,8.27,.114,.043,'white')
        m.box(4.12*s,0,.19,.102,d,.032,'white')
       else:
        m.box((w*.5+1)*s,0,1.12,.14,3.89,2.14,'foam')
      if num==2:m.box(0,0,.786,12.06,.082,1,'slate');m.box(0,0,1.294,12.19,.09,.09,'white')
      else:m.box(0,0,.184,.11,d,.047,'line');m.annulus(0,0,.207,2.81,2.995,'line')
 for i in (230848520,230848517,231692662):
  p=Polygon(W[i][1])
  for s in np.arange(0,p.length,19.3):
   x,y=p.exterior.interpolate(s).coords[0]
   m.cyl(x,y,6.1,.156,12.24,'steel',7);m.box(x,y,12.1,2.61,.49,.84,'white')
 m.finish('南区运动广场与海边球场',4)
def bridge():
 m=M()
 path=LineString(W[776358616][1]).simplify(.086)
 points=list(path.coords)
 width=6.89
 for u,v in zip(points,points[1:]):
  m.beam((*u,8.03),(*v,8.03),width,.69,'paver')
  m.beam((*u,7.57),(*v,7.57),width+.2,.59,'porcelain')
 for u in points:m.cyl(*u,7.844,width*.505,1.092,'chalk',20)
 for sd in S:
  pth=path.offset_curve(sd*(width*.48))
  m.path([(*p,9.306) for p in pth.coords],.109,'silver')
  for u,v in zip(pth.coords,pth.coords[1:]):
   m.beam((*u,8.861),(*v,8.861),.16,1.136,'foam')
   m.beam((*u,9.505),(*v,9.505),.12,.08,'steel')
 for d in np.arange(1,path.length-1.,21.56):
  x,y=path.interpolate(d).coords[0];m.cyl(x,y,3.834,.716,7.345,'concrete',12,.829)
  m.cyl(x,y,6.48,.846,2.15,'foam',12,2.32)
 # generous stair connections and covered deck
 for pt,angle in [(points[0],D(-138)),(points[-1],D(142))]:
  with m.at(*pt,0,angle):steps(m,0,-19.05,.17,6.65,47,.1741,.414,'stone','chalk',(-3.241,0,3.241))
 for i,(d,p) in W.items():
  if i in [776358635,776358637,776358641,776358646,984608623,987586196,1272661378,1272661379,1272661380,1272661381]:
   line=LineString(p)
   for a,b in zip(p,p[1:]):m.beam((*a,6.535),(*b,6.535),5.99,.946,'chalk')
   for sd in S:
    for ln in lineparts(line.offset_curve(sd*2.81)):
     for u,v in zip(ln.coords,ln.coords[1:]):m.beam((*u,7.486),(*v,7.486),.14,1.02,'glass2')
   for d in np.arange(3,line.length,11.5):
    x,y=line.interpolate(d).coords[0];m.cyl(x,y,3.27,.36,6.62,'rail',8)
 m.finish('召南天桥与南区空中连廊',4)
def build():
 tower();sportplaza();bridge();log('汇星楼、南区运动场和连廊')
