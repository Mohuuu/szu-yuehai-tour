from placements import *
from grove import addplant,plant
from furniture import *
def grounds():
 # Courtyard planting by the dorm block and southern commons
 m=M(ZIWEI)
 for x in row(3,4.5,36.3):
  planter(m,x,-15.32,.147,3.55,1.13,.42,'foam',1)
 for xx in row(6,6.45,-15.9):
  addplant(m,xx,-45.57,0,R(.967,1.24),'palm')
 for xx in [24.38,34.56,45.34]:addplant(m,xx,-28.368,0,R(.93,1.413),'tree')
 m.finish('荔苑花圃',5)
 # Additional urban infill beyond mapped neighborhood in the far west. Kept clear of roads.
 m=M()
 keepclear=unary_union([campus.buffer(20),*[v for i,v in building_ids.items() if -1850<v.centroid.x<-270 and -700<v.centroid.y<1350]])
 roads=unary_union([LineString(p) for k,(t,p) in W.items() if len(p)>1 and 'highway' in t and p[0][0]<-220])
 for x0,y0 in [(-1012,470),(-1250,660),(-1010,876),(-1270,1030),(-1232,233),(-1283,-574),(-886,-565),(-812,-811),(-544,-735)]:
  for i in range(53):
   x=x0+R(-164,164);y=y0+R(-175,175)
   p=Point(x,y)
   if p.distance(keepclear)<32 or p.distance(roads)<21:continue
   w=R(26,47);d=R(23,44);h=R(39,119)
   keepclear=keepclear.union(p.buffer(27))
   z=R(.19,.45)
   with m.at(x,y,0,z):
    m.box(0,0,h*.5,w,d,h,pick(['95ACBA','A9B6BA','7E9BAA','9CB5BF']))
    for u in row(int(h/5.6),5.46,h/2):m.box(0,0,u,w+.47,d+.36,1.64,'B7C2C2')
    for k in S:m.box((w*.5-1.64)*k,0,h/2,3.7,d+.65,h,'CBCBC1')
    m.box(0,0,h+1.04,w*.71,d*.79,2.27,'gray')
 m.finish('南山远景 · 街坊剪影',12)
