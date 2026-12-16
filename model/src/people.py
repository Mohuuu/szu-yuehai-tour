"""Small cast in metre scale, with independent cycles baked to ordinary Blender shape keys."""
from kit import *
import timing as tm
from wildlife import shapeanim
swatches=[
 ('F9EED8','29394C','AA5738','E87749'),
 ('EFA64A','517B92','125A6F','F3EEDA'),
 ('127FAE','23344A','CAD0B8','E86253'),
 ('D9655D','283E4D','E7A347','FAF8E7'),
 ('90D7C7','31566C','3F6971','FBFCF3'),
 ('FCF9EB','B4A182','A73359','EADCCA'),
 ('B9D9F1','2D4358','59666B','F4F3E3'),
 ('336C72','E0CCAD','B97847','EFE8D7'),
 ('F09C8C','465969','913D43','E4ECED'),
 ('A24052','23313F','B9C9BF','F3C751'),
 ('F5F4ED','497798','2D5362','C94743'),
 ('BEC486','585E54','D8AE7E','27293D'),
 ('1A3F69','515165','433042','F8EFE8'),
 ('F7D9AE','825C4D','226585','F4EFE3'),
 ('CCA9E8','343143','F9EFBF','F7F9DF'),
 ('4789D2','3D5171','37505B','FCE297')]
def surf(m,rows,mat,n=12):
 # closed rings ordered bottom upwards, (x,y,z,rx,ry)
 vs=[(x+c*rx,y+s*ry,z) for x,y,z,rx,ry in rows for c,s in ring(n)]
 T=len(rows)-1
 fs=[(j*n+k,j*n+(k+1)%n,(j+1)*n+(k+1)%n,(j+1)*n+k) for j in range(T) for k in range(n)]
 fs+= [tuple(reversed(range(n))),tuple(range(n*T,n*T+n))]
 m.raw(vs,fs,mat,True)
def limb(m,P,Q,rads,mat,n=9):
 axis=(V(Q)-V(P)).normalized()
 v=axis.cross(V((1,0,0))).normalized();u=v.cross(axis)
 vs=[tuple(V(mid(P,Q,t))+u*(r*c)+v*(r*s)) for t,r in rads for c,s in ring(n)]
 T=len(rads)-1
 fs=[(j*n+k,j*n+(k+1)%n,(j+1)*n+(k+1)%n,(j+1)*n+k) for j in range(T) for k in range(n)]
 fs+= [tuple(reversed(range(n))),tuple(range(n*T,n*T+n))]
 m.raw(vs,fs,mat,True)
def ik(a,b,u,v,preferred):
 a,b,h=V(a),V(b),V(preferred)
 d=b-a;n=max(1.e-4,d.length);d.normalize()
 side=(h-h.dot(d)*d).normalized()
 offset=cl((n*n+u*u-v*v)/(2*n),.15,n*.82)
 return tuple(a+d*offset+side*sqrt(max(0,u*u-offset*offset)))
def keycurve(val,keys):
 # Hermite spline for heel and toe arcs with explicit endpoint speeds per gait cycle
 for j in range(len(keys)-1):
  a,u,du=keys[j];b,w,dw=keys[j+1]
  if val<=b:
   t=cl((val-a)/(b-a))
   return lerp(u,w,t*t*(3-2*t))+((1-t)*du-t*dw)*t*(1-t)*(b-a)
 return keys[-1][1]
def shoe(m,x,y,z,tilt,s,tint):
 with m.at(x,y,z,.052*s):
  start=len(m.verts)
  # athletic shoes: tread + sole + heel cup + two laces
  surf(m,[(0,-.056,-.089,.054,.128),(0,-.056,-.081,.061,.134),(0,-.056,-.059,.061,.134)],'F0EEE2',10)
  surf(m,[(0,-.056,-.059,.061,.134),(0,-.06,-.042,.061,.133),(0,-.035,-.016,.054,.111),(0,-.015,.018,.055,.075),(0,-.006,.026,.052,.064)],tint,10)
  m.box(0,.052,-.003,.041,.018,.046,'chalk')
  for q in (-.10,-.075):m.box(0,q,.002+(q+.1)*.45,.067,.011,.008,'white')
  for k in range(start,len(m.verts)):
   X,Y,Z=m.verts[k]
   m.verts[k]=(X,y+(Y-y)*cos(tilt)-(Z-z)*sin(tilt),z+(Y-y)*sin(tilt)+(Z-z)*cos(tilt))
