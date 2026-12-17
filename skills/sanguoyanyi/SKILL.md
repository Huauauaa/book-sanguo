---
name: sanguoyanyi
description: "《三国演义》一百二十回的结构化分析知识库。当用户讨论演义/小说情节、回目、谋略与联盟、人物叙事、名分合法性、计策与人才、或明确要求按演义口径分析三国时使用；与正史技能 `sanguozhi` 分工，不把演义情节当史实。"
agent_created: true
---

<!-- argument-hint: [topic, strategy, character, or chapter number] -->

# 三国演义
**Author**: 罗贯中（题署） | **Source**: 三国演义.epub | **Chapters**: 120 | **Generated**: 2026-11-24

## How to Use This Skill
- **无参数** — 加载核心框架作为谋略与组织分析工具箱
- **带主题** — 问“联盟”“火攻”“择主”“空城计”，我读取相关章节
- **带回目** — 问 `ch38` 或 `第38回`，加载该回文件
- **完整目录** — 见 [chapter-index.md](chapter-index.md)
- **逐字核对** — 涉及精确计数、原文措辞、人物出身等章节摘要未收录的细节时，grep 下方 `corpus.txt`，不要凭记忆作答
- **正史口径** — 用户问史实真伪、卷次、陈寿评曰或裴注时，交由 `sanguozhi` 处理；用户要求两书对照时，先给演义叙事，再单列正史差异，不混写

章节摘要无法回答的细节再查 `corpus.txt`。

---

## Core Frameworks & Mental Models

### 1. 权威真空与乱世跃迁
中央权威崩坏时，边缘者用组织、叙事与战功取得第一桶合法性；宏观框架是“分久必合，合久必分”。先问旧秩序是否失效、谁在填补真空。(ch1, ch120)

### 2. 名正言顺
行动前先建名分：矫诏、拥立、正统血统、禅让脚本。名分降低盟友参与风险与对手聚合能力，但不等于实权到位。(ch3, ch5, ch80, ch119)

### 3. 联盟分层
宽联盟可快速壮势，但须保留组织、指挥、宣传中至少两条独立线。关东联军是“宽而弱”反例；联吴抗曹是共同目标+独立能力的范例。(ch5, ch44, ch54, ch75)

### 4. 弱势破局
示弱诱敌、奇兵、火攻/水淹、地形、空城信号，都是用结构和节奏抵消数量差。条件不具备时不可复制。(ch1, ch48-50, ch74, ch95)

### 5. 计策工程
连环计用连续承诺锁定目标；反间计放大对方内部裂缝；内应是高杠杆也是高反噬资源。超过三环即视为脆弱，需审计每环的识破风险。(ch8, ch9, ch17, ch47)

### 6. 人才与知遇
桃园契约用誓约建立高信任核心；三顾茅庐是主动降姿态换关键人才；择主先问平台能否定价，再问能力。谋士多而决者寡是常见组织病。(ch1, ch21, ch37-38, ch84)

### 7. 供给与根据地
屯田、荆州/益州、天府之国，把地理与生产转为行动自由。后勤线过长时自给优先于扩张；根据地也带来扩张上限。(ch60, ch65, ch115)

### 8. 守正出奇与风险控制
基本盘靠纪律，突破靠边缘非常规试探。风险来自情绪失控、名望透支、胜利叙事；不可逆决定必须延迟并复核。(ch2, ch74-76, ch81)

### 9. 终局逻辑
对方失去抵抗理由时，给体面比杀伤有效；对方士气崩溃时，连续推进比休整更有效。三分归一是名分、人才、供给、联盟与时机的结构收敛。(ch87, ch119, ch120)

---

## Chapter Index（分组）

