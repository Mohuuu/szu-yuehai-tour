from kit import *
from timing import *
def tc(f):return '%02d:%02d.%03d'%((f-1)//(fps*60),((f-1)//fps)%60,((f-1)%fps)*1000//fps)
def note():
 lines=[
 '荔园晴日    |    深圳大学 · 粤海校区',
 'SUNLIT CAMPUS     /     SHENZHEN UNIVERSITY     /     YUEHAI',
 '──────────────────────────────────────────────────────────',
 '在时间轴上拖动播放头，查看游览路线。小键盘 0 切换摄影机视角。按空格可预览动画。',
 '初始为实体视图以便流畅编辑。按 F12 可查看 Cycles 光照、景深、水面和最终材质。',
 '场景采用米制。X 指向东，Y 指向北。所有建筑、文字标识、人物、树和水体均为三维模型。',
 '摄影机随时间轴标记切换。相邻的最后两段使用同一条连续升空曲线。',
 '人物的动作使用形态键，行进采用位置关键帧。树木使用几何节点实例，进入编辑模式可调整布点。',
 '画面格式为 1920 × 1080，24 fps，全长 95 秒。动画渲染时将 PNG 序列写到工程旁的 frames 目录。',
 '此工程保存的是干净的三维画面。成片的地名、片头、音乐和环境声在后期添加。',
 '',
 '游览分镜                                  帧范围       时间',
 '──────────────────────────────────────────────────────────']
 for i,(key,bars,name) in enumerate(edits):
  u,v=cuts[key]
  lines.append(('%02d   '%(i+1))+name+'  '*(15-len(name))+('%4d – %4d      '%(u,v))+tc(u))
 lines.extend(['','关于模型','基于公开校园地图、建筑影像和道路轮廓制作。荔苑一号 B 栋使用“紫薇斋”的写法。',
 '本场景是写实比例的微缩演绎。楼高、立面、道路、店铺细节及景观有简化和推测，限于外部游览。',
 '城市背景为示意。人物与日照经过分镜编排。场景不用于测绘或导航。','',
 '底图与数据   © OpenStreetMap contributors   |   ODbL 1.0',
 'https://www.openstreetmap.org/copyright',
 '校园地图   https://www.szu.edu.cn/info/1007/1221.htm',
 '校园风光   https://www.szu.edu.cn/xxgk/xyfg/yhxq.htm',
 '体育场馆   https://pes.szu.edu.cn/info/1011/1022.htm',
 '校园雕塑   https://archives.szu.edu.cn/info/1017/1146.htm',
 '驿站名称   https://baowei.szu.edu.cn/info/1003/1872.htm',
 '校内建筑资料及其他造型参考见随附的游览指南。',''])
 t=bpy.data.texts.new('请先阅读 · 游览与编辑.txt');t.write('\n'.join(lines));t.use_fake_user=True;t.current_line_index=0
 return t
def polish():
 sc=scene
 c=sc.cycles
 c.samples=48;c.use_adaptive_sampling=True;c.adaptive_threshold=.026;c.adaptive_min_samples=10
 r=sc.render
 r.use_motion_blur=True;r.motion_blur_shutter=.28
 r.image_settings.compression=26
 r.fps=fps;r.resolution_percentage=100
 sc.frame_start=1;sc.frame_end=last;sc.frame_set(1)
 sc['作品']='荔园晴日 · 深圳大学粤海校区'
 sc['场景说明']='写实比例微缩演绎。时间轴有 17 个摄影机标记。打开文本编辑器可读游览与编辑说明。'
 sc['地图数据']='© OpenStreetMap contributors, ODbL 1.0  •  https://www.openstreetmap.org/copyright'
 sc['轴向']='X 东 · Y 北 · Z 上 | 米制'
 text=note()
 bpy.context.view_layer.update()
 for ob in bpy.context.selected_objects:ob.select_set(False)
 ob=sc.camera;bpy.context.view_layer.objects.active=ob;ob.select_set(True)
 for screen in bpy.data.screens:
  for ar in screen.areas:
   for sp in ar.spaces:
    if sp.type=='VIEW_3D':
     sp.clip_start=.084;sp.clip_end=10000
     sp.shading.type='SOLID';sp.shading.color_type='MATERIAL'
     sp.shading.light='STUDIO'
     sp.shading.show_cavity=True;sp.shading.cavity_type='WORLD'
     sp.shading.curvature_ridge_factor=1.2
     sp.overlay.show_relationship_lines=False;sp.overlay.show_overlays=False
     sp.show_gizmo=False
     sp.region_3d.view_location=(-222,355,28)
     sp.region_3d.view_distance=900
     sp.region_3d.view_rotation=ob.matrix_world.to_quaternion()
     if screen.name.startswith(('Layout','Animation','布局','动画')):sp.region_3d.view_perspective='CAMERA';sp.region_3d.view_camera_zoom=11.1;sp.camera=ob
    elif sp.type=='TEXT_EDITOR':sp.text=text;sp.show_line_numbers=False;sp.font_size=15
    elif sp.type=='PROPERTIES':
     try:sp.context='RENDER'
     except:pass
 sc.sync_mode='FRAME_DROP'
 log('已设置窗口、时间轴与工程说明')