def foot(phase,x,step,mode,id0,s):
 t=phase%1.
 if mode in ('wait','phone','talk','browse'):
  return x*1.2,.038*s, .09,0
 if mode=='sit':return x*1.16,-.488-.054*s,.091,0
 if mode=='ride':
  return .162*s,-.16+.176*sin(pi2*t),.42+.176*cos(pi2*t),.11
 if mode=='run':
  ds=step*.5
  # contact centered on mid-stance, with elastic recovery
  y=keycurve(t,[(0,-.32,step),(.306,.306*step-.32,step),(.461,.649,0),(.665,.279,-3.15),(.838,-.324,-2.07),(.93,-.405,.01),(1,-.32,step)])
  lift=keycurve(t,[(0,0,0),(.245,0,0),(.38,.128,2.36),(.514,.317,0),(.714,.154,-.946),(.882,.028,-.335),(1,0,0)])
  a=keycurve(t,[(0,-.083,.87),(.099,0,0),(.191,0,0),(.345,.672,6),(.489,1.35,0),(.779,.035,-3.72),(.94,-.142,0),(1,-.083,.87)])
 elif mode in ('upstairs','downstairs'):
  # 2 treads per step. Front leg rises before the foot passes the support leg.
  rise=.3126;sgn=1 if mode=='upstairs' else -1
  y=keycurve(t,[(0,-step*.26,step),(.568,.308*step,step),(.65,.37*step,0),(.923,-step*.294,0),(1,-step*.26,step)])
  lift=rise*sgn*(.5-2*t)+keycurve(t,[(0,0,0),(.536,0,0),(.725,rise*(.72 if sgn==1 else -.28)+.079,sgn*1.76),(.925,rise*sgn+.026,-.62),(1,rise*sgn,0)])
  a=keycurve(t,[(0,0,0),(.44,0,0),(.62,.49,0),(.85,.033,-1.09),(1,0,0)])
 else:
  y=keycurve(t,[(0,-step*.27,step),(.568,.298*step,step),(.605,.32*step,0),(.923,-step*.302,0),(1,-step*.27,step)])
  lift=keycurve(t,[(0,0,0),(.563,0,0),(.684,.064,0),(.85,.047,-.173),(1,0,0)])
  a=keycurve(t,[(0,-.18,1.46),(.101,0,0),(.443,0,0),(.654,.632,0),(.83,-.019,-2.96),(.953,-.215,0),(1,-.18,1.46)])
 # roll between heel and the ball of each planted foot
 z=.089*cos(a)+(.185 if a>0 else -.067)*sin(a)+lift
 if 0<a<.8:y-=.176*(1-cos(a))+.086*sin(a)
 return x,y,z,a
def legs(m,q,id0,mode,step,pelvis,swivel,pants,skin,shoes,shorts):
 run=mode=='run'
 for s in S:
  ph=q+(.5 if s<0 else 0)
  x=.092*s
  hip=add(pelvis,(x,x*sin(swivel),0))
  x1,y1,z1,a=foot(ph,x*.931,step,mode,id0,s)
  if mode=='sit':x1*=1.2
  footpt=(x1,y1,z1)
  knee=ik(hip,footpt,.443,.439,(s*.066,-1,0))
  if mode=='sit':knee=(x*1.11,-.421,.532)
  if shorts:
   limb(m,hip,knee,[(.0,.086),(.31,.084),(.7,.067),(.95,.054),(1.06,.05)],skin)
   limb(m,hip,knee,[(-.133,.089),(0,.101),(.185,.104),(.51 if run else .69,.089),(.544 if run else .72,.093)],pants)
   m.ball(*knee,.054,skin,2)
   limb(m,knee,footpt,[(-.06,.046),(.10,.054),(.32,.058),(.47,.053),(.73,.037),(.98,.036)],skin)
   limb(m,knee,footpt,[(.686,.038),(.72,.042),(.961,.038),(1.06,.042)],'white')
   limb(m,knee,footpt,[(.735,.043),(.77,.043)],pants)
  else:
   limb(m,hip,knee,[(-.126,.088),(.092,.104),(.395,.093),(.764,.077),(.976,.072),(1.07,.067)],pants)
   m.ball(*knee,.076,pants,2)
   limb(m,knee,footpt,[(-.056,.069),(.17,.075),(.33,.078),(.935,.064),(.962,.062)],pants)
   limb(m,knee,footpt,[(.905,.043),(1.04,.039)],'white')
  shoe(m,x1,y1,z1,a,s,shoes)
