#!/usr/bin/env python3
"""Query bundled Sanguosha hero and skin data using only the standard library."""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
HEROES = DATA / "characters.json"
SKINS = DATA / "metadata.json"
OFFICIAL = DATA / "official.json"
IMAGES = ROOT / "assets" / "heroes"


def load(path):
    if not path.is_file():
        raise SystemExit(f"missing data file: {path}")
    obj = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(obj, dict):
        return obj.get("data", []), obj.get("meta", {})
    return obj, {}


def hero_versions(hero, version=None):
    versions = hero.get("版本", {})
    if version:
        return {version: versions[version]} if version in versions else {}
    return versions


def print_hero(hero, version=None):
    print(f"\n【{hero.get('姓名', '?')}】"
          f"势力={hero.get('势力', '?')} 称号={hero.get('称号', '-')} "
          f"包={hero.get('武将包', '-')} 定位={'/'.join(hero.get('定位', []))}")
    alias = hero.get("别称")
    if alias:
        print(f"  别称: {alias}")
    for vname, vdata in hero_versions(hero, version).items():
        print(f"  [{vname}]")
        for skill in vdata.get("技能", []):
            print(f"    {skill.get('name', '?')}: {skill.get('description', '')}")
        quotes = vdata.get("武将台词", {})
        if quotes:
            print("    台词:")
            for name, lines in quotes.items():
                for line in lines:
                    print(f"      {name}: {line}")


def cmd_general(args, heroes, skins):
    needles = [n.strip() for n in args.general.split(",") if n.strip()]
    found = 0
    for needle in needles:
        matches = [h for h in heroes if h.get("姓名") == needle]
        if not matches:
            matches = [h for h in heroes if needle in h.get("姓名", "")
                       or needle in str(h.get("别称", ""))][:args.limit]
        if not matches:
            print(f"未找到武将: {needle}")
            continue
        for hero in matches:
            print_hero(hero, args.version)
            found += 1
    if found:
        print(f"\n共 {found} 位武将")


def cmd_skill(args, heroes, skins):
    needle = args.skill.strip()
    rows = []
    for hero in heroes:
        for vname, vdata in hero.get("版本", {}).items():
            for skill in vdata.get("技能", []):
                if needle in skill.get("name", ""):
                    rows.append((hero.get("姓名", "?"), vname, skill.get("name", "?"),
                                 skill.get("description", "")))
    for name, vname, skill, desc in rows[:args.limit]:
        print(f"{name} [{vname}] {skill}: {desc}")
    print(f"\n命中 {len(rows)} 条，显示 {min(len(rows), args.limit)} 条")


def cmd_skin(args, heroes, skins):
    needle = args.skin.strip()
    general = args.general.strip() if args.general else None
    rows = []
    for skin in skins:
        if needle and needle not in skin.get("皮肤名", ""):
            continue
        if general and general not in skin.get("武将名", ""):
            continue
        rows.append(skin)
    for skin in rows[:args.limit]:
        print(f"\n【{skin.get('皮肤名', '?')}·{skin.get('武将名', '?')}】"
              f"品质={skin.get('品质', '-')} 画师={skin.get('画师', '-')} "
              f"上线={skin.get('皮肤上线时间', '-')}")
        if skin.get("皮肤故事"):
            print(f"  故事: {skin['皮肤故事']}")
        for skill, lines in skin.get("皮肤台词", {}).items():
            for line in lines:
                print(f"  {skill}: {line}")
        if args.verbose:
            for key in ("收藏册", "静态获取方式", "动态获取方式"):
                if skin.get(key):
                    print(f"  {key}: {skin[key]}")
    print(f"\n命中 {len(rows)} 条，显示 {min(len(rows), args.limit)} 条")


def cmd_quote(args, heroes, skins):
    needle = args.quote.strip()
    rows = []
    for hero in heroes:
        for vname, vdata in hero.get("版本", {}).items():
            for skill, lines in vdata.get("武将台词", {}).items():
                for line in lines:
                    if needle in line:
                        rows.append(("武将", hero.get("姓名", "?"), vname, skill, line))
    for skin in skins:
        for skill, lines in skin.get("皮肤台词", {}).items():
            for line in lines:
                if needle in line:
                    rows.append(("皮肤", skin.get("武将名", "?"), skin.get("皮肤名", "?"), skill, line))
    for kind, name, context, skill, line in rows[:args.limit]:
        print(f"[{kind}] {name} / {context} / {skill}: {line}")
    print(f"\n命中 {len(rows)} 条，显示 {min(len(rows), args.limit)} 条")


