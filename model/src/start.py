import sys,os
from pathlib import Path
ROOT=Path(__file__).absolute().parent.parent
os.chdir(ROOT)
sys.path.insert(0,str(ROOT/'src'))
sys.path.append(str(ROOT/'tools/pylib'))
import bpy
bpy.ops.wm.read_factory_settings(use_empty=True)
import studio
studio.setup()
import story
story.run()
