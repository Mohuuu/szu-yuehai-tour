from scenecheck import *
import transit,tour,retouch,finish
def run():
 lived()
 transit.build()
 retouch.grounds()
 grove.flush()
 tour.build()
 finish.polish()
 import os
 os.makedirs('../outputs',exist_ok=True)
 scene['作者']='小红书 Lin的升级实验室'
 save('../outputs/荔园晴日_深圳大学粤海校区.blend',True)
