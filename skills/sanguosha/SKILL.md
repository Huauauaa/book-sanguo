---
name: sanguosha
description: "《三国杀》武将技能与皮肤台词知识库。当用户询问三国杀武将技能效果、版本差异（经典/界限突破/国战）、武将台词、皮肤故事、皮肤台词、皮肤品质/画师/上线时间/获取方式，或要求按技能、台词、势力、武将包检索时使用；与三国历史/演义技能 sanguozhi、sanguoyanyi 分工，游戏设定不按史实回答。"
agent_created: true
---

# sanguosha · 三国杀武将与皮肤资料库

本技能提供《三国杀》武将技能、武将台词与皮肤文本的离线检索。数据来自 bilibili 三国杀 WIKI 的结构化抓取结果，随技能自带；不提供皮肤图片或语音音频文件。

## 使用方式

- **问武将**：「关羽的技能是什么」「诸葛亮有哪些版本」→ 读取 `data/characters.json`，给出势力、称号、武将包、各版本技能与台词。
- **问皮肤**：「惊鸿倩影曹金玉的台词」「某皮肤的故事是什么」→ 读取 `data/metadata.json`，给出皮肤名、故事、台词、品质、画师、上线时间与获取方式。
- **按技能反查**：「哪些武将有武圣」→ 用 `scripts/query.py --skill 武圣`。
- **按台词反查**：「哪句台词是‘看尔乃插标卖首’」→ 用 `scripts/query.py --quote 看尔乃插标卖首`。
- **按势力/武将包筛选**：`--faction 蜀`、`--pack 标准`。
- **统计概览**：`--stats`，查看武将数、皮肤数、抓取时间。

## 检索脚本

脚本仅使用 Python 标准库，数据量大时优先用它而不是整文件读入上下文：

```bash
python3 scripts/query.py --general 关羽                 # 武将详情：技能 + 台词
python3 scripts/query.py --general 关羽 --version 经典   # 只看指定版本
python3 scripts/query.py --skill 武圣                    # 按技能名反查武将
python3 scripts/query.py --skin 惊鸿倩影 --general 曹金玉 # 按皮肤名 + 武将查台词与故事
python3 scripts/query.py --quote 看尔乃插标卖首           # 按台词片段反查皮肤
python3 scripts/query.py --faction 蜀 --limit 10         # 按势力列武将
python3 scripts/query.py --pack 标准 --limit 10          # 按武将包筛选
python3 scripts/query.py --stats                         # 数据统计
python3 scripts/query.py --self-test                     # 数据完整性自检
```

脚本输出的是原始资料，回答时仍需组织：技能描述保留原文措辞，版本差异分列；台词按「技能名/阵亡」标注，不把不同皮肤或版本的台词混在一起。

## 数据文件

- `data/characters.json`：`{meta, data}`，`data` 为武将数组。字段说明见 [references/schema.md](references/schema.md)。技能位于 `版本.{经典|界限突破|国战}.技能`，台词位于同层的 `武将台词`。
- `data/metadata.json`：`{meta, data}`，`data` 为皮肤数组。皮肤故事在 `皮肤故事`，皮肤台词在 `皮肤台词`（技能名 → 台词数组）。
- `references/schema.md`：字段字典、版本口径与常见陷阱。

## 与其他技能的关系

- 三国杀是桌面/电子游戏，人物技能与台词属于游戏设定，**不是史实**。
- 用户问历史人物评价、事件真伪时走 `sanguozhi`；问演义情节时走 `sanguoyanyi`；问三国杀技能或台词时走本技能。
- 用户未明确来源但提到「技能」「阵亡」「皮肤」「武将包」「国战」等游戏术语时，优先按本技能口径处理，并在回答中说明是游戏设定。

## 边界与注意事项

- 数据抓取自 bilibili 三国杀 WIKI，属玩家社区整理，可能与官方最新版本存在差异；冲突时提示用户以游戏内当前版本为准。
- WIKI 中「☆/★」标记的技能旧版已在抓取阶段去重，仅保留当前版；台词可能并入当前版。
- 皮肤只含文本资料，不含图片、动态图或音频文件；`语音地址` 等字段若存在于数据中仅为原始链接，不代表本技能可播放。
- 技能与台词文本仅用于查询、学习与研究，版权归原权利方所有。
