---
name: cns-paper-translation
description: CNS论文汉化（亦可称CNS汉化、论文汉化）：将用户提供的英文研究论文、综述或指南完整译成中文，参照原刊版式制作可编辑稿与PDF。内置Cell、Nature、Science样板及Science Immunology、Neuron、Developmental Cell、Med、NEJM、The Lancet、JAMA、The BMJ、Nature Genetics、Immunity、Nature Reviews Cardiology、Nature Reviews Neuroscience、Nature Reviews Genetics、Nature Reviews Molecular Cell Biology、Nature Biotechnology、Nature Methods、Nature Machine Intelligence、Nature Cardiovascular Research、Circulation、Circulation Research、Cardiovascular Research、European Heart Journal扩展，另含Circulation及EHJ指南变体与A4单栏预印本；保留科学数据与引文，处理下载来源信息并附文末原文信息。用于全文汉化、期刊样式排版或已有译稿修订；仅摘要解读、文献检索或论文原创写作不需要此技能。
---

# CNS 论文汉化

把论文译得完整，也把它排得像论文。以 **Cell / Nature / Science 三套可编译样板**作为入口，提供 Science Immunology、Neuron、Developmental Cell、Med、NEJM、The Lancet、JAMA、The BMJ、Nature Genetics、Immunity、Nature Reviews Cardiology、Nature Reviews Neuroscience、Nature Reviews Genetics、Nature Reviews Molecular Cell Biology、Nature Biotechnology、Nature Methods、Nature Machine Intelligence、Nature Cardiovascular Research、Circulation、Circulation Research、Cardiovascular Research、European Heart Journal 扩展、两种指南变体及A4单栏预印本；其他期刊先从原文提取版式再适配。样板是已完成中文译稿的可复用设计，不是期刊官方模板，也不承诺中文与英文逐页相同。

## 选择入口

- **新论文全文汉化**：以用户给定的 PDF 或原始文档为事实来源，先确认内容边界与原刊外观，再翻译和排版。
- **已有译文换版式**：优先使用已经核对的译文和书目；保存内容指纹，避免换版时重新翻译造成漂移。
- **局部修订**：直接修改现有工程。只删引用框、补原文信息或清除下载标记时，不重译全文、不重做其余布局。
- **只要译文或指定其他格式**：服从指定产物；不强制双栏、LaTeX 或额外模板。数学证明全文转写可使用环境中对应的数学转换技能。

当前用户的范围、格式和新偏好优先于以下默认做法。

## 内置样板

读取 [期刊配置与编译方法](references/journal-profiles.md)，选最接近原文的一套，再检查原 PDF 首页、正文、图表页和末页。期刊同名不代表不同年代、文章类型的版式相同。

