import bpy,os,sys,time,random,math,functools
from mathutils import Vector
from math import *
T=time.monotonic()
def log(*msg):print('%.1fs'%(time.monotonic()-T),*msg,flush=True)
scene=bpy.context.scene
COLS=['00 · 摄影机与日光','01 · 立德门与时光广场','02 · 天人广场与汇典楼','03 · 文山湖与水岸','04 · 科技楼与南区','05 · 荔苑一号 ｜ 紫薇斋','06 · 菜鸟驿站','07 · 星空广场与元平体育馆','08 · 田径运动场','09 · 校内建筑群','10 · 校园道路及地形','11 · 荔林与棕榈','12 · 南山天际线','13 · 校园生活与交通','14 · 飞鸟与黑天鹅']
def coll(k):
 if isinstance(k,bpy.types.Collection):return k
 if isinstance(k,int):k=COLS[k]
 c=bpy.data.collections.get(k)
 if c==None:
  c=bpy.data.collections.new(k);scene.collection.children.link(c)
  if k in COLS:c.color_tag='COLOR_0'+str([4,3,4,5,6,7,6,2,1,3,8,4,5,2,6][COLS.index(k)])
 return c
def add_parent(ob,p):
 m=ob.matrix_world.copy();ob.parent=p;ob.matrix_world=m
def linear(ob):
 if ob.animation_data and ob.animation_data.action:
  for f in ob.animation_data.action.fcurves:
   for k in f.keyframe_points:k.interpolation='LINEAR'
def move(ob,attr,tups,lin=True):
 for f,value in tups:
  setattr(ob,attr,value)
  ob.keyframe_insert(data_path=attr,frame=f)
 if lin:linear(ob)
 return ob
def srgb(x):return x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4
def color(s,fac=1):
 if type(s)!=str:return tuple(s[:3])+(1.,)
 s=s.lstrip('#');return tuple(srgb(int(s[i:i+2],16)/255)*fac for i in (0,2,4))+(1.,)
palette={
 'white':'FFFDF3','chalk':'F4EFE2','porcelain':'F4F5EF','foam':'E5E8E3','ivory':'F2E8D7','stone':'CEC7B8','sand':'D6BE98','concrete':'B3B8B5','trim':'DEE1D9','gray':'939D9F','slate':'58666D','dark':'33444A','ink':'202C36','asphalt':'81888B','lane':'FDF5D6','yellow':'FFBB36','mint':'69C7B1','jade':'139E81','lake':'218B86','pond':'58A6A2','pool':'28C0D9','river':'599FAC','aqua':'6DC5D4','marquee':'FFE293','terra':'DE825B','szu':'A02251','crimson':'BC2945','orange':'F68736','gold':'D3A054','bronze':'AE754C','wood':'B17545','cedar':'935C39','brick':'B16850','gravel':'DEDDCE','paver':'D6CCB7','cream':'F6E9CE','palm':'629D4E','bark':'775947','leaf':'64A34F','moss':'7AB065','bush':'40844C','grass':'87BF55','grass2':'9ACF58','grass3':'81B667','meadow':'7FBA64','forest':'557D54','hill':'769C75','stripe1':'63AC43','stripe2':'79BE4E','track':'CB4F40','rust':'AC5544','clay':'DF7757','rose':'ED688F','petal':'FFB5B5','lavender':'CE97DC','window':'477580','glass':'4C8797','glass2':'7AA8B0','glass3':'365767','glass4':'9BC5C4','steel':'B8C3C8','silver':'CFD6D4','rail':'73878C','roof':'B2BDBC','roof2':'889C9E','spruce':'254F44','charcoal':'303638','bike':'F6B521','tire':'293438','blue':'2677D5','cainiao':'0675DB','paper':'FFFAEF','light':'FFF3CE','navy':'21476E','teal':'277885','red':'EC4A44','azure':'4696E1','pink':'EB5790','ball':'FFCF4A','pure':'FFFFFF','black':'17242B','line':'FCFCF5','seatblue':'318AD2','seatred':'E34537','skyglass':'8AB5C7','skyrock':'B4BEBE'}
class Graph:
 def __init__(self,tree,reset=True):
  self.t=tree
  if reset:self.t.nodes.clear()
 def node(self,kind,x,y,**attrs):
  n=self.t.nodes.new('ShaderNode'+kind)
  n.location=(x,y)
  for k,v in attrs.items():setattr(n,k,v)
  return n
 def link(self,a,i,b,j):self.t.links.new(a.outputs[i],b.inputs[j])
 def math(self,op,x,y,a,i=0,b=None):
  n=self.node('Math',x,y,operation=op);self.link(a,i,n,0)
  if type(b) in (float,int):n.inputs[1].default_value=b
  elif type(b)==tuple:self.link(b[0],b[1],n,1)
  return n
 def ramp(self,x,y,a,ix,pairs,interp='LINEAR'):
  n=self.node('ValToRGB',x,y);r=n.color_ramp;r.interpolation=interp
  r.elements.remove(r.elements[1])
  for i,(p,v) in enumerate(pairs):
   el=r.elements[0] if i==0 else r.elements.new(p)
   el.position=p;el.color=color(v)
  self.link(a,ix,n,0)
  return n
