# book-sanguo · 三国技能集

一次安装，获得五个相互独立的 WorkBuddy 技能：`sanguo`（统一入口）、`sanguoyanyi`（《三国演义》）、`sanguozhi`（《三国志》）、`sanguosha`（《三国杀》武将与皮肤资料）、`houhanshu`（《后汉书》东汉史）。采用「一个路由入口 + 多个专项技能」的多技能布局，安装后各技能可单独调用、单独卸载。

## 包含的五个技能

| 技能 | 职责 | 触发示例 |
|---|---|---|
| `sanguo` | 统一入口：判定演义/正史口径，路由到专项，比较时分栏标注来源；仅专项不可用时兜底 | 「三国里曹操是个什么样的人」「演义和正史的赤壁有什么不同」 |
| `sanguoyanyi` | 《三国演义》一百二十回的结构化分析：谋略、联盟、名分、人才、回目与人物叙事 | 「第38回」「@skill:sanguoyanyi 联盟」「空城计」 |
| `sanguozhi` | 《三国志》六十五卷的结构化分析：陈寿评曰、裴注四法、治国用兵与史实人物 | 「@skill:sanguozhi ch35」「诸葛亮 正史」「九品中正」 |
| `sanguosha` | 《三国杀》武将与皮肤资料：官网OL 技能/生平/特点/默认皮肤图、bwiki 多版本技能、台词与皮肤文本 | 「@skill:sanguosha 关羽」「武圣」「惊鸿倩影 曹金玉 台词」 |
| `houhanshu` | 《后汉书》结构化知识库：范晔纪传与司马彪志的卷目、论曰/赞曰品评、东汉制度与人物、OCR 全文检索 | 「@skill:houhanshu 光武帝」「党锢之祸」「《后汉书》卷几」 |

路由原则：用户明确说「演义/回目」时走 `sanguoyanyi`，明确说「正史/卷次/陈寿/裴注」时走 `sanguozhi`，提到「三国杀/武将技能/皮肤/台词/国战」时走 `sanguosha`，提到「后汉书/范晔/东汉/光武/党锢」时走 `houhanshu`；未指定来源且仅问人物事件时，演义与正史两库并列，不把小说情节或游戏设定写成史实。东汉末与三国初人物交叠时，《后汉书》与《三国志》并列并逐条标注书名。

## 安装

环境要求：Python 3.8+ 与 Git；无第三方依赖。

克隆本仓库后运行构建脚本，脚本会把五个技能组装到 `~/.workbuddy/skills/`：

```bash
# SSH（推荐）
git clone git@github.com:Huauauaa/book-sanguo.git ~/.workbuddy/skills/book-sanguo
# 或 HTTPS
git clone https://github.com/Huauauaa/book-sanguo.git ~/.workbuddy/skills/book-sanguo
python3 ~/.workbuddy/skills/book-sanguo/scripts/build_skills.py
```

试装到自定义目录，或只校验安装结果：

```bash
python3 scripts/build_skills.py --target /tmp/book-sanguo-skills-test
python3 scripts/build_skills.py --check
```

校验覆盖：技能名与 frontmatter 一致、必需文件齐全、章节数（120 / 65 / 120）正确、`corpus.txt` 的 SHA-256 匹配（防止大文件下载截断），以及 `sanguosha` 数据的 `query.py --self-test`。脚本本身仅使用 Python 标准库；`sanguosha` 的数据与 `houhanshu` 的语料均随仓库附带，安装与查询都不需要第三方依赖，也不需要联网或 OCR 环境。

更新时拉取仓库后重跑构建脚本即可：

```bash
git -C ~/.workbuddy/skills/book-sanguo pull
python3 ~/.workbuddy/skills/book-sanguo/scripts/build_skills.py
```

### 安装后验证

```bash
python3 ~/.workbuddy/skills/book-sanguo/scripts/build_skills.py --check
python3 ~/.workbuddy/skills/sanguosha/scripts/query.py --official 关羽
ls ~/.workbuddy/skills/sanguo/SKILL.md ~/.workbuddy/skills/sanguoyanyi/SKILL.md ~/.workbuddy/skills/sanguozhi/SKILL.md ~/.workbuddy/skills/sanguosha/SKILL.md ~/.workbuddy/skills/houhanshu/SKILL.md
```

若已打开的会话中未出现这五个技能，重启会话后再试：技能发现基于目录扫描，安装不会热更新到当前会话。

