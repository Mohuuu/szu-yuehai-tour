# 荔园晴日 · 深圳大学粤海校区

作者　小红书 Lin的升级实验室

[打开互动导览](https://liyuan-yuehai.amusingdance64.chatgpt.site/) · [紫薇斋](https://liyuan-yuehai.amusingdance64.chatgpt.site/#ziwei) · [菜鸟驿站](https://liyuan-yuehai.amusingdance64.chatgpt.site/#parcel) · [元平体育馆](https://liyuan-yuehai.amusingdance64.chatgpt.site/#arena) · [田径运动场](https://liyuan-yuehai.amusingdance64.chatgpt.site/#pitch)

95 秒走一圈荔园。用 Blender 搭建微缩校园，17 个镜头在空中和步行视角间切换。网页可点地图选景，普通话合成导览和纯音乐环境声音轨可随时切换，字幕独立开关。

![紫薇斋、菜鸟驿站、元平体育馆和田径运动场](https://liyuan-yuehai.amusingdance64.chatgpt.site/images/four-views.jpg)

## 本地看导览

从 GitHub 获取项目后，先运行 `python3 fetch_media.py` 下载图片和视频。脚本按 SHA-256 校验每个文件，重复执行会跳过已下载的文件。也可直接使用[在线导览](https://liyuan-yuehai.amusingdance64.chatgpt.site/)。

在项目根目录运行以下命令，然后访问 http://127.0.0.1:8000/ 。

```sh
python3 -m http.server 8000 --bind 127.0.0.1 --directory web
```

部署时把 web 里的内容放到静态站点根目录。保留 tour 目录的完整结构。建议将 .m3u8 映射为 application/vnd.apple.mpegurl，.m4s 映射为 video/iso.segment。播放器、二维码和媒体均在本地，播放不需要 API 密钥。

## 生成三维工程

使用 Blender 4.5 LTS 和与其内置 Python 匹配的 Python 3.11。macOS 可使用本机已安装的中文字体，其他环境需将 CAMPUS_FONT 设为含中文和拉丁字符的字体文件绝对路径。字体会影响门牌排版。

```sh
python3.11 -m pip install --target model/tools/pylib --no-deps shapely==2.0.7 mapbox-earcut==1.0.3 fonttools==4.55.8
# 如需指定字体，取消下一行的注释并改成自己的路径
# export CAMPUS_FONT=/path/to/font.otf
blender --background --factory-startup --python-exit-code 1 --python model/src/start.py
```

运行会写入或覆盖 outputs/荔园晴日_深圳大学粤海校区.blend。用空格预览，时间轴标记切换摄影机。场景采用米制，X 朝东，Y 朝北。工程包含三维动画，影片的字幕、调色、音乐和普通话在后期合成，web/tour 提供已完成的流媒体。

## 来源与许可

- 原创建模脚本和网页代码按 [GPL-3.0-only](LICENSE) 开源。版权归小红书 Lin的升级实验室所有。
- 原创视听素材及创作部分按 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 分享。请署名「小红书 Lin的升级实验室」并注明改动。第三方商标、标识及建筑设计等权利归各权利人所有。
- model/refs 的地图数据 © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright)，按 [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) 提供。网页依赖许可见 web/lib。配乐采用 [VCSL](https://versilian-studios.com/vcsl/) 的 CC0 采样，普通话由 [Kokoro](https://huggingface.co/hexgrad/Kokoro-82M-v1.1-zh) 合成。
- 造型参考[校园地图](https://www.szu.edu.cn/info/1007/1221.htm)及公开资料，具体参考见页面底部的「关于作品」。这是个人创作，建筑外观和绿化有估算，仅供游览。
