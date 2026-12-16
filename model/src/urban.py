from placements import *
import siteplan
import grove
def edges(poly):
 for p in parts(poly):
  p=shp.geometry.polygon.orient(p,sign=1)
  a=list(p.exterior.coords)
  for u,v in zip(a,a[1:]):
   dx,dy=sub(v,u)
   if hypot(dx,dy)>.06:yield (*mid(u,v),atan2(dy,dx),hypot(dx,dy))
def roofkit(m,p,z,q=1.,ac=True):
 # low parapets and occasional stair tower
 for x,y,a,w in edges(p):
  if w>.22:m.box(x,y,z+.29*q,w+.077,.263*q,.65*q,'trim',a)
 b=p.minimum_rotated_rectangle
 interior=p.representative_point();x,y=interior.coords[0]
 _,_,a,w=max(edges(b),key=lambda v:v[3])
 h=min(1.5,max(.38,p.area**.5/34))
 with m.at(x,y,z,a):
  m.box(0,0,1.23*h,6.4*h,4.84*h,2.58*h,'foam')
  m.box(0,0,2.58*h,6.8*h,5.23*h,.31*h,'roof2')
  if ac:
   m.box(0,-2.445*h,1.15*h,.98*h,.085,2.24*h,'gray')
   for u in row(int(3+h),1.29*h):
    m.box(u,3.73*h,.57*h,1.07*h,1.*h,1.18*h,'chalk')
    m.cyl(u,3.73*h,1.165*h,.387*h,.145,'slate',8)
   m.cyl(2.43*h,1.8*h,3.62*h,.054,3.1*h,'rail',6)
def block(i,p,d,custom=None):
 name=d.get('name','');typ=d.get('building','yes')
 south=SOUTH.contains(p.centroid)
 x,y=p.centroid.coords[0];area=p.area
 if area<10:return
 # differentiate old red-brick dorms and pale teaching and lab blocks
 dorm=typ in ('dormitory','apartments') or name.endswith(('斋','轩','阁')) or y<-216 and x<-330
 islab=typ=='university' or name.endswith('楼')
 override={1085792762:10,317029242:5,1455962776:3,231406104:5,231664853:3,231796623:3,231796624:3,971088922:4,231795526:5,231436813:3,938357240:8,1081134194:5,231522459:2,231572980:11,231065254:10,231067701:6,231796343:4,231065256:3,230847104:5}
 levels=int(float(d.get('building:levels',override.get(i,pick([5,6,7]) if dorm else pick([4,5,6]) if area>510 else (2 if area>154 else 1)))))
 levelh=3.12 if dorm else 3.88
 podium=1.05 if area>640 else .22
 skin=pick(['chalk','foam','E3E0D6','F4EBDD','F3E8D7','ivory'])
 if dorm and not south and x<-355:skin=pick(['DEB08E','F7DCC1','EAA482','F0D7B9','E3AB8A','F19F72'])
 if y<-20 and x>-340 or y>813:skin=pick(['porcelain','foam','F1F1E8','E0E3DF'])
 if name in ('办公楼','A座','B座','C座','D座'):skin='porcelain'
 win=pick(['glass3','window','426070','4A6471','4A7A86'])
 if custom:
  levels,levelh,skin,win=custom
 if area<90:levels=1
 h=levelh*levels+podium
 m=M()
 if area>390:
  pad=p.buffer(1.62,quad_segs=2,join_style='mitre')
  m.slab(pad,.025,.115,'stone','slate',False)
 m.slab(p,-.28,h+.28,skin)
 m.slab(p.buffer(.305,join_style='mitre'),h,.295,'roof','trim',False)
 # fins and mullions in true geometry, with greater detail in foreground areas
 detailed=-537<x<233 and 170<y<611 or i in (237484981,230847104,231664853)
 for u,v,a,w in edges(p.simplify(.19)):
  if w<1.5:continue
  with m.at(u,v,0,a):
   ribbon=(i in (230847104,237484981,230847098,230847099,230847100,230847102) or islab and w>17) and not dorm
   if w<=5.6:
    if rand()<.43:continue
    m.box(0,-.03,h/2,w*.37,.12,h-.87,win)
    continue
   if dorm:
    n=max(1,round(w/3.8));ww=(w-.61)/n
    if w<11 and rand()<.48:continue
    for floor in range(levels):
     z=levelh*floor+podium
     m.box(0,-.025,z+.61*levelh,w-.73,.15,1.83,win if floor else 'glass3')
     if detailed or w>20:m.box(0,-.22,z+.24*levelh,w-.61,.46,.14,'foam')
     if w>21 and detailed:
      for x1 in row(n,ww):
       if rand()<.28:m.box(x1,-.129,z+1.62,ww*.6,.09,1.29,pick(['glass','glass2','8C9794']))
    for ix,x1 in enumerate(row(n,ww)):
     m.box(x1-ww*.25,-.171,h*.5,ww*.32,.36,h,skin)
     if detailed:
      m.box(x1+ww*.24,-.15,h*.5,.115,.18,h,'foam')
      if ix%2==0:
       for floor in range(levels):
        z=levelh*floor+podium;m.box(x1-ww*.24,-.44,z+.985,.912,.42,.596,'trim')
        m.box(x1-ww*.24,-.66,z+.985,.711,.039,.408,'gray')
   elif ribbon:
    for k in range(levels):
     z=levelh*k+podium
     m.box(0,-.04,z+levelh*.58,w-.5,.165,levelh*.55,win)
     m.box(0,-.285,z+levelh*.227,w+.085,.57,.32,'chalk')
     if detailed and w>8:
      n=max(1,int((w-.52)/2.76))
      for ix in row(n,(w-.52)/n):
       if rand()<.28:m.box(ix,-.137,z+levelh*.59,(w-.52)/n-.20,.067,levelh*.5,pick(['glass2','glass4','glass','glass3']))
    if w>8:
     n=int(w/(4.65 if detailed else 6.8))
     for ix in row(n,w/n):
      m.box(ix,-.134,h*.55,.22,.19,h*.90,'trim' if detailed else 'gray')
    if name=='办公楼' and w>14:
     m.box(0,-.19,2.4,w,.52,4.65,'glass3')
     for ix in row(round(w/4.4),w/round(w/4.4)):m.cyl(ix,-.74,2.2,.39,4.7,'stone',10)
   else:
    n=max(1,int(w/3.7));ww=w/n
    for k in range(levels):m.box(0,-.06,podium+(k+.55)*levelh,w-.62,.2,levelh*.56,win)
    for ix in row(n,ww):m.box(ix,-.12,h*.5,ww*.36,.26,h,skin)
    m.box(0,-.56,h-.35,w,.94,.4,'trim')
   if w>22 and detailed and i!=230847104:
    m.box(0,-.26,1.68,5.63,.73,3.32,'glass3')
    for xx in [-2.2,-.7,.7,2.2]:m.box(xx,-.66,1.68,.092,.103,3.32,'steel')
    m.box(0,-1.46,3.57,6.9,3.1,.29,'foam')
    for xx in S:m.box(xx*2.91,-2.61,1.8,.195,.20,3.49,'stone')
 if area>184:roofkit(m,p,h+.3,.7 if not detailed else 1,detailed)
 if south and area>850 and p.area>2030:
  for x0,y0,aa,w in sorted(edges(p),key=lambda u:u[3],reverse=True)[:2]:
   with m.at(x0,y0,0,aa):
    for x1 in row(int(w/3),2.92):m.box(x1,-.47,.5*h,.36,1.21,h+.5,'foam')
 n=(name or ('校舍' if area>350 else '附楼'))+' · '+str(i)[-4:]
 ob=m.finish(n,9)
 if ob:
  ob['OSM way']=str(i);ob['楼层表现']=levels