## 使用

- 泛化提问：「三国里谁最会用人？」→ `sanguo` 判断口径并分栏调用两个专项。
- 明确演义：「第38回讲什么」「三顾茅庐体现什么谋略」→ `sanguoyanyi`。
- 明确正史：「诸葛亮在《三国志》里怎么评价」「裴松之注有哪些方法」→ `sanguozhi`。
- 按编号检索：`ch38` 在演义技能中指第 38 回，在正史技能中指第 38 卷；不确定时由 `sanguo` 区分或并列给出。
- 三国杀：「关羽的技能是什么」「官网关羽的资料」「给我关羽的武将图」「惊鸿倩影曹金玉的台词」「哪些武将有武圣」→ `sanguosha`（游戏设定，不作史实回答）。官网 OL 资料用 `--official`，默认皮肤图片用 `--image`，与 WIKI 校对用 `--compare`。
- 东汉史：「光武帝怎么度田」「党锢之祸的来龙去脉」「《后汉书》论曰怎么评价」「ch35 是哪一卷」→ `houhanshu`；原文逐字检索用其自带的 `corpus.txt`（该语料由扫描件 OCR 生成，精确引文须核对点校本）。

## 结构

```
.
├── README.md
├── docs/
│   ├── book-sanguoyanyi-README.md   上游 README 归档（原仓库已删除）
│   └── book-sanguozhi-README.md     上游 README 归档（原仓库已删除）
├── scripts/
│   └── build_skills.py         组装、安装与校验五个独立 skill
└── skills/
    ├── sanguo/SKILL.md          路由入口
    ├── sanguoyanyi/
    │   ├── SKILL.md             核心框架 + 分组目录 + 主题索引
    │   ├── chapter-index.md     120 回完整索引
    │   ├── chapters/            ch001–ch120 逐回分析
    │   ├── glossary.md          关键术语与人物
    │   ├── patterns.md          可迁移的谋略与组织模式
    │   ├── cheatsheet.md        决策规则与识别信号
    │   └── corpus.txt           全书纯文本，用于逐字核对与 grep
    ├── sanguozhi/
    │   ├── SKILL.md             核心框架 + 65 卷目录 + 主题索引
    │   ├── chapters/            ch01–ch65 逐卷分析
    │   ├── glossary.md          人物、制度与事件
    │   ├── patterns.md          治理、用兵、用人模式
    │   ├── cheatsheet.md        决策规则与速查卡
    │   └── corpus.txt           65 卷全文，保留裴注标记
    └── sanguosha/
        ├── SKILL.md             三国杀武将与皮肤资料入口
        ├── data/
        │   ├── official.json    官网三国杀OL：707 位武将技能、生平、特点
        │   ├── characters.json  bwiki：671 位武将多版本技能、台词与战功
        │   └── metadata.json    bwiki：1992 条皮肤故事、台词、品质与获取方式
        ├── assets/heroes/       707 张默认皮肤图（{gid}.webp，750×950）
        ├── references/
        │   ├── schema.md        数据字段口径
        │   └── official-check.md 官网抓取与校对报告
        └── scripts/query.py     官网/WIKI/图片/校对/皮肤检索（仅标准库）
    └── houhanshu/
        ├── SKILL.md             核心框架 + 120 卷目录 + 主题索引
        ├── chapter-index.md     120 卷完整目录（卷次 → 卷名 → ch）
        ├── chapters/            ch001–ch120 逐卷导读与原典摘录
        ├── glossary.md          东汉人物、制度、事件与书目
        ├── patterns.md          范晔品评、政治周期与类传模式
        ├── cheatsheet.md        卷次定位与判断规则速查
        ├── references/
        │   └── ocr-notes.md     OCR 提取方法与语料局限
        └── corpus.txt           120 卷 OCR 全文（177 万字，含李贤注）
```

`skills/` 是唯一数据源；构建脚本只做整目录复制，安装后的五个技能互不依赖。

## 设计说明与常见问题