| 组 | 回目范围 | 主题 | 入口 |
|---|---|---|---|
| 1 | ch001–ch010 | 黄巾、董卓与群雄起事 | [ch001](chapters/ch001-taoyuan-jieyi.md) |
| 2 | ch011–ch020 | 徐州争夺、吕布与袁术 | [ch011](chapters/ch011-xuzhou-zhiqiu.md) |
| 3 | ch021–ch030 | 曹操崛起、官渡前夜 | [ch021](chapters/ch021-zhuijiu-lunyingxiong.md) |
| 4 | ch031–ch040 | 荆州、袁氏、三顾茅庐 | [ch031](chapters/ch031-cangting-benchu-jingzhou-liubiao.md) |
| 5 | ch041–ch050 | 长坂、赤壁联盟与火攻 | [ch041](chapters/ch041-xuande-xie-min-dujiang-zhaoyun-jiuzhu.md) |
| 6 | ch051–ch060 | 赤壁余波与西取益州 | [ch051](chapters/ch051-caoren-dazhan-dongwu-kongming-yiqi-zhouyu.md) |
| 7 | ch061–ch070 | 入川、汉中争夺 | [ch061](chapters/ch061-zhaoyun-jiejiang-dou-adu.md) |
| 8 | ch071–ch080 | 汉中王、关羽败亡、曹魏代汉 | [ch071](chapters/ch071-zhan-duishan-huangzhong-yidailao-ju-hanshui-zhaoyun-guashengzhong.md) |
| 9 | ch081–ch090 | 夷陵、托孤与南征 | [ch081](chapters/ch081-ji-chou-chou-zhangfei-yuhai-xue-dihen-xianzhu-xingbing.md) |
| 10 | ch091–ch100 | 北伐与司马懿对峙 | [ch091](chapters/ch091-li-shui-ban-shi-chu-shi-biao.md) |
| 11 | ch101–ch110 | 陇西与五丈原前后 | [ch101](chapters/ch101-zhuangshen-longshang-zhanghe-zhongji.md) |
| 12 | ch111–ch120 | 姜维续战与三分归一 | [ch111](chapters/ch111-dengai-zhibai-jiangwei-zhugedan-yitao.md) |

## Topic Index
- **乱世跃迁 / 名分** → ch1, ch3, ch80, ch119-120
- **联盟 / 统一战线** → ch5, ch44, ch54, ch75
- **示弱诱敌 / 奇兵 / 空城** → ch1, ch39, ch70, ch95
- **火攻 / 水淹 / 环境武器** → ch40, ch49-50, ch74
- **连环计 / 反间 / 内应** → ch8, ch9, ch17, ch47, ch94
- **择主 / 知遇 / 人才** → ch21, ch35-38, ch53, ch91
- **情绪 / 名望 / 风险控制** → ch2, ch74-76, ch81
- **屯田 / 根据地** → ch60, ch65, ch115
- **攻心 / 终局** → ch87, ch119-120
- **司马氏 / 权力过渡** → ch94, ch107, ch119

## Supporting Files
- [chapter-index.md](chapter-index.md) — 120 回完整索引
- [glossary.md](glossary.md) — 关键术语与人物
- [patterns.md](patterns.md) — 可迁移的谋略模式
- [cheatsheet.md](cheatsheet.md) — 决策规则、权衡与识别信号
- [corpus.txt](corpus.txt) — 全书纯文本（约 81 万字符 / 46,929 行，2.2 MB），随技能自带，用于逐字核对与 grep 检索；章节摘要未收录的细节（精确计数、出身、原话）查此文件，无需重新提取。

检索提示：目录区约在第 59–892 行，正文从约第 1208 行起；回目标题形如 `第一回 …` 重复出现两次（目录 + 正文），用行号区间或 `grep -n` 定位，勿只读首个匹配。后世概括词可能不在原文中（如「空城计」零命中，原著作「武侯弹琴退仲达」），此时改用人物名、回目关键词或动作描写检索。原书 101 张插图未被提取，文本中不含图像信息。

---

## Scope & Limits
内容是基于 120 回的结构化提炼，不是原文复制。源文件含 101 张插图未读取；若插图承载关键线索请说明。用于谋略分析、人物决策学习与概念检索，不替代原著与历史背景阅读。
