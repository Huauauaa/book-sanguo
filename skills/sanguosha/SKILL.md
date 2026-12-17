---
name: sanguosha
description: "《三国杀》武将技能、官网资料与皮肤台词知识库。当用户询问三国杀武将技能效果、官网三国杀OL资料（生平/特点/定位/体力/品质）、版本差异（经典/界限突破/国战）、武将台词、皮肤故事、皮肤台词、皮肤品质/画师/上线时间/获取方式，或要求按技能、台词、势力、武将包检索、展示武将默认皮肤图片、用官网校对资料时使用；与三国历史/演义技能 sanguozhi、sanguoyanyi 分工，游戏设定不按史实回答。"
agent_created: true
---

# sanguosha · 三国杀武将与皮肤资料库

本技能提供《三国杀》武将技能、官网资料、武将台词、皮肤文本与默认皮肤图片的离线检索。数据分三层：

- **官网三国杀OL**（`data/official.json`，707 位武将）：官网 <https://www.sanguosha.com/hero> 的武将资料，含势力、武将包、品质、体力、定位、技能、武将生平、武将特点与默认皮肤图片。问「官网/OL/当前官方技能」时以此为准。
- **bwiki 武将**（`data/characters.json`，671 位）：含经典/界限突破/国战等多版本技能、武将台词、战功与珠联璧合等扩展信息。
- **bwiki 皮肤**（`data/metadata.json`，1992 条）：皮肤故事、皮肤台词、品质、画师、上线时间与获取方式。

两个来源存在版本口径差异（详见 `references/official-check.md`），回答时须标明来源；不把官网 OL 技能与 bwiki 多版本技能混写。只提供每位武将**默认皮肤**的一张图片（`assets/heroes/{gid}.webp`），不含其它皮肤图片、动态图或音频。

## 使用方式

- **问官网/OL 资料**：「关羽在官网的技能是什么」「曹植的武将生平、定位和体力」→ `scripts/query.py --official 关羽`，读取 `data/official.json`，给出官网 OL 原文。
- **看默认皮肤图片**：「给我关羽的武将图」「刘备默认皮肤图片路径」→ `scripts/query.py --image 关羽`，返回本地图片绝对路径并用图片查看/展示。
- **校对两套资料**：「官网和 WIKI 的曹植技能一样吗」「校对一下关羽」→ `scripts/query.py --compare 曹植`，列出收录情况、势力、技能名与描述是否一致。
- **问多版本技能与台词**：「关羽经典版和界限突破技能」「曹操的武将台词」→ `scripts/query.py --general 关羽`，读取 `data/characters.json`。
- **问皮肤**：「惊鸿倩影曹金玉的台词」「某皮肤的故事是什么」→ `scripts/query.py --skin 惊鸿倩影 --general 曹金玉`，读取 `data/metadata.json`。
- **按技能反查**：「哪些武将有武圣」→ `scripts/query.py --skill 武圣`。
- **按台词反查**：「哪句台词是‘看尔乃插标卖首’」→ `scripts/query.py --quote 看尔乃插标卖首`。
- **按势力/武将包筛选**：`--faction 蜀`、`--pack 标准`（bwiki 数据）。
- **统计概览**：`--stats`，查看官网、bwiki 与图片数量。

## 检索脚本

脚本仅使用 Python 标准库，数据量大时优先用它而不是整文件读入上下文：

```bash
python3 scripts/query.py --official 关羽                  # 官网OL：技能、生平、特点、定位、图片、页面
python3 scripts/query.py --image 关羽                     # 默认皮肤图片本地路径
python3 scripts/query.py --compare 曹植                   # 官网OL 与 bwiki 校对
python3 scripts/query.py --general 关羽                   # bwiki：多版本技能 + 台词
python3 scripts/query.py --general 关羽 --version 经典     # 只看指定版本
python3 scripts/query.py --skill 武圣                      # 按技能名反查武将
python3 scripts/query.py --skin 惊鸿倩影 --general 曹金玉  # 按皮肤名 + 武将查台词与故事
python3 scripts/query.py --quote 看尔乃插标卖首            # 按台词片段反查武将/皮肤
python3 scripts/query.py --faction 蜀 --limit 10           # 按势力列武将
python3 scripts/query.py --pack 标准 --limit 10            # 按武将包筛选
python3 scripts/query.py --stats                           # 数据统计
python3 scripts/query.py --self-test                       # 数据与图片完整性自检
```

脚本输出的是原始资料，回答时仍需组织：官网资料保留原文措辞；bwiki 多版本技能分版本列示，台词按「技能名/阵亡」标注，不把不同皮肤、来源或版本的台词混在一起。

## 数据文件

- `data/official.json`：官网三国杀OL 武将，`{meta, data}`，`data` 共 707 条。字段见 [references/schema.md](references/schema.md)：`gid`、`姓名`、`势力`、`武将包`、`品质`、`体力`、`定位`、`技能`、`武将生平`、`武将特点`、`默认皮肤图`（本地相对路径）、`官方原图`、`官方页面`。
- `assets/heroes/{gid}.webp`：官网默认皮肤图片，750×950，与 `official.json` 的 `gid` 一一对应；共 707 张。
- `data/characters.json`：bwiki 武将，`data` 为数组。技能位于 `版本.{经典|界限突破|国战}.技能`，台词位于同层的 `武将台词`。
- `data/metadata.json`：bwiki 皮肤，`data` 为数组。皮肤故事在 `皮肤故事`，皮肤台词在 `皮肤台词`（技能名 → 台词数组）。
- `references/schema.md`：字段字典、版本口径与常见陷阱。
- `references/official-check.md`：官网抓取口径、与 bwiki 的校对结果、已知数据异常与处理方式。

## 与其他技能的关系

- 三国杀是桌面/电子游戏，人物技能与台词属于游戏设定，**不是史实**。
- 用户问历史人物评价、事件真伪时走 `sanguozhi`；问演义情节时走 `sanguoyanyi`；问三国杀技能或台词时走本技能。
- 用户未明确来源但提到「技能」「阵亡」「皮肤」「武将包」「国战」等游戏术语时，优先按本技能口径处理，并在回答中说明是游戏设定。

## 边界与注意事项

- **来源优先级**：用户问「官网」「OL」「现在/官方技能」→ 用 `data/official.json`；问「台词」「皮肤」「界限突破/国战/多版本」→ 用 bwiki 数据；两者冲突时明确标注来源差异，不混写。`--compare` 可现场比对。
- 官网数据原样抓取自 <https://www.sanguosha.com/hero>（三国杀OL），抓取时间 2026-12-17。原始页面自身的异常（如 639 秦朗技能栏仅显示占位「技能」且无描述、657 阮慧「武将特点」为空、117 位武将无定位标签）按原样保留，见 `references/official-check.md`。
- bwiki 数据为玩家社区整理，与官网 OL 存在版本/服务器口径差异（技能文案、武将收录范围不同）；不要直接把 bwiki 技能当作官网 OL 口径，也不要用官网数据覆盖 bwiki 的多版本与台词。
- 图片仅为 707 张默认皮肤（750×950 WebP）；59 条国战/晋势力条目复用对应基础武将原画（官网即如此指向）。不含其他皮肤图片、GIF 或 MP3；bwiki 的 `语音地址` 若存在于元数据中仅为原始链接，不代表本技能可播放。
- 技能、台词、生平与图片版权归原权利方所有，仅用于查询、学习与研究。