def haze_group():
 group=bpy.data.node_groups.new('南山薄雾 · 远景衰减','ShaderNodeTree')
 group.interface.new_socket(name='Surface',in_out='INPUT',socket_type='NodeSocketShader')
 group.interface.new_socket(name='Surface',in_out='OUTPUT',socket_type='NodeSocketShader')
 g=Graph(group);inp=group.nodes.new('NodeGroupInput');out=group.nodes.new('NodeGroupOutput');inp.location=(-80,300);out.location=(640,0)
 cam=g.node('CameraData',-760,-140);height=g.node('VectorTransform',-1370,-330,vector_type='POINT',convert_from='CAMERA',convert_to='WORLD')
 sep=g.node('SeparateXYZ',-1140,-330);g.link(height,0,sep,0)
 att=g.math('MULTIPLY',-954,-330,sep,'Z',.91)
 delta=g.math('SUBTRACT',-759,-345,cam,'View Distance',(att,0))
 scale=g.math('DIVIDE',-570,-90,delta,0,2150)
 haze=g.ramp(-385,-90,scale,0,[(0,(0,0,0)),(.09,(.002,)*3),(.18,(.01,)*3),(.28,(.027,)*3),(.45,(.076,)*3),(.65,(.235,)*3),(.84,(.592,)*3),(1,(.94,)*3)],'CARDINAL')
 lp=g.node('LightPath',-330,-430);fac=g.math('MULTIPLY',-53,-150,haze,0,(lp,'Is Camera Ray'))
 cloud=g.node('Emission',-75,135);cloud.inputs[0].default_value=(.61,.866,1.10,1);cloud.inputs[1].default_value=1.28
 mix=g.node('MixShader',325,110)
 g.link(fac,0,mix,0);g.link(inp,0,mix,1);g.link(cloud,0,mix,2);g.link(mix,0,out,0)
 return group
@functools.lru_cache(None)
def material(m):
 rgb=palette.get(m,m)
 if len(rgb)!=6:raise ValueError('Missing colour '+m)
 ma=bpy.data.materials.new(m);ma.use_nodes=True
 c=color(rgb);ma.diffuse_color=c
 g=Graph(ma.node_tree);output=g.node('OutputMaterial',780,160)
 glass=m.startswith('glass') or m in ('window','skyglass')
 water=m in ('lake','pool','pond','river','ripple')
 metal=m in ('steel','rail','bronze','gold','silver')
 rough=.22 if glass or water else .33 if metal else .71
 ma.roughness=rough
 silky=m in ('gold','bronze','silver','steel','rail')
 bs=g.node('BsdfPrincipled',135,170)
 bs.inputs['Base Color'].default_value=c;bs.inputs['Roughness'].default_value=rough
 bs.inputs['Specular IOR Level'].default_value=.29
 if glass:
  bs.inputs['Metallic'].default_value=.32
  bs.inputs['Specular IOR Level'].default_value=.6
  bs.inputs['Coat Weight'].default_value=.23
 if metal:bs.inputs['Metallic'].default_value=.65
 if m=='light':
  bs.inputs['Emission Color'].default_value=c;bs.inputs['Emission Strength'].default_value=3.
 if m in ('paper','lane','line','pure','szu','cainiao','yellow','ivory','white','marquee'):
  bs.inputs['Emission Color'].default_value=c;bs.inputs['Emission Strength'].default_value=.033
 natural=m in ('grass','grass2','grass3','meadow','forest','paver','asphalt','track','stripe1','stripe2','concrete','sand','stone','bark','cedar','wood')
 if natural or water:
  tex=g.node('TexCoord',-960,40)
  ns=g.node('TexNoise',-590,110)
  ns.inputs['Detail'].default_value=2.5;ns.inputs['Roughness'].default_value=.63
  if water:
   mp=g.node('VectorMath',-927,220,operation='MULTIPLY');mp.inputs[1].default_value=(1.7,5.2,1);g.link(tex,'Object',mp,0)
   translate=g.node('VectorMath',-731,187,operation='ADD');g.link(mp,0,translate,0);g.link(translate,0,ns,0)
   move(translate.inputs[1],'default_value',[(1,(0,0,0)),(2801,(-8.7,-21,0))],False);linear(ma.node_tree)
   ns.inputs['Scale'].default_value=1.1
   bump=g.node('Bump',-125,-135);bump.inputs['Strength'].default_value=.29;bump.inputs['Distance'].default_value=.06
   g.link(ns,0,bump,'Height');g.link(bump,0,bs,'Normal')
   bs.inputs['Roughness'].default_value=.155;bs.inputs['Metallic'].default_value=.27
   bs.inputs['Specular IOR Level'].default_value=.49;bs.inputs['IOR'].default_value=1.38
   bs.inputs['Coat Weight'].default_value=.33
   bs.inputs['Coat Roughness'].default_value=.085
   g.link(bump,0,bs,'Coat Normal')
  else:
   g.link(tex,'Object',ns,'Vector')
   vegetation=m in ('grass','grass2','grass3','meadow','forest','stripe1','stripe2')
   ns.inputs['Scale'].default_value=.12 if vegetation else .8 if m in ('asphalt','track') else 1.35
   amp=.235 if vegetation else .10
   ramp=g.ramp(-325,100,ns,0,[(.23,color(rgb,1-amp)),(.78,color(rgb,1+amp*.6))])
   g.link(ramp,0,bs,'Base Color')
 haz=g.node('Group',535,170,node_tree=bpy.data.node_groups['南山薄雾 · 远景衰减'])
 g.link(bs,0,haz,0);g.link(haz,0,output,0)
 return ma
