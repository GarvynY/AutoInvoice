# AutoInvoice PPT - Narrative design

## ① 用户意图对齐

目标受众：大学课程 MAEG5735 Applied Computational Intelligence 的授课老师/助教，场景为 3 分钟课程项目演示 + 书面报告评分。核心目标：让评审相信"五个教程算法中，Neural Network 最适合做文本分类类自动化任务；我们据此做出了可运行、可量化、有真实结果的 AutoInvoice 系统"。PPT 长度：13 页，其中 Hero 3 页（封面、结果页、结束页），占 23%。视觉调性：学术严谨、蓝白克制、证据驱动、信息密集、3 分钟可讲完。内容边界：必须覆盖题目指定的 6 个章节（Background & Existing Problem / Literature Survey / Idea & System Design / Theory & Methodology / Results & Performance / Conclusion + 链接页）；必须对比 5 个指定教程算法；必须展示真实测得的指标；不编造真实企业数据（明确标注 synthetic dataset）；不出现与课程无关的算法（如 Transformer）。

## ② 页面布局骨架

全篇 13 页分 6 章：封面(1)、目录(2)、背景与问题(3-4)、文献调研(5-6)、系统设计与理论(7-9)、结果与性能(10-11)、结论与链接(12-13)。Hero 页定位：第 1 页封面、第 10 页结果高潮、第 13 页结束链接页，三者互不相邻，间隔均 ≥1 页 Supporting。rhythm 曲线：1 peak → 2 transition → 3 valley → 4 peak → 5 valley → 6 transition → 7 transition → 8 valley → 9 valley → 10 peak → 11 valley → 12 transition → 13 peak；无连续 3 页 valley。非对称版式预算：第 2,3,4,5,6,7,8,9,10,12 页共 10 页为非对称，占 77%。对称版式仅第 1 页封面与第 13 页结束页（均为仪式段），第 11 页表格页使用图表+洞察（对称）作为第 3 页对称——调整为第 11 页使用非对称"左标题+右内容"承载表格，从而对称页严格控制在 2 页。`N卡片横排` 全篇 0 次。

## ③ 页面大纲

| # | title | type | role | rhythm | layout | visual | visual_role | density | anti_pattern | description |
|---|---|---|---|---|---|---|---|---|---|---|
| 01 | AutoInvoice: Neural Network-Powered Invoice Automation | cover | hero | peak | 全幅图+骑线文字 | L1: 神经网络拓扑 SVG（占右 55%） | anchor | 字数约60 / 图1 / 留白25% | 禁止装饰小图顶替主视觉；禁止红金营销感 | 课程项目封面，中英标题、课程代码、汇报人、日期 |
| 02 | Roadmap | catalog | supporting | transition | 左标题+右内容 | L3: 章节编号条 | evidence | 字数约90 / 图0 / 留白20% | 禁止圆球编号；禁止六卡横排 | 六章导航，编号+标题+一句摘要 |
| 03 | Background: invoice processing is still manual | content | supporting | valley | 非对称双栏 | L1: 人工流程 vs 自动流程 SVG（占左 60%） | evidence | 字数约230 / 图1 / 留白15% | 禁止等宽双栏；禁止空泛口号 | 展示人工录入发票的 5 步流程与时间成本 |
| 04 | Existing problem and project objective | content | supporting | peak | 巨型数字+洞察 | L1: 大数字 90s（≥72px） | anchor | 字数约150 / 图0 / 留白25% | 禁止把巨数塞进卡片角落；禁止四卡横排 | 用单张发票 90 秒人工录入作为问题锚点，提出自动化目标 |
| 05 | Literature survey: five tutorial algorithms | content | supporting | valley | 左标题+右内容 | L1: 五算法对比表（占右 68%） | evidence | 字数约300 / 表1 / 留白10% | 禁止缩小为五个等宽卡片；禁止只列名字不列来源 | 对比 5 个教程算法：教程编号、擅长任务、局限、是否选用 |
| 06 | Why Neural Network was selected | content | supporting | transition | 非对称双栏 | L1: 决策漏斗 SVG（占左 58%） | evidence | 字数约180 / 图1 / 留白20% | 禁止上下等分；禁止促销式打勾列表 | 论证分类任务需要判别式学习，优化类算法不适合 |
| 07 | System design: the AutoInvoice pipeline | content | supporting | transition | 上大图+下方卡片 | L1: 端到端架构 SVG（占上 60%） | anchor | 字数约170 / 图1 / 留白12% | 禁止把架构拆成散碎卡片；禁止 50:50 双栏 | 输入→TF-IDF→MLP→字段抽取→结构化输出 |
| 08 | Theory and methodology | content | supporting | valley | 左标题+右内容 | L1: MLP 结构 SVG + 公式（占右 65%） | evidence | 字数约240 / 图1 / 留白15% | 禁止纯文字段落；禁止公式小于 22px | ReLU、Adam、反向传播、交叉熵；隐藏层 64→32 |
| 09 | Experimental setup | content | supporting | valley | 非对称双栏 | L1: 数据集与超参数表（占左 62%） | evidence | 字数约260 / 表1 / 留白12% | 禁止等宽卡片；禁止省略噪声设计说明 | 600 张合成发票、5 类、18% 跨类噪声、80/20 划分、5 折 CV |
| 10 | Results: the network classifies 99.17% correctly | content | hero | peak | 巨型数字+洞察 | L1: 大数字 99.17%（≥96px）+ 指标条 | anchor | 字数约160 / 图1 / 留白22% | 禁止等宽卡片横排；禁止把核心指标埋进表格 | 测试准确率、Macro F1、CV、基线对比、推理耗时 |
| 11 | Performance detail and error analysis | content | supporting | valley | 左标题+右内容 | L1: 混淆矩阵表（占右 62%） | evidence | 字数约250 / 表1 / 留白12% | 禁止只报好消息不报误判；禁止图表缺洞察 | 每类 P/R/F1、唯一误判 Utilities→Catering、原因分析 |
| 12 | Conclusion and core impact | content | supporting | transition | 非对称双栏 | L1: 影响链 SVG（占左 55%） | evidence | 字数约190 / 图1 / 留白18% | 禁止空泛"未来可期"；禁止三卡并列 | 结论：算法选型正确、系统可运行、时间与差错显著下降 |
| 13 | Demo and deliverables | ending | hero | peak | 全屏视觉+大标题 | L1: 链接面板（占中 60%） | anchor | 字数约150 / 图0 / 留白25% | 禁止假链接不标注占位；禁止烟花金装饰 | 视频/代码/PPT 链接（明确标注占位），3 分钟演讲提示 |