| 样板 | 入口 | 主要区别 |
|---|---|---|
| Cell | [cell.tex](assets/templates/cell.tex) | Review与Article、通栏题名摘要、双栏、红色层级；Article独立图形摘要与数字上标 |
| Nature | [nature.tex](assets/templates/nature.tex) | Review与提前在线Article、黑白衬线、元数据窄栏与作者摘要宽栏、首页单位脚注、数字上标引文 |
| Science | [science.tex](assets/templates/science.tex) | 独立研究摘要页、正文左栏起题名、斜体括号数字引文 |
| Science Immunology | [science-immunology.tex](assets/templates/science-immunology.tex) | 红色文类页眉、左宽区题名与连续摘要、右侧版权栏、同页双栏、独立编辑摘要与单栏补充材料 |
| Developmental Cell | [developmental-cell.tex](assets/templates/developmental-cell.tex) | 独立图形摘要／要点／简介、灰色Technology类型、通栏蓝色连续摘要、无衬线双栏与STAR方法资源表 |
| Med | [med.tex](assets/templates/med.tex) | 独立图形摘要、灰底背景与意义框、红标签蓝字结构化摘要、无衬线双栏及数字上标 |
| Neuron | [neuron.tex](assets/templates/neuron.tex) | 独立图形摘要／要点／简介、灰色NeuroResource、完整作者单位、连续蓝色SUMMARY同页双栏、在印引用框与STAR资源表 |
| NEJM | [nejm.tex](assets/templates/nejm.tex) | 红色刊名、米底研究类型与摘要横栏、灰作者、右侧出版信息及米底图注 |
| The Lancet | [lancet.tex](assets/templates/lancet.tex) | 绿色外侧页签与细线、黑色题名、绿色作者、外侧单位栏、衬线双栏及检索框 |
| JAMA | [jama.tex](assets/templates/jama.tex) | 深红Research整幅顶栏、亮红标签、米底结构化摘要、侧栏、要点及淡米色表格行带 |
| The BMJ | [bmj.tex](assets/templates/bmj.tex) | 蓝色RESEARCH栏、元数据窄栏、结构摘要与左伸认识框、宽左留白及全宽图表 |
| Circulation | [circulation.tex](assets/templates/circulation.tex) | 绿色研究类型线、全宽结构化摘要、临床展望与缩写框、无衬线双栏、黑色上标 |
| European Heart Journal | [european-heart-journal.tex](assets/templates/european-heart-journal.tex) | 红色转化研究层级、浅米底结构化摘要、独立结构化图形摘要与转化展望、双栏图文混排 |
| Nature Genetics | [nature-genetics.tex](assets/templates/nature-genetics.tex) | 绿色首页顶线、黑色大题名、约1:2日期与作者摘要区、Article/Review首页结构、双栏图文及方法扩展 |
| Immunity | [immunity.tex](assets/templates/immunity.tex) | Cell 家族布局、蓝色刊头、数字上标引文 |
| Nature Reviews Cardiology | [nature-reviews-cardiology.tex](assets/templates/nature-reviews-cardiology.tex) | 紫色顶线、独立摘要目录页、蓝色上标、跨页表格 |
| Nature Reviews Neuroscience | [nature-reviews-neuroscience.tex](assets/templates/nature-reviews-neuroscience.tex) | 每页绿色顶线、轻字重题名、独立摘要目录页、蓝色上标、汇总表/框文/术语表 |
| Nature Reviews Genetics | [nature-reviews-genetics.tex](assets/templates/nature-reviews-genetics.tex) | 每页红色顶线、轻字重单行题名、独立摘要目录、侧置图注、灰蓝双栏框文及条带跨页表 |
| Nature Reviews Molecular Cell Biology | [nature-reviews-molecular-cell-biology.tex](assets/templates/nature-reviews-molecular-cell-biology.tex) | 每页蓝色顶线、三行轻字重题名、独立摘要目录、栏内双列术语表、整页图与次页双栏图注、重点文献评注 |
| Nature Biotechnology | [nature-biotechnology.tex](assets/templates/nature-biotechnology.tex) | 简讯首页黄色顶线、约1:2日期/摘要区、双栏数学正文、蓝色上标 |
| Nature Methods | [nature-methods.tex](assets/templates/nature-methods.tex) | 橙色首页顶线、约1:2日期/摘要区、双栏正文、通栏表/框/图、蓝色上标 |
| Nature Machine Intelligence | [nature-machine-intelligence.tex](assets/templates/nature-machine-intelligence.tex) | 青蓝首页顶线、日期／作者摘要、双栏、通栏图、米灰框及红色报告附页 |
| Nature Cardiovascular Research | [nature-cardiovascular-research.tex](assets/templates/nature-cardiovascular-research.tex) | 粉红首页顶线、Letter／提前在线 Article、约1:2日期/作者摘要区、同页双栏、Article 文末通栏单位 |
| Cardiovascular Research | [cardiovascular-research.tex](assets/templates/cardiovascular-research.tex) | 橙红细线与层级、黑色通栏题名、通栏米底结构化摘要、无衬线双栏、书目后灰底转化展望 |
| Circulation Research | [circulation-research.tex](assets/templates/circulation-research.tex) | 蓝色综述类型线、全宽摘要同页接双栏、长缩写框、通栏图注、黑色上标 |
| Circulation 指南 | [circulation-guideline.tex](assets/templates/circulation-guideline.tex) | 红色指南类型线、轻字重黑题名、委员会首页、独立COR/LOE色栏 |
| A4 单栏预印本 | [preprint.tex](assets/templates/preprint.tex) | 黑白无衬线单栏、全宽题名作者与加粗连续摘要、蓝色数字上标、公式及可续页伪代码 |
| EHJ／ESC 指南 | [european-heart-journal-guideline.tex](assets/templates/european-heart-journal-guideline.tex) | 黑色粗题名和任务组首页、深红层级、推荐内容/Class/LOE分列 |

总览仅展示9本期刊各一张首页，采用3列×3行：第一行为Cell／Nature／Science，第二行为NEJM／The Lancet／JAMA，第三行为The BMJ／Circulation／European Heart Journal。全部25本期刊及1个预印本类别、28套样板和93页单独演示仍完整保留；其余16本期刊、其他首页、图文、长表及框文见各期刊PDF。使用 `scripts/make_overview.py` 从已核验首页重建总览，同步计数与说明。

