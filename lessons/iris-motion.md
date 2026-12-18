# 让观众跟得上快剪 · 从一段 38.7 秒的音乐动画学三种 Skill

[B70 原片 BV1WSUuz6EX6](https://www.bilibili.com/video/BV1WSUuz6EX6/) · Cyaegha_Xu · 北京时间 2026-12-16 08:00:00 发布，12-17 21:11:29 收藏。单 P《【Astra6.3/含工程&Skill】magical, very magical world 片段测试》，总长与 P1 均 00:00:39。

这套工程适合已有插画、想做音乐短片的人。它把构图、元素运动和音乐节奏分开控制。整段生成后若只想让一个图标晚三帧出现，往往很难保住其他细节。在这个工程里可以按帧查位置，局部比较两版入场，其他层保持原样。Python 编排镜头、文字和运动，OpenGL 把图版、遮罩和印刷效果合成画面。作者另在简介说明部分图像素材由 imagegen 制作。

## 先看三个剪辑决策

- **00:00–00:04** 从圆形中心图案切到绿黄斜线、手掌和飞鸟。可以试着只盯鸟头，看斜线如何把注意力带到下一幅画的飞行方向。视觉连贯不要求每一帧都留着同一张背景。
- **00:10–00:14** 黑黄色条带、圆形刻度和蓝色横带轮换。暂停在 00:12 左右，先认出中间的星，再看周边刻度。把装饰和主图同时放大，会让它们争夺这个阅读位置。
- **00:27–00:30** 手边的亮圆、纸鹤剪影和下一幕蓝色圆窗形成视觉接力。**00:35–00:38** 花眼与题签收束。最后几秒适合做逐帧练习，前面观察到的形状关系是画面分析，下面的精确帧号取自作者工程。

## 如何让 AI 分工修改同一个镜头

[项目说明](https://github.com/novahanser/ai-motion-creation/tree/main/projects/iris-vii-r13)和[工程及单独 Skill 下载](https://github.com/novahanser/ai-motion-creation/releases/tag/iris-vii-r13)已定位。只学习方法可以先取 Skills 包，每个目录连同 guides、scripts 以及已有的 agents 一起保留。想看原镜头的时间表和图层就取完整工程。作者标注非商业用途，代码与作品的具体条款见[仓库说明](https://github.com/novahanser/ai-motion-creation)。

1. 用 [design-constructed-collage](https://github.com/novahanser/ai-motion-creation/blob/main/skills/design-constructed-collage/SKILL.md) 定静帧。先让 AI 交一张主体、标题和空白区清楚的画面，再给出 4∶3 版。检查窄版有没有切掉主图或挤压字形。
2. 用 [compose-graphic-motion](https://github.com/novahanser/ai-motion-creation/blob/main/skills/compose-graphic-motion/SKILL.md) 做单镜。分别指定先出现的轮廓、随后进入的文字和最后接手的图形。让 AI 列出每层的起点、最快帧和停留区间，方便发现遮挡。
3. 用 [direct-rhythm-pv](https://github.com/novahanser/ai-motion-creation/blob/main/skills/direct-rhythm-pv/SKILL.md) 检查跨镜。告诉它音乐重音对应的播放帧、前一镜的离场方向和后一镜的落点。对节奏不满意时，先改入场速度，再考虑增加切镜。

## 练习 · 为什么你调的关键帧总差 0.3 秒

作者定剪采用 30 fps，工程帧 F 从 0 到 1169，剪掉开头 9 帧后剩 1161 帧。播放帧 P 从 0 开始，故 F = P + 9。要改播放第 35 秒的动作，定位 P1050、F1059。直接改 F1050 就早了 0.3 秒。若配回原曲，播放零点对应原曲 02:42.300。发布包里的 MP4 无声。

打开工程内 docs/entry.html，对比 F1064 即 P1055 的两版红心位置。作者记录相差 68 像素。先判断哪一版给观众留下足够时间辨认红心，再步进 F1092 到 F1093 看金环接手。位置差不能直接当成速度差，要比较连续帧位移。比如自拟的三帧横坐标为 10、18、30 像素，两段速度分别为每帧 8、12 像素，后半段在加速。只读首尾位置会漏掉这个变化。

如需检查工程完整性，作者在项目目录给出以下两步，校验用 Python 3.11 及以上。作者渲染验证环境为 Windows x64、CPython 3.13 和 OpenGL 4.1。本次没有在 Mac 运行工程。

```sh
python tools/check_release.py --strict
python project/make13.py verify
```

2026-12-18 阅读。公开字幕为空，本地约 38.71 秒，有音轨，全段 ASR 仅返回无关短语，未提取口播。逐秒抽看 39 帧，另核对作者项目说明及节奏、动效 Skill 文本。Astra 6.3、三天与周额度 10% 是作者自述，缺少调用日志，无法据此估算其他项目成本。
