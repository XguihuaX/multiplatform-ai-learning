# DSH 专题资料表

初次搭建请从[DSH 学习正文](../lessons/dsh.md)开始。下表将四条视频与此前收藏的九条笔记按用途串起来。每条素材保留独立编号及阅读范围。

| 想了解什么 | 资料 | 可以据此判断什么 |
| --- | --- | --- |
| 工作台与角色搭建 | [B26 鲸鱼娘完整教学](../knowledge/dsh/B26.md) · [B01 工作台整合思路](../knowledge/dsh/B01.md) | B26 有章节和操作画面，可定位 QQ、语音和人格配置；B01 主要说明工作台整合方向。 |
| 插件与成本 | [B27 九个插件](../knowledge/dsh/B27.md) · [B02 dsh-ops](../knowledge/dsh/B02.md) · [B13 Live-Compact](../knowledge/dsh/B13.md) | B27 能区分上下文和账单读数，B02 讨论缩短工具输出，B13 提出增量压缩。节省比例、缓存命中率需要同任务对照。 |
| 角色设定与持续行为 | [B24 推理前缀](../knowledge/dsh/B24.md) · [B18 SurfCore](../knowledge/dsh/B18.md) · [B05 记忆](../knowledge/dsh/B05.md) · [B06 主动行为](../knowledge/dsh/B06.md) | B24 可看生成样例，B18 有渠道、身份和记忆的项目资料。B05、B06 目前只读到简介，内部实现仍待核实。 |
| 画面怎样进入对话 | [B25 手机视频通话](../knowledge/dsh/B25.md) · [B20 一起看视频](../knowledge/dsh/B20.md) | B25 展示角色回应手机所拍环境；B20 用播放器时间定位视频字幕和分镜，两者输入不同。 |
| 用视觉反馈验收作品 | [B12 Oil UI](../knowledge/dsh/B12.md) · [B15 Blender 直连](../knowledge/dsh/B15.md) | 网页设计可比较候选首屏和截图。Blender 场景可在修改后从多个视角检查实际渲染。 |

通用运行机制可延伸阅读[上下文、规则与外部记忆](../knowledge/workflows/X18.md)。要比较不同 Agent 的实现，可记录哪一层保管会话、选择工具、执行动作，以及如何把结果交回模型；这些问题也适用于分析 Momo 或 MaiBot。

2026-11-21：[video-watch-plus视频阅读说明](../lessons/video-watch-plus.md)，补充预分析、取帧与浏览器协作。

2026-11-22：[DSH感知与操作工具详解](../lessons/dsh-perception-tools.md)，对应B34；从分镜/ASR、实时陪看到Windows操作，附依赖、参数与最小验证案例。

[CREMATOR工具结果管理](../lessons/cremator-context-memory.md)：官方文档补充，关联视频待读。

[角色对话与记忆星图展示解读](../lessons/video-call-demo.md)：B38，音轨无可信教学说明，按可见界面分析。

12月4日：CREMATOR讲义已补齐原视频全段转写与关键画面，含成本和缓存的真实时间定位。

## 2026-12-07：理解扩展再组合

[Skill、MCP、CLI、Hook及checkup详细讲义](../lessons/agent-extension-checkup.md)：区分流程、外部连接、程序、事件检查与宿主插件，附自动学习工作流案例及真实视频时间轴。

## 通话与记忆

[B39 从设备选择到记忆写入](../lessons/call-memory.md) · 用重叠称呼测试长期偏好。

## 从人物素材到日程自拍

先用 [B32 四库建档](../lessons/dsh-selfie-library.md) 做手动对照，再用 [B30 日程联动](../lessons/dsh-schedule-selfie.md) 检查当前活动与照片。

## 操作反馈与完成条件

[B55 工具执行前查资料](../lessons/dsh-research-guard.md) · 区分检索记录与依据质量。

## 用量与预算

[B51 八种节省方法与十五条视频预算](../lessons/dsh-token-cost.md) · [本地计算器](../scripts/usage_cost.py)

## 角色记忆与操作许可

[B56 SurfCore 先行版](../lessons/surfcore-decisions.md) · [双签与场合隔离示例](../scripts/consent_demo.py)

## 上下文归档与回读

[B37 Live Compact](../lessons/dsh-live-compact.md) · [关键词检索与按行回读](../scripts/lesson_lookup.py)