def world():
 w=bpy.data.worlds.new('晴空 · 南风');w.use_nodes=True;scene.world=w;w.color=(.55,.76,1)
 g=Graph(w.node_tree);out=g.node('OutputWorld',930,270)
 tc=g.node('TexCoord',-1290,80);split=g.node('SeparateXYZ',-1075,370);g.link(tc,'Normal',split,0)
 front=g.math('MULTIPLY',-967,613,split,'Z',-1);sky=g.ramp(-794,440,front,0,[(0,(.74,1.09,1.50)),(.13,(.25,.74,1.44)),(.38,(.079,.48,1.17)),(.74,(.093,.392,.865)),(1,(.078,.332,.735))])
 # horizon wisps in a 3D sky function
 mapping=g.node('VectorMath',-1090,5,operation='MULTIPLY');mapping.inputs[1].default_value=(1.,1.,3.7)
 g.link(tc,'Normal',mapping,0);ns=g.node('TexNoise',-836,-46);ns.inputs['Scale'].default_value=3.6;ns.inputs['Detail'].default_value=5.3;ns.inputs['Roughness'].default_value=.57;g.link(mapping,0,ns,'Vector')
 clouds=g.ramp(-610,-60,ns,0,[(.52,(0,0,0)),(.602,(.07,)*3),(.686,(.92,)*3),(.764,(1,1,1))],'EASE')
 mix=g.node('MixRGB',-270,185);g.link(clouds,0,mix,0);g.link(sky,0,mix,1);mix.inputs[2].default_value=(1.65,1.65,1.585,1)
 bg=g.node('Background',65,210);g.link(mix,0,bg,0);bg.inputs[1].default_value=1.0
 illum=g.node('Background',40,-15);illum.inputs[0].default_value=(.70,.85,1.105,1);illum.inputs[1].default_value=.60
 ray=g.node('LightPath',-180,-240)
 sw=g.node('MixShader',520,175);g.link(ray,'Is Diffuse Ray',sw,0);g.link(bg,0,sw,1);g.link(illum,0,sw,2);g.link(sw,0,out,'Surface')
 w.cycles.sampling_method='MANUAL';w.cycles.sample_map_resolution=256
def sunrot(x,y,z):return tuple((-Vector((x,y,z))).to_track_quat('-Z','Y').to_euler())
def setup():
 scene.name='荔园晴日 · 深圳大学粤海校区'
 scene.render.engine='CYCLES';sc=scene
 c=sc.cycles;c.device='GPU';c.samples=32;c.preview_samples=8;c.use_denoising=True;c.use_adaptive_sampling=True;c.adaptive_threshold=.036;c.adaptive_min_samples=5
 c.max_bounces=3;c.diffuse_bounces=2;c.glossy_bounces=2;c.transmission_bounces=1;c.transparent_max_bounces=4
 c.use_light_tree=False;c.sample_clamp_indirect=3.5;c.blur_glossy=1.;c.caustics_reflective=False;c.caustics_refractive=False
 c.denoiser='OPENIMAGEDENOISE';c.denoising_use_gpu=True;c.denoising_prefilter='FAST';c.use_animated_seed=False
 c.pixel_filter_type='BLACKMAN_HARRIS';c.filter_width=1.45
 sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=.05
 r=sc.render;r.fps=24;r.resolution_x=1920;r.resolution_y=1080;r.resolution_percentage=100;r.use_persistent_data=True;r.use_motion_blur=False
 r.image_settings.file_format='PNG';r.image_settings.color_mode='RGB';r.image_settings.compression=15;r.filepath='//frames/LY_'
 sc.unit_settings.system='METRIC';sc.unit_settings.scale_length=1
 sc.frame_start=1;sc.frame_end=2304
 for i in range(len(COLS)):coll(i)
 haze_group();world()
 su=bpy.data.lights.new('午后阳光','SUN');su.energy=5.1;su.angle=D(4.6);su.color=(1.,.895,.742)
 sun=bpy.data.objects.new('阳光 · 南山',su);coll(0).objects.link(sun);sun.location=(-120,250,320)
 sun.rotation_euler=sunrot(.69,-.55,.96)
 log('灯光就绪')
D=radians
