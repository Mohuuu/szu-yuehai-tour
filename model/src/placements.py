from kit import *
from places import *
from loc import W,N,CAMP,SOUTH
campus=unary_union([CAMP,SOUTH]).buffer(0)
water=unary_union([Polygon(p).buffer(0) for i,(d,p) in W.items() if d.get('natural')=='water' and len(p)>2 and CAMP.contains(Point(*np.mean(p,0)))])
lake=Polygon(W[234739309][1])
lower=Polygon(W[230118762][1]).buffer(0).difference(Polygon(W[230118763][1]).buffer(0))
water=water.union(lower)
building_ids={i:Polygon(p).buffer(0) for i,(d,p) in W.items() if 'building' in d and len(p)>2 and d['building']!='no' and i not in {976048326,1081134193}}
hero_ids={230847103,230847105,230956722,230956723,230957349,1558576824,1558576825,1558576826,231664852,231692662}
sports=[Polygon(p).buffer(0) for i,(d,p) in W.items() if d.get('leisure') in ('pitch','stadium','golf_course','sports_centre') and len(p)>2 and CAMP.contains(Point(*np.mean(p,0)))]
fields=unary_union(sports).buffer(.65)
omit=[owrect(ZIWEI,0,-25,131,32),owrect(JUHAN,0,-16,70,16),owrect(HONGDOU,5,-9,75,21),owrect(GYM,0,-56,69,35),owrect(STARS,0,0,49,54),owrect(PLAZA,0,7,102,147),owrect(LIDE,1,65,59,172),Point(*TIME[:2]).buffer(33),owrect(TRACK,0,0,170,235),owrect(TECH,0,0,112,89),owrect(LAKE,6,2,52,47),owrect((-22,754,0,.011),0,4,100,102),owrect((-43,828,0,.011),0,0,123,64)]
zones=unary_union(omit).buffer(0)
campbuildings={i:g for i,g in building_ids.items() if not g.is_empty and campus.intersects(g.centroid)}
sitebuilt=unary_union(list(campbuildings.values())).buffer(0)