def cmd_list(args, heroes, skins, field):
    field_key = {"faction": "势力", "pack": "武将包"}[field]
    needle = getattr(args, field).strip()
    rows = [h for h in heroes if needle in str(h.get(field_key, ""))]
    for hero in rows[:args.limit]:
        versions = "/".join(hero.get("版本", {}).keys())
        print(f"{hero.get('姓名', '?')} [{hero.get('势力', '?')}] "
              f"{hero.get('武将包', '-')} 版本={versions}")
    print(f"\n命中 {len(rows)} 位，显示 {min(len(rows), args.limit)} 位")


def cmd_stats(heroes, skins, hero_meta, skin_meta, official=None):
    official = official or []
    print(f"官网三国杀OL: {len(official)} 条")
    print("  数据来源: https://www.sanguosha.com/hero")
    print(f"  默认皮肤图: {sum(1 for h in official if (IMAGES / (str(h.get('gid')) + '.webp')).is_file())} 张 -> {IMAGES}")
    print(f"bwiki 武将: {len(heroes)} 条")
    print(f"  数据来源: {hero_meta.get('source', '-')}")
    print(f"  抓取时间: {hero_meta.get('crawl_time', '-')}")
    counts = {}
    for hero in heroes:
        counts[hero.get("势力", "未知")] = counts.get(hero.get("势力", "未知"), 0) + 1
    print("  势力分布: " + ", ".join(f"{k}={v}" for k, v in sorted(counts.items())))
    print(f"皮肤: {len(skins)} 条")
    print(f"  数据来源: {skin_meta.get('source', '-')}")
    print(f"  抓取时间: {skin_meta.get('crawl_time', '-')}")
    with_quotes = sum(1 for s in skins if s.get("皮肤台词"))
    print(f"  含台词: {with_quotes} 条")


def cmd_self_test(heroes, skins, official=None):
    assert heroes, "characters.json 无数据"
    assert skins, "metadata.json 无数据"
    guanyu = next((h for h in heroes if h.get("姓名") == "关羽"), None)
    assert guanyu and "武圣" in str(guanyu.get("版本", {})), "关羽技能数据缺失"
    for skin in skins[:50]:
        assert skin.get("皮肤名") and skin.get("武将名"), "皮肤条目缺少基本字段"
        assert isinstance(skin.get("皮肤台词", {}), dict), "皮肤台词格式异常"
    if official is not None:
        assert len(official) == 707, f"official.json 应为 707 条，实际 {len(official)}"
        assert len({h.get("gid") for h in official}) == 707, "official.json gid 重复"
        for h in official:
            assert h.get("姓名") and h.get("势力") and isinstance(h.get("技能"), list), "官网条目缺少基本字段"
            img = IMAGES / f"{h.get('gid')}.webp"
            assert img.is_file() and img.stat().st_size > 2000, f"缺少默认皮肤图: {img}"
        liubei = next(h for h in official if h["姓名"] == "刘备")
        assert any(s.get("name") == "仁德" and s.get("description") for s in liubei["技能"]), "官网刘备技能异常"
    print("ok")


def norm_text(text):
    import re
    text = re.sub(r"\s+", "", text or "")
    for old, new in (("♣️", "♣"), ("♠️", "♠"), ("♥️", "♥"), ("♦️", "♦")):
        text = text.replace(old, new)
    return re.sub(r"[，。；：、,.;:!?！？\-—()（）“”\"'【】\[\]•①②③]", "", text)


def match_official(official, needle):
    exact = [h for h in official if h.get("姓名") == needle]
    return exact or [h for h in official if needle in h.get("姓名", "")]


def print_official(hero):
    print(f"\n【{hero.get('姓名', '?')}】官网三国杀OL gid={hero.get('gid', '?')}")
    print(f"  势力={hero.get('势力', '?')} 武将包={hero.get('武将包', '-')} "
          f"品质={hero.get('品质', '-')} 体力={hero.get('体力', '-')} "
          f"定位={'/'.join(hero.get('定位', [])) or '-'}")
    print("  技能:")
    for skill in hero.get("技能", []):
        desc = str(skill.get("description", "")).replace("\n", " ")
        print(f"    {skill.get('name', '?')}: {desc}")
    if hero.get("武将生平"):
        print(f"  武将生平: {hero['武将生平']}")
    if hero.get("武将特点"):
        print(f"  武将特点: {hero['武将特点']}")
    print(f"  默认皮肤图: {IMAGES / (str(hero.get('gid', '?')) + '.webp')}")
    print(f"  官方页面: {hero.get('官方页面', '-')}")


def cmd_official(args, official):
    needles = [n.strip() for n in args.official.split(",") if n.strip()]
    found = 0
    for needle in needles:
        matches = match_official(official, needle)
        if not matches:
            print(f"官网未找到武将: {needle}")
            continue
        for hero in matches[:args.limit]:
            print_official(hero)
            found += 1
    if found:
        print(f"\n共 {found} 位武将")