- **为什么是五个平级目录**：WorkBuddy 按目录发现 `SKILL.md`。只有生成五个独立技能目录，才能实现分别触发、分别卸载；仓库根目录本身不放 `SKILL.md`，它只是技能集的分发载体。
- **入口与专项的边界**：`sanguo` 只保留路由和口径约束，不复制四个专项的框架与数据；四个专项各自携带全部资料，不引用彼此的安装路径，因此移动或单独卸载其中一个不会让另一个失效。
- **重复安装是安全的**：构建脚本做幂等的整目录复制，只覆盖 `sanguo`、`sanguoyanyi`、`sanguozhi`、`sanguosha`、`houhanshu` 五个目录，不会删除目标位置的其他技能。
- **`ch38` 为何有两种含义**：在 `sanguoyanyi` 中指第 38 回，在 `sanguozhi` 中指第 38 卷。未指定来源时由 `sanguo` 判断或并列给出，不要默认其一。
- **`corpus.txt` 的用途**：用于逐字核对与 grep 检索；章节文件是分析摘要，不能替代原文。演义与正史两库均随技能自带语料，检索过程不需要联网。
- **`sanguosha` 的数据边界**：官网 OL 资料（技能、生平、特点、定位、体力、品质）与每位武将默认皮肤图 1 张；bwiki 多版本技能、台词与皮肤文本。不含其它皮肤图片、GIF 或音频；三国杀设定属于游戏，不按史实或演义口径解释。
- **`houhanshu` 的语料边界**：`corpus.txt` 由扫描件 OCR 生成（2572 页、120 卷、约 177 万字），存在识别噪声，用于检索定位而非精确引用；不含原始 PDF 图片与点校本内容。东汉末交叠人物（董卓、袁绍、荀彧等）与 `sanguozhi` 并见，须分栏标注书名。
- **如何卸载或恢复**：删除 `~/.workbuddy/skills/<技能名>` 即卸载单个技能；需要恢复时重跑构建脚本。

## 来源与边界

- `sanguoyanyi` 整理自原 `book-sanguoyanyi` 仓库（基于《三国演义》120 回，book-to-skill 生成）。该上游仓库已删除，其 README 归档于 [docs/book-sanguoyanyi-README.md](docs/book-sanguoyanyi-README.md)；章节文件是结构化分析摘要，不是原文，逐字核对使用随技能附带的 `corpus.txt`。
- `sanguozhi` 整理自原 `book-sanguozhi` 仓库（陈寿撰、裴松之注，65 卷）。该上游仓库已删除，其 README 归档于 [docs/book-sanguozhi-README.md](docs/book-sanguozhi-README.md)；原文检索使用 `corpus.txt`，引用精确文句时优先核对权威标点本。
- `sanguosha` 的官网资料由 [sanguosha.com/hero](https://www.sanguosha.com/hero) 抓取（707 位武将，2026-12-17），含每位武将 1 张默认皮肤图（原图 750×950 PNG 压缩为 WebP），用于官网 OL 口径校对；bwiki 的 `characters.json` 与 `metadata.json` 由 [sgs_bwiki_heros](https://github.com/5244DragonLin/sgs_bwiki_heros) 与 [sgs_bwiki_skins](https://github.com/5244DragonLin/sgs_bwiki_skins) 从 bilibili 三国杀 WIKI 生成。两个数据源存在版本口径差异，校对结果见 `skills/sanguosha/references/official-check.md`，可离线查询。
- `houhanshu` 由本地 PDF《后汉书》（中华书局简体字本，2572 页扫描件）经 book-to-skill 流程转换：macOS Vision 中文 OCR 提取全文，按页眉锚点切分 120 卷，生成章节导读、术语、模式与速查卡。范晔原书属公有领域；OCR 语料有识别噪声，提取方法与局限见 `skills/houhanshu/references/ocr-notes.md`。
- 两个典籍上游仓库删除后，本仓库是上述技能内容的唯一分发源；安装、更新与问题反馈均以此处为准。
- 外部站点中仍指向旧仓库的链接（例如 `book-skills` 门户的三国演义书目）需在该站点单独更新，本仓库无法自动修正。
- 多技能布局与构建方式参考 [henan-skill](https://github.com/Huauauaa/henan-skill)。
- 两部原典属于公有领域；章节分析文件是本技能集的原创结构化摘要，引用现代整理本或点校本时请尊重其版权。三国杀技能、台词、皮肤资料与武将图片版权归原权利方所有，仅用于查询、学习与研究；官网资料以抓取日页面为准，bwiki 数据为玩家社区整理，均可能与游戏当前版本存在差异。
- 本技能集是分析与检索工具，不替代原著与专业历史研究；游戏设定、影视剧、戏曲和网络段子不作史实回答，回答时须明确标注。
