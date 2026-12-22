<div align="center">

# 霜绘 · Shuanghui

银发紫眸的小白龙。构思时轻点画笔，完稿后笑着竖起拇指。

<img src="previews/idle.gif" width="150" alt="待机"><img src="previews/running.gif" width="150" alt="构思"><img src="previews/review.gif" width="150" alt="完稿"><img src="previews/look.gif" width="150" alt="注视">

**[下载完整项目](https://github.com/Zhenstudio/shuanghui-pet/archive/refs/heads/main.zip) · [下载宠物包](https://github.com/Zhenstudio/shuanghui-pet/releases/latest/download/shuanghui-pet.zip) · [动作视频](previews/all-states.mp4) · [角色立绘](character.png)**

</div>

## 快速预览

下载完整项目并解压，双击 `index.html` 即可离线预览。点击「注视」后，在角色周围移动鼠标或轻触屏幕。点击其他动作可回到循环播放。

如只需透明精灵图，可直接下载 [spritesheet.png](https://raw.githubusercontent.com/Zhenstudio/shuanghui-pet/main/spritesheet.png)。轻量宠物包包含精灵图、角色信息、动作参数和许可证。

## 动作与布局

当前版本采用放大后的角色，待机首帧可见高度约为 195 像素。精灵图为 **1536 × 2288** 透明 PNG，8 列 × 11 行，每格 192 × 208 像素。从左上角开始，行列编号从 0 起算。

| 行 | 状态 | 帧数 | 预览 |
| --- | --- | ---: | --- |
| 0 | 待机 · idle | 6 | [眨眼呼吸](previews/idle.gif) |
| 1 | 向右跑 · running-right | 8 | [向右](previews/running-right.gif) |
| 2 | 向左跑 · running-left | 8 | [向左](previews/running-left.gif) |
| 3 | 招手 · waving | 4 | [打招呼](previews/waving.gif) |
| 4 | 庆祝 · jumping | 5 | [振翅小跳](previews/jumping.gif) |
| 5 | 失落 · failed | 8 | [低头收翼](previews/failed.gif) |
| 6 | 等待 · waiting | 6 | [捧手歪头](previews/waiting.gif) |
| 7 | 构思 · running | 6 | [画笔思考](previews/running.gif) |
| 8 | 完稿 · review | 6 | [点头点赞](previews/review.gif) |
| 9–10 | 注视 · look | 16 | [顺时针环视](previews/look.gif) |

第 0 行第 6 列是额外的中性帧。注视方向从正上方开始，每步顺时针旋转 22.5°。共 57 个动作帧、16 个注视帧和 1 个中性帧，其余 14 格留空。每帧时长和方向坐标见 [manifest.json](manifest.json)。

## 拆帧与重组

使用 Python 3.10 或更高版本，在解压后的项目目录运行以下命令。只有拆帧工具需要安装 Pillow。

```sh
python -m pip install Pillow
python sprites.py check
python sprites.py split
python sprites.py pack
python sprites.py check --sheet build/spritesheet.png
```

`split` 将 74 张透明 PNG 写入 `frames/`，可在此修改动作。保留画布尺寸和透明边距，再运行 `pack` 输出到 `build/spritesheet.png`。为保护修改，工具会拒绝覆盖已有目录或文件。可用 `--frames` 和 `--sheet` 指定新路径。`check` 检查布局、透明空格和贴边情况。

## English

Shuanghui is a little white dragon artist with nine animations and sixteen gaze directions. Extract the full project ZIP and open `index.html` offline. Choose the last button for pointer tracking. The RGBA atlas, timing data and Python split/pack utility are included.

## 来源与许可

由 Zhenstudio 发布。角色立绘及动画使用 AI 辅助生成，依据角色三视图进行 Q 版设计。原始参考图未收录。仓库内代码与发布者有权授权的素材采用 [MIT 许可证](LICENSE)。