def head(m,gender,skin,hair,sty,hat,mode,q,turn,sgn):
 # hair cap cut around forehead, nape and ears
 def part(u,v):
  a=pi2*u;angle=v*(1.51+.58*sin(a)+.118*sin(a*3+sty*2.4)+.074*sin(a*5))
  return (.126*cos(a)*sin(angle),.005+.123*sin(a)*sin(angle),.759+.145*cos(angle))
 m.ball(0,-.005,.741,(.112,.113,.143),skin,3)
 m.ball(0,.033,.765,(.119,.109,.134),hair,2)
 m.patch(part,23,8,hair,True,True)
 for s in S:
  m.ball(.108*s,-.017,.732,(.019,.019,.031),skin,2)
  m.ball(.044*s,-.109,.736,(.008,.005,.010),'26252B',2)
  m.ball(.046*s,-.108,.76,(.016,.004,.004),hair,1)
 m.ball(0,-.113,.711,(.012,.012,.014),skin,2)
 m.path([(-.019,-.105,.689),(0,-.106,.685),(.019,-.105,.689)],.0038,'A95E4D',5)
 if gender and sty%3==1:
  # bob cut
  for s in S:m.ball(.10*s,.01,.686,(.039,.082,.13),hair,2)
  m.ball(0,.084,.698,(.128,.064,.152),hair,2)
 elif gender and sty%3==2:
  m.ball(0,.09,.828,(.079,.094,.085),hair,2)
  m.ball(.012,.118,.883,(.065,.068,.074),hair,2)
 elif gender:
  m.ball(0,.108,.801,(.074,.08,.08),hair,2)
  m.ball(0,.168,.768,(.049,.043,.051),'B23C42',2)
  wave=sin(pi2*q);lift=.08*cos(pi2*q*2) if mode=='run' else .017*cos(pi2*q*2)
  m.path([(0,.171,.788),(.02*wave,.208,.776),(.038*wave,.251,.699),(.059*wave,.308,.573+lift),(.065*wave,.339,.539+lift)],[.043,.059,.059,.044,.006],hair,9)
 if not gender and not hat:
  for i in range(4):
   m.ball(.034*(i-1.5),-.063,.824+sin(i*2)*.009,(.062,.058,.063),hair,2)
 if hat:
  surf(m,[(0,0,.793,.134,.135),(0,0,.83,.135,.135),(0,0,.881,.111,.121),(0,0,.913,.068,.071),(.0,0,.921,.018,.018)],hat,16)
  m.ball(0,-.118,.797,(.114,.11,.014),hat,2)
  m.box(0,-.133,.844,.038,.008,.018,'chalk')
