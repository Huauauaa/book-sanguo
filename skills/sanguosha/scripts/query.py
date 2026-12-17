#!/usr/bin/env python3
"""Query bundled Sanguosha hero and skin data using only the standard library."""
import argparse
import json
import sys
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
HEROES = DATA / "characters.json"
SKINS = DATA / "metadata.json"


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


def cmd_stats(heroes, skins, hero_meta, skin_meta):
    print(f"武将: {len(heroes)} 条")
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


def cmd_self_test(heroes, skins):
    assert heroes, "characters.json 无数据"
    assert skins, "metadata.json 无数据"
    guanyu = next((h for h in heroes if h.get("姓名") == "关羽"), None)
    assert guanyu and "武圣" in str(guanyu.get("版本", {})), "关羽技能数据缺失"
    for skin in skins[:50]:
        assert skin.get("皮肤名") and skin.get("武将名"), "皮肤条目缺少基本字段"
        assert isinstance(skin.get("皮肤台词", {}), dict), "皮肤台词格式异常"
    print("ok")


def main():
    p = argparse.ArgumentParser(description="三国杀武将技能与皮肤台词离线查询")
    p.add_argument("--general", help="武将名，逗号分隔；可查技能与台词")
    p.add_argument("--version", help="限定版本：经典/界限突破/国战")
    p.add_argument("--skill", help="按技能名反查武将")
    p.add_argument("--skin", help="按皮肤名查故事与台词")
    p.add_argument("--quote", help="按台词片段反查皮肤")
    p.add_argument("--faction", help="按势力筛选武将")
    p.add_argument("--pack", help="按武将包筛选武将")
    p.add_argument("--stats", action="store_true", help="显示数据统计")
    p.add_argument("--self-test", action="store_true", help="数据完整性自检")
    p.add_argument("--limit", type=int, default=20, help="最多显示条数，默认 20")
    p.add_argument("--verbose", action="store_true", help="皮肤条目显示收藏册与获取方式")
    args = p.parse_args()

    heroes, hero_meta = load(HEROES)
    skins, skin_meta = load(SKINS)

    if args.self_test:
        cmd_self_test(heroes, skins)
    elif args.stats:
        cmd_stats(heroes, skins, hero_meta, skin_meta)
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
