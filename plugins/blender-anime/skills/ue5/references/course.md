# 课程索引与证据

[次次先生的 B 站补档页](https://www.bilibili.com/video/BV17fBFB4EFX/) 标注发布于 2025-12-19，简介称未完结、暂停更新。下表按该视频页面的分集顺序整理，标题去掉重复前缀。时间为单集总长。最右列是本技能建议做的练习。分集链接按 B 站 p 参数构造。16 集均在本机分段抽帧，辅以本机语音识别定位讲解。仅概括可核实的步骤，识别可能有误，回看时以原片为准。

| 分集 | 主题 | 时长 | 可验证的练习 |
|---|---|---|---|
| [P1](https://www.bilibili.com/video/BV17fBFB4EFX/?p=1) | 前言 | 09:04 | 锁定目标机位与曝光，存基线 |
| [P2](https://www.bilibili.com/video/BV17fBFB4EFX/?p=2) | 拆分学习 | 17:19 | 分开比较底色、明暗、反射、线条 |
| [P3](https://www.bilibili.com/video/BV17fBFB4EFX/?p=3) | 逆推贴图功能 | 24:15 | 单通道灰阶与常量替换 |
| [P4](https://www.bilibili.com/video/BV17fBFB4EFX/?p=4) | 皮肤材质 | 48:39 | 用手臂检查明暗交界与反光面积 |
| [P5](https://www.bilibili.com/video/BV17fBFB4EFX/?p=5) | 衣服知识点拆分 | 17:47 | 标出布、皮、金属分区 |
| [P6](https://www.bilibili.com/video/BV17fBFB4EFX/?p=6) | 衣服基础材质 | 21:29 | 关高光核对暗部褶皱 |
| [P7](https://www.bilibili.com/video/BV17fBFB4EFX/?p=7) | 衣服质感 | 41:48 | 同灯旋转比较反射宽度 |
| [P8](https://www.bilibili.com/video/BV17fBFB4EFX/?p=8) | 面部基础颜色 | 27:59 | 隔离腮红、眼窝与方向阴影 |
| [P9](https://www.bilibili.com/video/BV17fBFB4EFX/?p=9) | 头发基础 | 38:46 | 先看整头体积与发根渐变 |
| [P10](https://www.bilibili.com/video/BV17fBFB4EFX/?p=10) | 头发细化 | 17:56 | 逐束验证遮罩、UV 和发流 |
| [P11](https://www.bilibili.com/video/BV17fBFB4EFX/?p=11) | 头发高光 | 35:41 | 旋转相机检查亮带连续性 |
| [P12](https://www.bilibili.com/video/BV17fBFB4EFX/?p=12) | 眼睛透视 | 11:00 | 区分眼球视差与穿过刘海的可见性 |
| [P13](https://www.bilibili.com/video/BV17fBFB4EFX/?p=13) | 眉毛细化 | 11:52 | 检查侧脸、抬眉与遮挡 |
| [P14](https://www.bilibili.com/video/BV17fBFB4EFX/?p=14) | 刘海阴影 | 18:53 | 扫光检查额头投影与脸部明暗重叠 |
| [P15](https://www.bilibili.com/video/BV17fBFB4EFX/?p=15) | 等距边缘高光 | 33:38 | 固定分辨率量近远景像素宽度 |
| [P16](https://www.bilibili.com/video/BV17fBFB4EFX/?p=16) | 描边 | 16:39 | 检查轮廓闭合、遮挡和远景闪烁 |

## 范围和出处

- **作者材料**　[简介所附飞书链接](https://b08fcsxygn.feishu.cn/docx/HGUOdvwYQoJFg4xSXtFcqb2Enyj?from=from_copylink) 可从课程简介核对，未取得正文。[分集摘记](lessons.md) 是独立学习记录，不属于官方课件。P8 可见鼻部和唇部高光，P12 的画面明确涉及眼球视差。今后拿到公开讲义或用户提供的片段，可按实际章节、页码或片段记录新增证据。
- **独立实践**　[meecarlo 的 Unity URP 记录](https://meecarlo.com/laevatain/) 第 4、5、9 节分别讨论平滑头部法线和发流、面部阈值与受限投影、深度邻域边光。其自述眉睫透发未实现。[S7arry 的 Unity 衣料记录](https://www.s7arry.top/article/zmd1) 第 1、3 节展示通道分析与 Ramp 分层，特定贴图布局不可套给其他角色。
- **UE 迁移**　实践篇中带分集链接的说明提取自抽样画面。额外阈值定义、替代节点组合、故障测试和起步参数由本技能设计，无法据此确认游戏官方管线。引擎概念可核对 Epic 的[着色模型](https://dev.epicgames.com/documentation/en-us/unreal-engine/shading-models-in-unreal-engine)和[后处理材质](https://dev.epicgames.com/documentation/en-us/unreal-engine/post-process-materials-in-unreal-engine)。在线文档默认版本可能更新，节点行为以项目对应引擎为准。