def background():
 # Existing city context with simple strips and cores.
 pool=defaultdict(M)
 reserved=[]
 for i,poly in building_ids.items():
  if i in campbuildings or poly.is_empty or poly.area<85:continue
  p=max(parts(poly),key=lambda p:p.area).simplify(.37,preserve_topology=True)
  x,y=p.centroid.coords[0]
  if not (-1430<x<1200 and -1160<y<1460) or p.area>18000:continue
  if p.distance(campus)<1.8:continue
  d=W[i][0];t=d.get('building')
  mat=pick(['B5C2C4','D5D6CF','B7C7C9','9EB3BA','CED1CE','D1C9BC','B9C0BC','D3D3CB','94ADB4'])
  glass=pick(['7899A5','8BA5B0','92B1BE','7E9EAC','8CA3A8','88A3AB','A0B3B7'])
  k=d.get('building:levels')
  try:ht=float(d.get('height','0').split()[0].strip('m'))
  except:ht=0
  if ht==0 and k:
   try:ht=int(float(k))*(3.2 if t in ('apartments','residential') else 3.94)
   except:pass
  if not ht:
   ht=R(18,62) if p.area>440 else R(8,24)
   if p.area>1700:ht=R(37,102)
   if t in ('residential','apartments') and x>128 and y>193:ht=R(54,96)
  if 150<x<310 and 278<y<520:ht=min(ht,81.)
  if -850<x<-660 and 50<y<424:ht=min(ht,47.)
  if -134< x <451 and 945<y<1130:ht=min(ht,41.)
  ht=min(ht,263)
  m=pool[(int((x+1800)//590),int((y+1350)//560))]
  m.slab(p,-.25,ht+.26,mat,glass,False)
  near=p.distance(campus)<580
  for ux,uy,a,w in edges(p):
   if w<5.5:continue
   with m.at(ux,uy,0,a):
    floors=max(1,int(ht/(4.31 if near else 8.5)))
    if w<8 or rand()<.12:
     m.box(0,-.109,ht*.5,w*.71,.26,ht,mat)
    elif rand()<.73:
     for z in row(floors,ht/floors,ht/2):m.box(0,-.15,z,w+.31,.36,ht/floors*R(.18,.39),mat)
     if w>16:
      for ix in S:m.box(ix*(w*.5-1),-.225,ht*.5,2.08,.48,ht,mat)
    else:
     n=max(2,round(w/4.8))
     for ix in row(n,w/n):m.box(ix,-.225,ht*.5,.82,.53,ht,mat)
     m.box(0,-.23,ht-.73,w+.5,.52,1.7,mat)
  if p.area>450:
   a,b=p.representative_point().coords[0];sz=min(16.,sqrt(p.area)*.36)
   m.box(a,b,ht+1.91,sz,sz*.84,4.,mat)
   m.box(a,b,ht+3.93,sz+.17,sz*.84+.16,.23,'roof2')
  reserved.append(p)
 for i,m in enumerate(pool.values()):m.finish('南山街区 · %02d'%(i+1),12)
 # Faint silhouettes fill only the far horizon.
 m=M();sides=[('x',-1520),('x',1285),('y',-1210),('y',1515)]
 for d,q in sides:
  for ix in range(55):
   x,y=(q+R(-111,116),ix*59-1443)
   if d=='y':x,y=y,x
   w,h=R(21,49),R(35,160)
   m.box(x,y,h*.5-.5,w,w*.94,h,pick(['93AFB8','91ABB4','8DAAB8','B3BEBF','B9C8CD']))
   m.box(x,y,h+2,w*.62,w*.59,6,'A0B9C0')
 m.finish('远景楼群',12)
 # Stylised needle to the south and an arch landmark north of Shennan Rd.
 m=M((-13,-1582,0,.22))
 for j in range(27):
  z1=j*14.;z2=z1+14
  rr=lambda z:44*max(.008,1-(z/393)**2.3)**.63
  m.cyl(0,0,z1+7,rr(z1),14,'skyglass',40,rr(z2))
  m.cyl(0,0,z1+.64,rr(z1)+.18,1.18,'trim',40,rr(z1+1))
 for u,v in ring(32):
  m.path([(rr(z)*u,rr(z)*v,z) for z in grid(0,386,24)],.47,'silver')
 m.finish('后海远景 · 春笋',12)
 m=M((400,1140,0,.25))
 outer=[(47,0)]+[(47*cos(u),109+70*sin(u)) for u in grid(0,pi,55)]+[(-47,0)]
 inner=[(-20.4,0)]+[(20.4*cos(u),97+28*sin(u)) for u in grid(pi,0,45)]+[(20.4,0)]
 m.polyXZ(outer+inner,-21,42,'skyglass')
 for x in row(53,1.76):
  h=109+70*sqrt(max(.002,1-(x/47.)**2))
  base=0 if abs(x)>20.36 else 97+28*sqrt(max(0.,1-(x/20.4)**2))
  for u in S:
   m.box(x,u*21.05,(h+base)*.5,.31,.36,h-base,'steel')
   for z in np.arange(4,h-1.,5.052):
    if z>base:m.box(x,u*21.12,z,1.77,.22,.68,'glass2')
 m.finish('深南大道 · 拱顶远景',12)
def additions():
 from siteplan import spare
 # Occupied but under-mapped blocks along the west side of campus.
 for ix,(x,y,w,d,ang,n,nm) in enumerate([(-558,263,72,21,.01,5,'汇真楼'),(-545,225,23,63,-.02,5,'实验楼'),(-492,241,53,21,.08,4,'汇英楼'),(-567,196,75,18,.03,5,'汇光楼'),(-624,109,59,24,.87,5,'西区楼群'),(-438,74,41,15,.57,3,'水岸连廊'),(-612,-132,60,14,.34,10,'西南公寓'),(-642,-159,45,14,.4,8,'西南公寓'),(-451,-76,41,14,.65,8,'乔苑宿舍'),(-419,-35,29,17,.92,7,'乔苑宿舍'),(-716,-128,55,16,1.2,6,'西南宿舍'),(-757,-157,51,16,1.2,6,'西南宿舍'),(-206,-348,80,32,.61,6,'南区教学楼'),(-62,-183,100,20,.72,5,'南区科研楼'),(-367,798,70,14,-.63,5,'汇文楼 · 连廊'),(-356,823,67,18,-.67,6,'汇文楼'),(-189,861,86,28,.015,5,'艺术教学楼')]):
  p=owrect((x,y,0,ang),0,0,w,d)
  if p.intersection(sitebuilt).area>.15*w*d or p.intersection(water).area>11:continue
  spare.append(p.buffer(3))
  block(-ix-1,p,{'name':nm,'building':'dormitory' if y<0 and x<-359 else 'university','building:levels':str(n)})
 # Alumni square
 b=M((-55,523,0,D(13.8)))
 b.box(0,0,.056,75,60,.1,'paver')
 b.box(0,-2,.115,56,38,.065,'grass2')
 for i in S:
  b.box(i*30.,0,.133,1.3,45,.1,'trim')
  for j in row(6,9):grove.addplant(b,i*34,j,.1,1.08,'palm',lv=0)
 b.finish('校友广场',9)
def build():
 log('校园建筑轮廓数',len(campbuildings))
 for i,g in sorted(campbuildings.items()):
  if i not in hero_ids:block(i,g,W[i][0])
 additions();log('教学区与其他宿舍')
 background();log('南山远景')
