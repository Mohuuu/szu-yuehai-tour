from placements import *
import grove
from grove import plant,addplant
rng=np.random.default_rng(1983)
spare=[]
def patch(m,p,z,mat):m.slab(p,z,0,mat)
def streetline(m,path,w,z,mat):
 p=LineString(path)
 for a,b in zip(path,path[1:]):
  dx,dy=sub(b,a)
  if hypot(dx,dy)>.09:m.box(*mid(a,b),z,hypot(dx,dy)+.03,w,.007,mat,atan2(dy,dx))
def dotted(m,p,w,z,mat,period=8,dash=3,start=2):
 for d in np.arange(start,p.length-dash-.3,period):
  a=p.interpolate(d).coords[0];b=p.interpolate(d+dash).coords[0]
  m.box(*mid(a,b),z,hypot(*sub(a,b)),w,.012,mat,atan2(*sub(b,a)[::-1]))
def build_roads():
 # Hierarchy of roads, generous verges, stone borders, asphalt and paint.
 group=defaultdict(list);dashes=M();borders=M()
 paths=[];centres=[]
 region=rect(-1700,-1350,1210,1520)
 wdict={'footway':2.25,'steps':3,'path':1.74,'service':5.8,'residential':7.1,'unclassified':8.2,'pedestrian':4.45,'primary':13,'secondary':10,'tertiary':9,'motorway':14,'trunk':14,'cycleway':2.4,'trunk_link':7,'primary_link':8,'secondary_link':7,'motorway_link':8,'living_street':5}
 for i,(d,p) in W.items():
  tag=d.get('highway','')
  if tag not in wdict or len(p)<2 or i in (220071398,220071403,220071397,234216372,971088921,222088984,239872135,587399988,611264727,239872943,239872944):continue
  if d.get('tunnel')=='yes' or d.get('layer','0').startswith('-'):continue
  line=LineString(p);wd=wdict[tag]
  if not line.intersects(region):continue
  here=campus.distance(line.centroid)<40
  if here and tag=='service':wd=6.35
  if not here and wd<4:continue
  if tag=='pedestrian' or wd<5:clss='path'
  elif wd>8.8:clss='artery'
  else:clss='road'
  if tag=='trunk' and not here:wd=15.5
  if line.distance(Point(67,671))<112 and clss=='road' and tag=='unclassified':wd=8.4
  if d.get('area')=='yes' and len(p)>2:poly=Polygon(p).buffer(0)
  else:poly=line.intersection(region).buffer(wd/2,quad_segs=4,join_style='round')
  if poly.is_empty:continue
  group[clss].append(poly)
  if clss!='path' and line.length>20:
   if not here or tag not in ('service','living_street'):
    centres.append((line.intersection(region),wd,clss))
   if here:paths.append((line,wd))
 # known frontage and connections
 additions=[([(-659,329),(-590,329)],19),([(-597,329),(-577,342),(-489,342)],7.5),([(-597,329),(-577,316.5),(-490,316.5)],7.5),(arc(-468.5,323.8,26,0,pi2,80),7.7),([(-9,461),(-1,479),(16,483),(83,496.4),(109,523),(119,570)],6.9),([(-10,459),(-9,461)],7), ([(64.8+16.4*cos(u),675.2+21.2*sin(u)) for u in grid(0,pi2,80)],8.2), ([(85,579),(50,559),(0,517),(-16,493),(-29,483)],5)]
 for p,w in additions:group['road'].append(LineString(p).buffer(w/2,quad_segs=6))
 for k in list(group):
  group[k]=unary_union(group[k]).buffer(0).simplify(.038,preserve_topology=True)
 verge=unary_union([group['road'].buffer(2.45,quad_segs=3),group['artery'].buffer(3.25,quad_segs=3),group['path'].buffer(.26,quad_segs=3)]).simplify(.05)
 # Local plazas cover their share of paving.
 for g,z,m,name in [(verge,.018,'gravel','人行道与路肩'),(group['path'],.029,'paver','石板步道'),(group['artery'],.034,'808A90','南海大道 · 深南大道 · 白石路'),(group['road'],.045,'asphalt','环校园路')]:
  b=M();patch(b,g,z,m);b.finish(name,10)
 for key in ('road','artery'):
  kerb=group[key].buffer(.156,quad_segs=2).difference(group[key])
  patch(borders,kerb,.06,'trim')
 borders.finish('步道缘石',10)
 for g,w,k in centres:
  for line in lineparts(g):
   if line.length<10:continue
   if k=='artery':
    for i in S:
     for q in lineparts(line.offset_curve(i*w*.16)):dotted(dashes,q,.14,.048,'lane',11,4.35)
   elif line.distance(campus)<85:dotted(dashes,line,.105,.061,'FFE1A0',7.5,3)
 dashes.finish('沥青路面 · 分道线',10)
 return verge,paths