Nature Machine Intelligence 的[3页中性演示](assets/previews/nature-machine-intelligence.pdf)覆盖正式刊期 Article 首页、通栏图表与双栏图注、米灰底理论框和红色研究报告附页。青蓝顶线仅用于首页，左侧日期与右侧作者摘要区约为 1:2，作者单位置于首页底部。报告附页展示表单字段、勾选状态及文末原文信息。

Science Immunology 的[4页中性演示](assets/previews/science-immunology.pdf)依次展示研究首页、主图与双栏文末内容、独立编辑摘要及 Letter 单栏补充材料。研究首页保留左宽区连续摘要、右侧版权窄栏及同页双栏引言，文类和主要章节采用实测红 `#B5111B`，正文引文为深色斜体括号数字。补充目录逐项区分 PDF 所载内容与另行提供的附件。此刊保留单独预览，九刊总览格位保持原有安排。

Neuron新增[3页原创中性演示](assets/previews/neuron.pdf)：独立图形摘要／Highlights及Authors／Correspondence／In brief、灰色NeuroResource研究首页与完整作者单位、连续蓝色SUMMARY同页接无衬线双栏，以及原创矢量图／完整图注／可续页STAR资源表／声明／英文占位书目和最后出处。实测蓝#0097D1、红#AB4D4C、类型灰#B3B3B3。页顶在印引用框全部使用中性占位，明确区分在印引用年与未来预排刊期；不据预排页脚补造正式发表日期。仅增加单独预览，九刊总览格位保持。

指南变体单独预览：[Circulation指南PDF](assets/previews/circulation-guideline.pdf) · [EHJ／ESC指南PDF](assets/previews/european-heart-journal-guideline.pdf)。两者属于文体扩展，不重复计为期刊，也不占总览格位。

Cell现有单独演示PDF扩为4页：原有Review两页保持，后接2026年Article的独立图形摘要／研究要点页，以及通栏题名摘要与双栏正文页。Article采用数字上标引文；Review保留作者—年份引文。Cell仍只计一套样板，总览继续仅采用原第1页。新增内容均为原创中性占位，不含真实论文全文、数据、作者或原图。

Nature现有单独演示PDF扩为4页：原有Review两页保持，后接2026年提前在线Article结构的两页中性演示，展示研究首页、通栏作者单位脚注、图文和方法／扩展内容。Nature仍只计一套样板，总览继续仅采用原第1页。

Nature Cardiovascular Research 的[5页中性演示](assets/previews/nature-cardiovascular-research.pdf)含原有3页 Letter 和新增2页 Article。Article 展示三行长题名、日期与作者摘要的约1:2分栏、同页双栏开篇、首页脚注指向文末通栏作者单位，以及正文与原创跨栏图、完整图注的紧密衔接。提前在线文件若保留在线日期占位且无正式卷期或页码，译稿如实标明。粉红顶线采用实测 RGB `(.9299916,.0649882,.3929961)`，数字上标引文为 `#0069A5`，报告强调色为 `#ED1C24`。

Cardiovascular Research新增3页原创中性演示：黑色通栏题名、米底Aims／Methods and results／Conclusions及Keywords摘要区和同页双栏开篇，后接图文与米底表格，以及书目后独立灰底Translational perspective和文末出处。源主题红原RGB`(.935,.28,.21)`（近似`#EE4736`）、上标引文蓝`#0000FF`，不沿用EHJ配色或图形摘要页。仅保留单独预览，不增加九刊总览格位。

Developmental Cell新增3页原创中性演示：独立图形摘要／研究要点与右侧作者简介、Technology研究首页的通栏蓝色连续SUMMARY和同页双栏正文，以及图文／STAR方法资源表／声明及文末出处。实测蓝`#0097D1`、红`#AB4D4C`和灰`#B3B3B3`；不继承Med的背景意义框或结构化摘要。仅保留单独预览，不增加九刊总览格位。

Med新增3页原创中性演示：独立图形摘要／研究要点与右侧作者简介、含灰底CONTEXT AND SIGNIFICANCE框与结构化SUMMARY的研究首页，以及双栏图文／方法／声明和文末出处。实测蓝`#0097D1`、红`#AB4D4C`；不继承个人荧光笔高亮或官方转化研究图标。Med仅保留单独预览，不增加九刊总览格位。

Nature Reviews Neuroscience的4页中性演示覆盖独立摘要目录、双栏图文、汇总表与框文、术语表及文末资料。绿色顶线采用核验的原RGB，每页均保留；轻字重衬线题名以常规字重中文字体适配，不直接套用Nature Reviews Cardiology的紫色主题或粗题名。图注字号与行距为7.6/9.2bp；完整译稿仍按实际图文自然重排。

