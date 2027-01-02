**学习正文：[《从角色图到会说话的形象》](../lessons/animation.md)。** 以下保留跨素材整理记录。

# 角色制作与驱动管线

这批素材覆盖了多个不同环节，适合按管线维护：

| 环节 | 收藏 | 当前可学内容/缺口 |
| --- | --- | --- |
| 角色建模 | B03、B09、B15 | B15有官方工具文档；长课程B03待逐章阅读 |
| 头发 | B10 | [HairDeck 发片试戴与动态检查](../lessons/hairdeck.md)，第三方包未实测 |
| 单图可动形象 | X02 | RuiC-2D；正面插画、控制点、动作与音频/摄像头驱动 |
| 动作与动画 | B04、B11、B17 | [B11 动作匹配与脚滑测试](../lessons/locomotion.md)，与 B04、B17 分开核查 |
| 表情 | B23 | 可见语义到脸部通道演示；两P未完整读取 |
| 模型物理 | B19 | 有插件入口，具体参数与效果待补 |
| 参数化与驱动 | X15 | 可见Relight灯光参数，软件身份待补 |
| 生成视频衔接 | B16 | 具体衔接手法尚未读到 |

本专题的整合判断：先明确最终产物是3D可编辑模型、MMD演出、虚拟直播形象还是生成视频，再决定各工具是否真的能连接。不同产物的文件格式、骨骼、材质和驱动接口不相同。

[Blender插件](https://github.com/sixtysevenlf/dsh-blender-plugin)最值得先借鉴的是参数化构建和视觉验收：保留可重建脚本，用多视角或渲染结果检查修改，而不仅检查命令返回成功。

下一轮优先补B03完整操作章节、B23两P时间轴。当前不生成未经观看支持的建模教程。

2026-11-21：[Fleshy接触形变说明](../lessons/fleshy-contact-deformation.md)，补充接触表现与应用条件。

[日常动画首帧与逐镜制作](../lessons/animation-first-frame-workflow.md)：B35关联官方文档补充，视频正文待读。

## 单图角色分层

[AstraLayering实测解读与使用路线](../lessons/astra-layering.md)：结构、临摹与补全分别验收；附工作台步骤和桌宠素材案例。B58、B59 已有讲义，B61 的目标交互解读见下文。

## 表情素材与连续驱动

- [SoullinkEmotion3D](../lessons/soullink-emotion-3d.md)：VAD、AU、头眼独立控制及文字表演。
- [LumenACTF](../lessons/lumenactf-expression-extraction.md)：从视频提取可编辑轨道的思路与质量检查，安装入口尚待核实。

## Agent几何工具

[Forma／Sculta建模讲义](../lessons/forma-sculta-agent-modeling.md)：规则零件、单位与布尔、模型验收；导出不保留角色绑定和动画，作为独立道具生产工具理解。

[Seedom实景合成准备说明](../lessons/seedom-setup-notes.md)：官方资料补充，视频正文已补齐。

[循环边塑形与松弛](../lessons/curved-loop-modeling.md)：B67画面操作解读，完整复现待核查。

- [VRM 制作](../lessons/vrm-avatar-preparation.md)
- [实景合成](../lessons/seedom-compositing.md)

- [HAST-SEC v0.2 目标取放](../lessons/hast-sec-targets.md) · 画面解读，公开 v0.1 另列。

## 编排镜头与响应外力

[B70 音乐动画的三种 Skill](../lessons/iris-motion.md)用于预定镜头，[B36 ReflexBody](../lessons/reflex-body.md)用于实时拉拽与平衡控制。

## 角色修改与验证

[B50 Zipzi 与 Python SDK](../lessons/zipzi-controls.md) · 检查微笑和颈部旋转的叠加。

## 静态外观和动作分开验证

[B35 首帧与日常节奏](../lessons/everyday-anime.md) · [B43 表情与局部上色](../lessons/face-uv.md)

## 多参考视频

[B49 H3 单采与双采](../lessons/h3-reference-video.md) · 从动作连续性和成片耗时判断工作流。

## 三视图与角色造型

[B52 用 Codex 迭代 Blender 角色](../lessons/blender-character-views.md) · 分别检查眼部比例和侧面头深。

## 有限动画

[B42 一人制作与局部重画](../lessons/limited-animation.md) · [八秒分镜表](../templates/limited-animation.csv)

## 手绘画风与场景连续性

[B40 从人设到视频](../lessons/hand-drawn-continuity.md) · [跨镜头检查单](../templates/animation-continuity.md)