def cmd_image(args, official):
    needles = [n.strip() for n in args.image.split(",") if n.strip()]
    for needle in needles:
        matches = match_official(official, needle)
        if not matches:
            print(f"未找到武将: {needle}")
            continue
        for hero in matches[:args.limit]:
            path = IMAGES / f"{hero.get('gid')}.webp"
            status = "" if path.is_file() else "（文件缺失）"
            print(f"{hero.get('姓名', '?')} -> {path}{status}")


def cmd_compare(args, heroes, official):
    for needle in [n.strip() for n in args.compare.split(",") if n.strip()]:
        off = match_official(official, needle)
        wiki = [h for h in heroes if h.get("姓名") == needle] or \
               [h for h in heroes if needle in h.get("姓名", "")][:1]
        off = off[0] if off else None
        wiki_h = wiki[0] if wiki else None
        if not off and not wiki_h:
            print(f"\n未找到武将: {needle}")
            continue
        name = (off or wiki_h).get("姓名", needle)
        print(f"\n【校对】{name}")
        if off and not wiki_h:
            print("  收录: 仅官网三国杀OL收录（bwiki 无同名条目）")
            print_official(off)
            continue
        if wiki_h and not off:
            print("  收录: 仅 bwiki 收录（官网OL 无同名条目）")
            continue
        print("  收录: 双方均有")
        print(f"  势力: 官网={off.get('势力', '-')} | WIKI={wiki_h.get('势力', '-')}")
        off_skills = [(s.get("name", "?"), s.get("description", "")) for s in off.get("技能", [])]
        versions = wiki_h.get("版本", {})
        # 优先比较经典版，否则比较第一个版本
        vname = "经典" if "经典" in versions else (next(iter(versions), ""))
        wiki_skills = [(s.get("name", "?"), s.get("description", "")) for s in versions.get(vname, {}).get("技能", [])]
        print(f"  WIKI比对版本: {vname or '-'}")
        print(f"  技能名: 官网={','.join(n for n, _ in off_skills) or '-'} | "
              f"WIKI={','.join(n for n, _ in wiki_skills) or '-'}")
        if [n for n, _ in off_skills] == [n for n, _ in wiki_skills]:
            same_desc = all(norm_text(od) == norm_text(wd) for (_, od), (_, wd) in zip(off_skills, wiki_skills))
            print("  技能描述: " + ("规范化后一致" if same_desc else "文案不同，OL口径以官网为准；多版本台词用 --general"))
        else:
            print("  技能构成不同（版本/模式口径差异），OL口径以官网为准；WIKI 独有技能与台词用 --general")


def main():
    p = argparse.ArgumentParser(description="三国杀武将技能、官网资料与皮肤台词离线查询")
    p.add_argument("--general", help="按 bwiki 数据查武将：多版本技能与台词，逗号分隔")
    p.add_argument("--official", help="按官网三国杀OL 资料查武将：技能、生平、特点、图片，逗号分隔")
    p.add_argument("--image", help="输出武将默认皮肤图片的本地路径，逗号分隔")
    p.add_argument("--compare", help="校对：对比官网OL与 bwiki 的同名武将资料")
    p.add_argument("--version", help="限定 bwiki 版本：经典/界限突破/国战")
    p.add_argument("--skill", help="按技能名反查武将（bwiki）")
    p.add_argument("--skin", help="按皮肤名查故事与台词")
    p.add_argument("--quote", help="按台词片段反查武将/皮肤（bwiki）")
    p.add_argument("--faction", help="按势力筛选武将（bwiki）")
    p.add_argument("--pack", help="按武将包筛选武将（bwiki）")
    p.add_argument("--stats", action="store_true", help="显示数据统计")
    p.add_argument("--self-test", action="store_true", help="数据完整性自检")
    p.add_argument("--limit", type=int, default=20, help="最多显示条数，默认 20")
    p.add_argument("--verbose", action="store_true", help="皮肤条目显示收藏册与获取方式")
    args = p.parse_args()

    heroes, hero_meta = load(HEROES)
    skins, skin_meta = load(SKINS)
    official, official_meta = load(OFFICIAL)

    if args.self_test:
        cmd_self_test(heroes, skins, official)
    elif args.stats:
        cmd_stats(heroes, skins, hero_meta, skin_meta, official)
    elif args.official:
        cmd_official(args, official)
    elif args.image:
        cmd_image(args, official)
    elif args.compare:
        cmd_compare(args, heroes, official)
    elif args.skin:
        cmd_skin(args, heroes, skins)
    elif args.general:
        cmd_general(args, heroes, skins)
    elif args.skill:
        cmd_skill(args, heroes, skins)
    elif args.quote:
        cmd_quote(args, heroes, skins)
    elif args.faction:
        cmd_list(args, heroes, skins, "faction")
    elif args.pack:
        cmd_list(args, heroes, skins, "pack")
    else:
        p.print_help()


if __name__ == "__main__":
    main()