Nature Reviews Genetics 的[4页中性演示](assets/previews/nature-reviews-genetics.pdf)覆盖轻字重单行题名、独立摘要与章节目录、摘要底部作者单位、双栏图文及旁置完整图注、灰蓝双栏框文、带重复列头的跨页条带表，以及声明、英文占位书目和文末原文信息。每页红色顶线采用实测 RGB `(.930998683,.104997329,.205996796)`（最接近8位色为`#ED1B35`），上标引文和刊名蓝为`#0068A5`。核验原稿的出版身份以刊面所载卷、月、年和页码为准，DOI 单独核对。四页预览独立保留，九刊总览继续沿用原有格位。

Nature Reviews Molecular Cell Biology 的[4页中性演示](assets/previews/nature-reviews-molecular-cell-biology.pdf)采用每页 3.5 bp 蓝色顶线、三行轻字重题名和独立摘要目录页。第 2 页在右栏内分两小栏排术语表，第 3 页用原创矢量图演示整页插图，第 4 页从完整双栏图注接回正文，随后列出带中文重点评注的英文示例书目、声明、相关链接与原文信息。正式刊期与在线发表日期分别核对。该刊单独预览，九刊总览保持原有格位。

A4单栏预印本新增[3页中性演示](assets/previews/preprint.pdf)：全宽题名与作者单位、加粗连续摘要同页接正文，后续展示公式、可续页伪代码、原创图及完整图注、补充覆盖与独立出处。预印本是文档类别，单独计数，不占九刊总览格位。未载明服务器、版本日期或DOI时如实说明；PDF生成时间不作为发布日期，期刊卷期不适用时不补造。

复制整个 `assets/templates/` 到任务工作目录后再改，保留共享文件。样板中的题名、作者、示意图、文献和原文信息都是演示内容，必须替换；不要从旧论文继承 DOI、年份、机构、图号、文献数量或图像裁剪坐标。

遇到尚未覆盖的期刊或显著不同的版本，核验并完成当前排版后，将可复用结构扩展为中性样板、来源配置和预览，更新此表及相关说明。实际论文内容、原图和下载信息留在任务工程中，不收入可分享技能。

扩展验收后，更新项目维护的技能源、已安装的本地技能及已有分享包，并核对内容一致；同步前检查并保留各处已有的用户修改。若会话或项目本地规范已明确授权远程仓库与范围，按约定完成提交、推送及合并，不重复请求同一授权。单人维护且已授权自动更新 `main` 时，检查通过后直接完成主分支同步；使用了任务分支或已有 PR 的，也继续完成合并，不强制新建草稿 PR。没有远程授权时先完成本地工作，再确认发布目标与范围；新模板本身不构成对任意仓库的发布授权。

## 从原文到译稿

1. **先建内容清单。** 区分 PDF 物理页与原刊页码，列出摘要、正文各节、方法、图表和完整图注、参考文献、致谢/资助/作者贡献/利益冲突/数据与许可声明。独立研究摘要页、编辑摘要、框文和重点文献评注也算内容。仅提到但未提供的补充材料不能当作已取得或已翻译。
2. **按阅读顺序取文。** 双栏按栏抽取；用页面图像复核跨页续段、连字符、上下标、希腊字母、表格和图注。对扫描页先 OCR，再对照图像校核。不要把下载标记、页码、运行页眉混进正文。
3. **统一术语后翻译。** 基因/蛋白名、数值、剂量、单位、样本量、统计阈值、图表和文献编号保持可追溯。保留否定、比较方向、因果强度和不确定性。发现原文疑点时区分明确排印错误与实质矛盾，不静默修改科学内容；必要时给简短译注。忠实翻译不要求额外检索或更新研究结论；用户要求外部核订时另列核订结果。
4. **长文按稳定边界协作。** 可按章节分工，统一术语表和数据字段，交代首尾跨页续句归属；合并后只保留一次。结果、方法和书目可独立复核。不要把某篇的固定段数作为所有论文的标准。

细化数据组织、覆盖检查、表格和指南的处理时，读取 [内容与验收](references/content-and-qa.md)。

## 排版与图像

