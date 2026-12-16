from make import *
from residence import SHOP
from wildlife import FAMILY
from timing import edits,ft,cuts,last
from studio import sunrot
# Track and dolly marks. Locations are in each featured building's local metric frame.
def curve(p,q,r,t):
 return tuple((1.-t)*u+t*w+4*t*(1-t)*(v-(u+w)*.5) for u,v,w in zip(p,q,r))
def ease(t,inertia=.17):
 return t+(t*t*(3-2*t)-t)*inertia
def build():
 scene.frame_end=last
 keylist=[];sheet={}
 def shot(code,base,locs,targs,lens,ap,sun,focus=1.,lift=5.1,heat=.0,soft=.22):
  idx=[v[0] for v in edits].index(code)
  title='%02d ｜ %s'%(idx+1,edits[idx][2])
  start,stop=cuts[code]
  eye=cam(title,base,locs[0],targs[0],lens,focus=1,ap=ap)
  data=eye.data
  data.display_size=.71
  data.show_passepartout=True;data.passepartout_alpha=1.0
  eye['地点']=title;eye['起止帧']=[start,stop]
  eye['镜头焦距']=str(lens)+' mm'
  mk=scene.timeline_markers.new(title,frame=start);mk.camera=eye
  if start==1:scene.camera=eye
  positions=[];orientations=[];foci=[];prev=None
  for f in list(range(start,stop,3))+[stop]:
   v=(f-start)/(stop-start)
   t=ease(v,soft)
   p=curve(*locs,t);q=curve(*targs,t)
   if code in ('pitch','finale'):
    # Joining these two movements on an uninterrupted C1 path avoids a false cut.
    u=(f-cuts['pitch'][0])/(last-cuts['pitch'][0])
    def flight(points):
     def interpolate(path):
      if len(path)==1:return path[0]
      return interpolate([mid(a,b,u) for a,b in zip(path,path[1:])])
     return interpolate(points)
    p=flight([(184.,-96.5,124.9),(184.13,-51.5,141.1),(192,-17,165.722),(197,49,171),(274,138,269.8),(358.,192.,332.3),(376.3,196.,352.91)])
    q=flight([(-1.56,-.13,3.57),(-3.77,-.151,3.57),(-1.71,.1,3.865),(-1.73,1.463,3.87),(-74.51,-49.,8.52),(-261.08,-148.03,19.3),(-307.42,-222.37,16.78)])
   if code=='swans':
    off=(.437*(f-ft(code))/24,.031*(f-ft(code))/24,0.)
    p=add(p,off);q=add(q,off)
   if code=='run':
    off=(0,-(f-ft(code))*2.338*1.005/18,0)
    p=add(p,off);q=add(q,off)
   if code in ('ziwei','parcel','library','arena','gate'):
    # Hand-stabilised walking height; a restrained, sub-centimetre gait.
    bob=sin((f-start)*pi2/14.7)
    p=add(p,(.011*sin(pi2*(f-start)/29.4),0,.008*bob))
   P=V(wh(p,base));Q=V(wh(q,base))
   quat=(Q-P).to_track_quat('-Z','Y')
   rot=quat.to_euler('XYZ',prev) if prev else quat.to_euler('XYZ')
   prev=rot
   positions.append((f,tuple(P)));orientations.append((f,tuple(rot)))
   fac=lerp(focus[0],focus[1],t) if isinstance(focus,tuple) else focus
   foci.append((f,(P-Q).length*fac))
  move(eye,'location',positions);move(eye,'rotation_euler',orientations)
  for f,dist in foci:
   data.dof.focus_distance=dist
   data.keyframe_insert(data_path='dof.focus_distance',frame=f)
  linear(data)
  keylist.append((start,sun,lift,(1.,.901-.144*heat,.778-.302*heat)))
  sheet[code]=eye
 # West gate, historic central axis, lake, north sports district.
 shot('opening',ORIGIN,
  [(-836,-366,411),(-759,-279,386),(-661,-183,354)],
  [(-248,375,26),(-242,392,25),(-201,414,19)],35,.023,(.27,-.88,.96),.92,5.48,.12,.28)
 shot('gate',LIDE,[(7.9,-44.5,9.34),(3.6,-38.2,5.965),(-.18,-32.35,2.42)],
  [(1.2,6.5,5.71),(.85,5.02,5.59),(0,5.5,5.85)],27,.235,(-.83,-.39,.89),.98,5.11,.10)
 shot('time',TIME,[(-48.51,-17.94,40.11),(-36.49,-27.76,36.33),(-20.68,-34.53,30.37)],
  [(-2.1,.6,1.22),(-1.7,1.81,1.72),(-2.04,3.17,2.056)],32,.122,(-.78,-.45,1.05),.951)
 shot('square',FOUNTAIN,[(17.28,-13.97,8.18),(11.45,-17.8,5.82),(4.05,-19.46,3.899)],
  [(-4.53,7.86,2.83),(-3.187,10.74,2.48),(-.464,13.63,2.716)],32,.283,(-.64,-.59,1.06),(.717,.606),soft=.139)
 shot('library',NORTH,[(-10.56,-92.516,10.3),(-2.37,-88.956,7.169),(4.59,-84.61,3.99)],
  [(-2.67,-32.64,10.63),(-.71,-32.21,10.587),(1.33,-32.,10.92)],28,.158,(.42,-.815,1.04),.942)
 shot('lake',LAKE,[(-162,-201,147),(-157,-157,126),(-148,-112,101)],
  [(13.22,14.11,1.75),(17.,5.,1.67),(19.74,-1.75,.82)],34,.037,(.12,-.797,1.15),.877)
 shot('swans',FAMILY,[(2.95,-6.087,1.869),(1.123,-6.19,1.141),(-.704,-6.62,.697)],
  [(.29,0,.465),(.15,.11,.534),(.139,.217,.543)],41,.85,(.798,-.002,.781),.99,5.07,.12,.1)
 shot('bridge',ORIGIN,[(-144,-117,69),(-111,-124,52),(-82,-134,36)],
  [(-42,-46,8.4),(-32.42,-64,8.93),(-18,-84,9.1)],35,.066,(-.7,-.43,1.06),.924)
 shot('science',TECH,[(-167,-133,118),(-134,-176,98),(-91,-212,77)],
  [(0,0,39.5),(1,0,39.51),(.3,0,39.7)],39,.036,(-.607,-.761,1.061),.979,5.15,.15)
 shot('dorm',ZIWEI,[(105.,-175,109.),(73,-172,85),(43,-155,61)],
  [(2,0,20),(.2,-.5,22.16),(-3,-5,23.21)],34,.046,(-.58,.705,.959),.982,5.35,.15)
 shot('ziwei',ZIWEI,[(1.93,-37.13,3.156),(5.12,-34.11,2.243),(8.25,-31.24,1.86)],
  [(7.91,-12.74,6.467),(8.18,-12.41,6.084),(8.45,-12.02,5.763)],28,.288,(-.56,.84,1.049),.86,5.21,.05)
 shot('parcel',SHOP,[(-7.63,-16.56,2.482),(-2.06,-14.833,2.018),(4.545,-13.28,1.819)],
  [(-1.31,-2.47,2.11),(-.21,-2.17,2.061),(1.28,-2.021,2.01)],29,.552,(.466,.823,1.048),.932,5.31,.10,.112)
 shot('stars',STARS,[(32.62,-8.23,11.59),(35.11,-4.95,9.623),(34.96,.16,7.83)],
  [(-1.47,-1.31,6.354),(-1.,-.192,6.52),(-.87,.75,6.93)],33,.196,(.838,.12,.961),.994,5.38,.15)
 shot('arena',GYM,[(6.7,-79.23,3.11),(2.12,-74.49,2.39),(-2.812,-70.517,1.873)],
  [(1.76,-43.7,7.14),(.69,-43.919,6.599),(-.71,-43.88,6.766)],27,.301,(.74,.567,.852),.982,5.39,.195)
 shot('run',TRACK,[(-28.69,-.486,1.627),(-30.183,1.383,1.249),(-31.816,3.21,.969)],
  [(-39.166,8.36,1.736),(-39.071,8.21,1.652),(-38.98,7.81,1.475)],37,.582,(.658,-.591,.79),.956,5.17,.264,.076)
 shot('pitch',TRACK,[(181.3,-96.11,126.21),(189.3,-56.8,144.23),(188.5,-14.9,164.75)],
  [(-2.27,0,4.),(-3,2.56,4.1),(-5,6,3.44)],33,.035,(.69,-.57,.63),.99,5.385,.54)
 shot('finale',TRACK,[(183.17,19.69,176.4),(260.53,104.683,254.76),(344.62,194.12,346.82)],
  [(-18.6,5.48,5.81),(-141,-72,10.87),(-303,-169,19.7)],33,.035,(.69,-.57,.63),.99,5.385,.54,.244)
 # Exposure and sun are art-directed, cut only between shots.
 sun=bpy.data.objects.get('阳光 · 南山')
 move(sun,'rotation_euler',[(t,sunrot(*angles)) for t,angles,power,color in keylist])
 move(sun.data,'energy',[(t,power) for t,angles,power,color in keylist])
 move(sun.data,'color',[(t,color) for t,angles,power,color in keylist])
 for node in (sun,sun.data):
  for cr in node.animation_data.action.fcurves:
   for k in cr.keyframe_points:k.interpolation='CONSTANT'
 scene.frame_set(1)
 log('游览路径',len(sheet),'个镜头',last,'帧')
 return sheet
