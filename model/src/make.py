from kit import *
from places import *
import siteplan,grove,urban
def runcampus():
 urban.build();siteplan.build()
def cam(name,f,p,t,lens,col=0,focus=0,ap=1):
 data=bpy.data.cameras.new(name)
 cam=put(data,name,col,(*wh(p,f),0));data.lens=lens;data.clip_start=.1;data.clip_end=8000
 cam.rotation_euler=(V(wh(t,f))-cam.location).to_track_quat('-Z','Y').to_euler()
 if focus:
  data.dof.use_dof=True;data.dof.focus_distance=focus;data.dof.aperture_fstop=ap;data.dof.aperture_blades=8
 return cam
def save(file='tests/campus.blend',compressed=False):
 bpy.context.preferences.filepaths.save_version=0
 bpy.context.view_layer.update()
 total=0
 for me in bpy.data.meshes:total+=len(me.polygons)
 log('模型概况',len(bpy.data.objects),'对象',total,'基础面')
 bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(file),compress=compressed)
 log('保存完成',file)
def testcams(ls):
 scene.frame_end=len(ls)
 for i,c in enumerate(ls):
  cam1=cam('分镜%02d'%i,*c);mk=scene.timeline_markers.new(cam1.name,frame=i+1);mk.camera=cam1
  if i==0:scene.camera=cam1
 scene.frame_set(1)