- 采用原文的纸张比例、栏结构、题名层级、引文方式、图注位置与页眉页脚；按中文长度重新分页。页脚清楚区分原刊出版信息和独立“中文译页”，可加低调的“非官方中文译稿”。
- 优先保留科学原图的矢量元素和分辨率，完整翻译图注；图内英文保留时附完整中文标签释义，并在交付中如实说明。用户要求直接替换图内文字时再做可核对的文字替换，不重画或改变数据。
- 裁图逐幅核对真实边界与全部面板。图可能从页面中部开始；不能沿用上一幅的坐标。图和完整图注尽量同页，长图适配旁注或独立图页；长标签释义可放文末。正文图应在参考文献之前排完。
- 从首轮按中文长度自然分页，优先让相邻正文和图注利用图页余量。逐页回看半空页、正文栏跳接和分节前的空白，调整浮动图、通栏图注或附录衔接，保持图表标记与字体可读。
- 保留英文参考文献及原编号，中文评注单独排。引文链接指向对应条目；不同期刊可分别使用作者—年份、上标数字或括号数字，不能统一强改。避免单条书目尾部跨栏成为孤行，结束页适当平衡双栏。

## 下载信息与局部删改

默认排除个人下载来源、机构/IP/下载日期等旁栏标记；保留作者单位、科学坐标轴、版权许可及正常刊头页脚。不要用“像 IP 的数字”作为删除科学内容的规则。

需要真正清理时，**遮白或只改 CropBox 不等于移除**：标记可能仍在嵌套 Form XObject、注释或隐藏文本中。先定位实际承载对象；只有确认该对象仅包含下载标记时才删除其调用及资源，否则采用范围精确的文本/对象处理。原输入保留不变。对最终 PDF 和复用素材检查可见页面、提取文本及嵌套资源，分发包不夹带带标记的原始抽取文件。

“只移掉引用框，其他保留”是局部编辑要求：针对框本身，不把页眉、刊标、正文引用或页脚一起删除。修改区域之外可做像素对比或内容指纹检查；不能把某篇 Immunity 的裁区数值套到另一篇。

## 文末必须有可追溯的原文信息

新建全文译稿、完整重排或用户明确要求补出处时，在正文、书目、声明、标签释义和必要译注之后，以独立“原文信息”结束。按原文件列出：作者、英文原题、期刊、年份、卷期、页码或文章号、DOI；有明确依据时列在线日期和刊期。缺项不编造；版本信息冲突则明确来源版本。只放 DOI 或只在首页列出处，不算完成此项。仅删框等局部修订不因这一默认要求而扩大范围。

## 验收与交付

- **固定任务文件夹规则。** 默认使用 `output/pdf/{期刊标识}-{简短主题}-{原文年份}-zh/`，全部小写并用连字符连接；例如 `nature-hca-2025-zh`。主题可用易识别的英文词或通用缩写。同篇修订复用原目录，交付文件仍按下述完整英文原题命名。用户指定目录及现有工程优先，不批量移动历史文件；细节见[命名规范](references/output-naming.md)。
- **保留完整原题命名。** 最终文件名保留完整英文原题，包括副标题、大小写、词序和正常空格；不翻译为中文、不缩写。输入文件名已准确包含期刊、年份和完整原题时，保留其主名并加 `_zh`；否则使用 `{期刊标识} {原文年份} {完整英文原题}_zh`。PDF 为 `{主名}.pdf`，可编辑源包为 `{主名}_source.zip`；用户指定 `_cn` 或其他名称时照办。交付前读取 [输出文件命名规范](references/output-naming.md)，处理必要的文件系统字符替换、缺项、修订版本与重名；可用 [output_names.py](scripts/output_names.py) 生成并检查名称。局部修订沿用已有主名，不为新默认规则批量重命名历史文件。
- 对照内容清单确认无漏段、重段、截断图注、丢失表格或声明。换版和局部修订检查原译文未被意外改变。
- 编译并渲染所有页面，检查缺字、越界、重叠、空白栏、字体、图像清晰度、章节衔接及最后的原文信息。使用当前环境的 PDF 工具/技能完成渲染检查；自动文字检查不能替代视觉检查。
- 可运行 [audit_pdf.py](scripts/audit_pdf.py) 检查明确的下载词条、内部链接、预期引文目标数量及编译日志。先读 `--help`；该脚本只读 PDF，不负责删除，也不能证明未知水印或图内文字全部无误。
- 默认交付最终 PDF 与可编辑源文件包，核对两者主名、修订号及内容对应；模板名和 `main.pdf` 等编译名仅用于构建，不直接作为默认交付名。源包用明确文件清单，只收正文数据、书目、TeX、干净素材和复现所需脚本/检查记录，排除原始全文、下载信息、旧版本、临时抽取与机器专属路径。
- 回复说明产物、版式和有意义的范围限制。不要把样板 PDF 当作已完成的真实论文，也不要把本技能描述成期刊官方授权产品。

仅供学术交流、出版物版权归原作者及出版商所有。