def buildperson(q,id0,mode='walk',step=1.31,turn=0,gear=None):
 run=mode=='run'
 gender=(id0%3!=0) if not run else (id0%2==0)
 f0=1. if not gender else .923
 skin=['D18B61','EDA67B','E9A471','DC9062','F7BB89','E0A274','C0845E'][id0%7]
 hair=['322622','211F27','311F22','3A2721','312629','1F1C1E','51352A'][id0%7]
 shirt,pants,bag,shoes=swatches[id0%len(swatches)]
 shorts=run or (id0%5==3 and not gender) or mode=='ride' and id0%2==0
 gear=gear if gear else ('backpack' if id0%4!=1 and mode not in ('run','sit','browse') else 'none')
 hat=('F7EAD5' if id0%4 else shirt) if id0%5==2 or run and id0%3==0 else None
 bob=cos(pi2*(2*q-.041));sway=sin(pi2*q)
 static=mode in ('wait','phone','talk','browse')
 ht=.909-.027*bob
 if mode in ('upstairs','downstairs'):ht=.838-.014*bob
 if run:ht=.941-.059*cos(pi2*(2*q-.314))
 if mode=='ride':ht=.975
 if static:ht=.936+.002*bob
 if mode=='sit':ht=.593
 drift=.022*sway if not static else .002*sway
 swing=cos(pi2*q-.184) if not static else .08*sway
 twist=-.151*swing
 pelvis=(drift,0,ht)
 m=M()
 # pelvis and legs assembled in unscaled local coordinates
 m.ball(drift,0,ht+.026,(.185*f0,.136,.13),pants,2)
 legs(m,q,id0,mode,step,pelvis,twist,pants,skin,shoes,shorts)
 lean=.10 if run else .175 if mode=='ride' else .042 if mode=='upstairs' else .045 if mode in ('sit','phone') else .018
 upper=.093*swing*(.35 if mode in ('parcel','ride') else 1.)
 with m.at(*pelvis,upper):
  def P(x,y,z):return (x,y-z*lean,z)
  # shirt, sleeves, collar, athletic stripe
  surf(m,[(*P(0,0,h),rx*f0,ry) for h,rx,ry in [(-.012,.194,.139),(.007,.203,.145),(.133,.187,.133),(.225,.171,.118),(.402,.213,.137),(.486,.218,.119),(.529,.19,.104),(.559,.108,.083),(.563,.068,.074)]],shirt)
  m.cyl(*P(0,0,.587),.066,.123,skin,10,.057)
  m.cyl(*P(0,0,.548),.086,.041,'chalk' if id0%3==1 else shirt,12)
  if run:
   for x in S:
    m.box(*P(x*.15,-.078,.437),.032,.036,.107,pants)
   m.box(*P(.071,-.133,.41),.066,.018,.032,'white')
  if gear=='backpack':
   for s in S:m.path([P(s*.119,.12,.225),P(s*.143,.08,.48),P(s*.149,-.029,.542),P(s*.132,-.104,.462),P(s*.142,-.088,.374),P(s*.174,-.048,.245),P(s*.165,.085,.174)],.021,bag,6)
   surf(m,[(*P(0,.181,h),rx,ry) for h,rx,ry in [(.049,.112,.057),(.087,.169,.102),(.379,.153,.099),(.444,.121,.077),(.469,.072,.042)]],bag)
   m.ball(*P(0,.259,.175),(.138,.059,.093),bag,2)
   m.box(*P(0,.287,.235),.186,.025,.016,'ink')
   m.box(*P(0,.284,.331),.071,.012,.042,'cream')
  if mode=='parcel':
   # kraft cardboard parcel held between both hands
   m.box(*P(0,-.303,.208),.418,.284,.241,'C58C50')
   m.box(*P(0,-.299,.333),.052,.29,.015,'EEBA6C')
   m.box(*P(0,-.447,.296),.05,.008,.077,'E6A550')
   m.box(*P(-.094,-.452,.183),.144,.007,.092,'chalk')
   for x in row(6,.012,-.108):m.box(*P(x,-.458,.179),.006,.006,.037,'dark')
  if mode=='phone':
   m.box(*P(.092,-.296,.433),.086,.022,.163,'ink')
   m.box(*P(.092,-.283,.441),.073,.017,.128,'glass')
  for s in S:
   shoulder=P(.187*s*f0,0,.475)
   if mode in ('parcel','ride','sit','phone','browse','talk'):
    if mode=='parcel':wrist=P(s*.215,-.312,.124)
    if mode=='phone':wrist=P(.092+.048*s,-.276,.38) if s>0 else P(-.085,-.183,.156)
    if mode=='ride':wrist=(.253*s,-.597,.182)
    if mode=='sit':wrist=P(.117*s,-.322,.07)
    if mode=='browse':wrist=P(.147*s,-.465,.476+.073*sway) if s<0 else P(.221,-.108,-.094)
    if mode=='talk':wrist=P(.231*s,-.32,.28+.097*sway) if s>0 else P(-.21,-.17,-.065)
    elbow=ik(shoulder,wrist,.292,.265,(s*.46,.83,-.75))
   else:
    phi=(.929 if run else .445)*s*swing+.128
    elbow=add(shoulder,(.048*s,.296*sin(phi),-.296*cos(phi)))
    phi-=(1.612 if run else .414)
    wrist=add(elbow,(-.095*s if run else 0,.261*sin(phi),-.261*cos(phi)))
   hand=add(wrist,scalept((V(wrist)-V(elbow)).normalized(),.045))
   limb(m,shoulder,elbow,[(0,.066),(.56,.059),(.86,.045),(1.045,.04)],skin)
   m.ball(*elbow,.045,skin,2)
   limb(m,elbow,wrist,[(-.035,.042),(.19,.048),(.45,.044),(.91,.031),(1.04,.029)],skin)
   m.ball(*hand,(.042,.044,.056),skin,2)
   m.ball(*wrist,.031,skin,2)
   if s==1 and id0%2:limb(m,elbow,wrist,[(.865,.036),(.938,.035)],'slate',8)
   m.ball(*shoulder,.079,shirt,2)
   limb(m,shoulder,elbow,[(-.089,.066),(.137,.084),(.544,.073),(.591,.076)],shirt)
   if id0%3==1:limb(m,shoulder,elbow,[(.491,.076),(.535,.077)],'chalk')
  start=len(m.verts)
  with m.at(0,-lean*.635,0,turn+.05*sway-upper*.5):
   head(m,gender,skin,hair,id0//2,hat,mode,q,turn,1)
  # look down at phone and towards stairs
  if mode in ('phone','downstairs','ride'):
   a=.32 if mode=='phone' else .098 if mode=='downstairs' else -.078
   for i in range(start,len(m.verts)):
    x,y,z=m.verts[i];h=z-ht-.59
    m.verts[i]=(x,y*cos(a)-h*sin(a),ht+.59+h*cos(a)+y*sin(a))
 return m
def townik():
 return None
@cache(None)
def geometry(id0,mode,step,turn,gear,period,begin,end,phase,quality):
 # One editable linear absolute-key animation per cast member. Local poses
 # repeat only while that person is moving in the directed portion of the tour.
 n=quality
 qs=[i/max(1,n)+phase for i in range(max(1,n))]
 frames=[buildperson(q,id0,mode,step,turn,gear) for q in qs]
 name=labels[mode]+' · %02d'%id0
 ob=frames[0].finish(name,13)
 me=ob.data
 if n:
  base=ob.shape_key_add(name='起势',from_mix=False)
  keys=me.shape_keys;keys.use_relative=False;base.interpolation='KEY_LINEAR'
  for i,m in enumerate(frames[1:]+frames[:1],1):
   key=ob.shape_key_add(name='姿态 %02d'%i,from_mix=False);key.interpolation='KEY_LINEAR'
   assert len(m.verts)==len(ob.data.vertices)
   key.data.foreach_set('co',np.array(m.verts,dtype=np.float32).ravel())
  assert key.frame>0,(key.frame,n)
  move(keys,'eval_time',[(begin,0),(begin+period,key.frame)])
  fc=keys.animation_data.action.fcurves[0]
  mod=fc.modifiers.new('CYCLES')
  mod.use_restricted_range=True;mod.frame_start=begin;mod.frame_end=end
  mod.mode_before='NONE';mod.mode_after='REPEAT'
 bpy.data.objects.remove(ob,do_unlink=True)
 return me
labels={'walk':'穿行','wait':'等候','parcel':'取件','phone':'查看手机','browse':'找快递','talk':'交谈','ride':'骑行','sit':'小憩','run':'慢跑','upstairs':'上楼','downstairs':'下楼'}
cast=[]
def student(f,p,a=0,id0=0,mode='walk',scene_id=None,period=25,s=1,turn=0,phase=0.,gear=None,step=None,quality=None,first=-.16,final=1.16,ref=.5,offset=0):
 if scene_id:
  begin,end=tm.ft(scene_id,first),tm.ft(scene_id,final)
  ref=tm.ft(scene_id,ref)+offset
 else:begin,end,ref=0,0,0
 if step is None:step=2.21 if mode=='run' else 1.652 if 'stairs' in mode else 1.31
 if quality is None:quality=(12 if mode=='run' or 'stairs' in mode else 10 if mode in ('walk','parcel','ride') else 5) if scene_id else 0
 if mode in ['talk','phone','wait','sit','browse']:period=68+id0%9;speed=0
 else:speed=(step*s if mode!='ride' else step)/period
 if scene_id:phase=(phase+(begin-ref)/period)%1
 me=geometry(id0,mode,step,turn,gear,period,begin,end,phase,quality)
 name=labels[mode]+' · %02d'%id0
 local=frame(f,p,a)
 ob=put(me,name,13,local,s)
 if scene_id and speed:
  def pos(u):
   d=(u-ref)*speed
   return wh((0,-d,d*.3126*2/(step*s) * (1 if mode=='upstairs' else -1 if mode=='downstairs' else 0)),local)
  move(ob,'location',[(u,pos(u)) for u in (begin,end)])
  ob['周期帧']=period
  ob['步程米']=speed*period
 if scene_id:ob['镜头']=scene_id
 cast.append(ob)
 return ob