def terrain():
 b=M();b.box(0,0,-.7,7500,7500,1.18,'9CAFA1')
 patch(b,campus.buffer(.7),.0,'grass')
 # soft edge of green cover in the neighbourhood
 patch(b,campus.buffer(12),-.036,'grass3')
 coast=water.buffer(1.25,quad_segs=3)
 patch(b,coast,.045,'stone');patch(b,water.buffer(.47,quad_segs=3),.055,'B7D8C4')
 for p in parts(water):patch(b,p,.071,'lake' if p.area>2000 else 'pond')
 patch(b,fields,.052,'grass2')
 b.finish('粤海校区 · 两片校园与水域',10)
 # Rolling wooded land, and a fading skyline of distant mountains.
 m=M()
 for x,y,r,d,h in mounds:
  m.patch(lambda u,v: (x+r*(u*2-1),y+d*(v*2-1),lift(x+r*(u*2-1),y+d*(v*2-1))-.065),76 if y<100 else 30,69 if y<100 else 29,'grass3')
 m.finish('杜鹃山 · 荔枝林',10)
 m=M()
 for k in range(3):
  r=2160+k*460
  def peak(u,v):
   a=pi2*u
   h=213+66*k+71*sin(7*a+5*k)+44*sin(16*a+1.1*k)+22*sin(35*a)+13*cos(57*a+3*k)
   q=r+v*640+123*sin(a*18+k)
   return -260+q*cos(a),231+q*sin(a),-4+h*sin(v*pi)
  m.patch(peak,180,8,['6F8F84','88A69B','ADC5B8'][k],False)
 m.finish('远山',12)
mounds=[(-224,-10,154,110,32),(-284,42,90,77,12),(-128,-33,86,91,13),(-377,655,84,99,14),(-135,706,52,71,9),(-531,627,53,74,13),(-439,510,52,47,8),(-533,883,43,47,7),(-475,13,26,14,1.3)]
bridgeaxis=LineString(W[776358616][1])
carriageways=unary_union([LineString(W[road][1]) for road in (1466225963,328900405)])
def lift(x,y):
 z=max(h*max(0,1-((x-u)/w)**2-((y-v)/d)**2)**1.45 for u,v,w,d,h in mounds)
 if z>.0 and -366<x<100 and -153<y<138:
  p=Point(x,y)
  z=min(z,.53*max(0,carriageways.distance(p)-13.6)**1.115,4.6+.76*max(0,bridgeaxis.distance(p)-7.21))
  if x<-105:z=min(z,.11+.55*max(0,p.distance(Point(-142.918,24.973))-24))
 return z
def landscaping(verge,paths):
 nonforest=unary_union([zones,sitebuilt.buffer(3.3,quad_segs=3),fields.buffer(1.8),water.buffer(1.55),verge.buffer(1.1,quad_segs=3),*spare,
                       rect(-643,186,-505,302),rect(27,402,115,447),rect(-119,485,16,580),rect(-115,203,-63,231),rect(-560,-144,-423,-27)])
 allowed=campus.buffer(-1.3).difference(nonforest)
 shp.prepare(allowed)
 gridstep=8.05
 pts=np.array([(x+R(-3.3,3.3),y+R(-3.3,3.3)) for x in np.arange(-949,457,gridstep) for y in np.arange(-523,1020,gridstep)])
 mask=shp.contains_xy(allowed,pts[:,0],pts[:,1])
 for x,y in pts[mask]:
  z=lift(x,y)
  size=R(.85,1.74)
  score=(sin(x/42)+sin(y/26)+cos((x+y)/28)+cos((x-y)/19))/4
  if rand()>(.88 if z>.5 else .76+.42*score):continue
  if y>721 and -287<x<-100 and rand()<.38:continue
  kind='flower' if rand()<.035 else 'tree'
  if abs(x-110)<260 and abs(y-508)<254:size*=.89
  if z>.3:size*=1.09
  plant(x,y,z-.09,size,kind)
 # street trees intentionally set back from junctions
 for line,w in paths:
  for a in S:
   if line.length<41 or rand()<.38:continue
   kind='palm' if rand()<.46 else 'tree'
   for ln in lineparts(line.offset_curve(a*(w*.5+4.3))):
    for u in np.arange(7,ln.length-3,12):
     x,y=ln.interpolate(u).coords[0]
     if shp.contains_xy(allowed,x,y):plant(x,y,lift(x,y)-.07,R(.9,1.24),kind)
 # city edge trees
 q=campus.buffer(401).difference(unary_union([campus,verge,*[b for b in building_ids.values() if campus.distance(b)<420]]))
 shp.prepare(q)
 for i in range(4800):
  x=R(-1270,741);y=R(-755,1340)
  if shp.contains_xy(q,x,y):plant(x,y,-.18,R(.91,1.86))
def streetlamps(paths):
 b=M()
 for line,w in paths:
  if line.length<37:continue
  for ln in lineparts(line.offset_curve((w*.5+1.65)*pick(S))):
   for u in np.arange(11,ln.length,27):
    p=ln.interpolate(u);x,y=p.coords[0]
    if zones.intersects(p) or fields.intersects(p) or not CAMP.contains(p):continue
    z=lift(x,y)
    b.cyl(x,y,z+2.35,.065,4.66,'rail',7,.044)
    b.cyl(x,y,z+4.62,.21,.31,'light',8,.27)
    b.cyl(x,y,z+4.82,.32,.105,'slate',8,.24)
 b.finish('校园路灯',10)
def build():
 terrain()
 g,p=build_roads();log('道路',len(p))
 streetlamps(p)
 landscaping(g,p);log('地形与道路完成')
