from kit import *
import timing as tm
def spline(points,n=6):
 p=np.asarray([points[0]]+points+[points[-1]],float);out=[]
 for e in range(len(p)-3):
  A,B,C,H=p[e:e+4]
  for u in grid(0.,1.,n+1)[:-1]:
   out.append(tuple(.5*(2*B+(C-A)*u+(2*A-5*B+4*C-H)*u**2+(-A+3*B-3*C+H)*u**3)))
 return out+[tuple(p[-2])]
def surface(b,pts,mat,n=18,dy=0,zsign=1):
 # Variable elliptical cross section, along the bird's long axis (+X).
 rows=spline(pts,4)
 vs=[(x,dy+v*y,z+zsign*w*h) for x,z,y,h in rows for v,w in ring(n)]
 fs=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(rows)-1) for j in range(n)]
 b.raw(vs,fs,mat,True)
def swan_body(small):
 m=M()
 color='918C85' if small else '18222D'
 surface(m,[(-.598,.197,.005,.004),(-.48,.128,.138,.078),(-.32,.123,.211,.138),(-.019,.086,.231,.193),(.191,.074,.206,.185),(.29,.097,.145,.146),(.359,.134,.076,.103),(.394,.15,.003,.004)],color,22)
 shades=['8C8C87','989791','9A948B','B2ADA7','948E88'] if small else ['303A43','232E38','212633','242F37','303340','3D4145']
 for s in S:
  surface(m,[(-.5,.23,.002,.001),(-.383,.197,.058,.098),(-.19,.191,.109,.13),(.035,.163,.108,.122),(.166,.16,.057,.079),(.21,.157,.003,.012)],shades[1],16,.137*s)
  for row_,z in enumerate([.116,.177,.226,.268]):
   for j in range(7-row_//2):
    u=j/6;x=.15-.49*u-.027*row_;y=s*(.217-.031*row_**1.2+.032*sin(u*pi)-.03*(2*u-1)**2)
    dx=.112+.131*u
    dz=.05+.062*u
    if not small and j>3 and row_>0:dz+=.048*u*R(.66,1.1)
    h=z-.047*(1-u)**2
    # reflexed trailing tips of wing feathers
    surface(m,[(x-dx,h+dz,.003,.002),(x-dx*.71,h+dz*.32,.025,.025),(x-dx*.31,h,.031,.044),(x,h-.012,.034,.034),(x+.037,h-.024,.002,.001)],pick(shades),8,y)
 for j in range(5):
  y=(j-2)*.036
  surface(m,[(-.604+abs(y),.259,.001,.003),(-.48,.206,.034,.021),(-.306,.183,.022,.057)],shades[1],10,y)
 return m
def swan_neck(small,pose,seed):
 # Ribs along a deforming S; motion is carried by actual editable shape keys.
 m=M()
 t=pose*pi2+seed
 nod=sin(t*.97)*.016
 yaw=.09+.205*sin(t*.7) if not small else -.18+.3*sin(t+.28)
 tilt=(.14*sin(t)+.24 if small else .024*sin(t))
 if seed>2.5:tilt+=cl((cos(t-2.)-.23)*1.28)*.58
 L=1 if not small else .74
 col='98948C' if small else '1B2530'
 def knot(x,h,r,sway=0):
  angle=tilt*(.63+.57*(h-.13));v=h-.13
  return .264+(x-.264)*cos(angle)+v*L*sin(angle),.052*v*sin(t*.81)+sway*nod,v*L*cos(angle)+.13+nod*v-(x-.264)*sin(angle),r
 control=[knot(.191,.134,.1264),knot(.236,.217,.117),knot(.275,.285,.083),knot(.299,.394,.062),knot(.276,.574,.051,.15),knot(.248,.735,.049,.22),knot(.251,.854,.053,.30),knot(.282,.906,.062,.28),knot(.35,.92,.049,.33)]
 p=spline(control,6);m.path([q[:3] for q in p],[q[-1] for q in p],col,18)
 x,y,z=control[-1][:3]
 with m.at(x,y,z,yaw):
  m.ball(-.018,0,.006,(.105,.069,.074),'A5A097' if small else '1B2630',3)
  m.ball(.032,0,-.013,(.078,.063,.061),col,3)
  for s in S:
   m.ball(.044,s*.049,.003,(.054,.009,.019),'89857D' if small else '11141D',2)
   m.ball(.031,s*.06,.013,(.014,.009,.013),'534B3F' if small else 'A85A47',2)
   m.ball(.032,s*.066,.014,.0097,'100D0C',2)
   m.ball(.035,s*.072,.017,.0034,'light',2)
  bill= '55534E' if small else 'E33535'
  drop=.07+tilt*.057
  surface(m,[(.059,.009,.034,.017),(.081,-.002,.041,.032),(.113,-drop*.45,.033,.026),(.171,-drop*.91,.029,.019),(.183,-drop,.026,.017),(.197,-drop-.012,.004,.006)],bill,14)
  surface(m,[(.065,-.028,.033,.009),(.104,-drop*.55-.012,.038,.019),(.15,-drop-.008,.029,.012),(.19,-drop-.02,.009,.003)],'494843' if small else '9C242B',12)
  if not small:
   surface(m,[(.15,-drop*.802,.031,.023),(.169,-drop*.91,.031,.021)],'F2DDCE',18)
   for s in S:m.ball(.108,s*.027,-drop*.368,(.015,.007,.005),'861F2A',2)
 return m
def shapeanim(ob,samples,frames):
 root=ob.shape_key_add(name='初始姿态',from_mix=False)
 keys=ob.data.shape_keys
 assert len(frames)==len(samples)+1
 for i,vs in enumerate(samples,1):
  if isinstance(vs,M):vs=vs.verts
  assert len(vs)==len(ob.data.vertices)
  key=ob.shape_key_add(name='姿态 %02d'%i,from_mix=False)
  key.data.foreach_set('co',np.array(vs,dtype=np.float32).ravel())
  for j in (i-1,i,i+1):
   if j>=len(frames):continue
   key.value=float(j==i);key.keyframe_insert('value',frame=frames[j])
 linear(keys)
 return keys
def ripples(small,seed):
 m=M()
 # Nested wavelets in a V behind the bird, low reflective crests
 for k in range(2):
  for s in S:
   for j in range(3):
    a=.12+.038*j+.036*k;w=.64+.32*j;L=(.58+.4*j)*(.84 if small else 1)
    x0=.35-j*.26-k*.38;y0=.124+.054*j+.119*k
    def fn(u,v):
     x=x0-L*u**1.5
     y=y0+w*u*.8+.014*sin(5*u+seed)
     return x+(v-.5)*.022,s*(y+(v-.5)*.051),.012*sin(pi*u)**.58*sin(pi*v)**.73-.002
    m.patch(fn,28,5,'ripple',True,s>0)
 return m
def flock():
 from studio import palette
 palette['ripple']='439DA1'
 fstart,fend=tm.cuts['swans'];center=tm.ft('swans')
 for k,(x,y,s,a,seed) in enumerate([(.91,.42,1.013,-.11,.41),(-1.56,.92,.968,-.25,1.94),(-1.23,-.36,.576,.13,3.24),(-.31,-.041,.54,-.16,1.),(-1.95,-.11,.489,-.09,2.62)]):
  small=k>1
  root=empty(('小天鹅' if small else '黑天鹅')+' · %02d'%(k+1),14);root.scale=(s,s,s)
  vals=[];rots=[];bobs=[]
  for t in range(fstart-584,fend+612,12):
   q=(t-center)/24.
   vals.append((t,wh((x+q*.437,y+q*.031+.151*sin(.58*q+seed),.071),FAMILY)))
   rots.append((t,(0,0,FAMILY[3]+a+.094*cos(.58*q+seed))))
   bobs.append((t,(.01*sin(q*1.72+seed),.008*cos(q*1.72+seed),0)))
  move(root,'location',vals);move(root,'rotation_euler',rots)
  body=swan_body(small).finish('羽翼',14,parent=root);move(body,'rotation_euler',bobs)
  frames=np.linspace(fstart-42,fend+57,25)
  samples=[swan_neck(small,i/24,seed) for i,_ in enumerate(frames)]
  neck=samples[0].finish('天鹅回首',14,parent=body)
  shapeanim(neck,samples[1:],frames)
  ripple=ripples(small,seed).finish('水纹',14,parent=root)
  move(ripple,'scale',[(u,(1.,1.+.021*sin(u*.081+seed),1.+.23*sin(u*.11+seed))) for u in range(fstart-240,fend+240,8)])
FAMILY=(-537,84,0,D(42))
