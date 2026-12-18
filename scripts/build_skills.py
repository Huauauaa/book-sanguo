#!/usr/bin/env python3
"""把本仓库的五个 skill 组装为独立目录并安装到 WorkBuddy skills 目录。

仓库内的 skills/ 是唯一数据源；每个安装后的技能目录自带全部资料，
互不依赖，可单独调用或卸载。用法：

    python3 scripts/build_skills.py                 # 安装到 ~/.workbuddy/skills
    python3 scripts/build_skills.py --target DIR    # 安装到指定目录（试装）
    python3 scripts/build_skills.py --check         # 仅校验安装结果，不写入
"""
import argparse
import hashlib
import re
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
DEFAULT_TARGET = Path.home() / ".workbuddy" / "skills"

MANIFEST = {
    "sanguo": {
        "required": [],
        "chapters": 0,
    },
    "sanguoyanyi": {
        "required": ["chapter-index.md", "glossary.md", "patterns.md",
                     "cheatsheet.md", "corpus.txt"],
        "chapters": 120,
        "corpus_sha256": "28724dbe39bfbcd4ac62c27ff6059e67c8be12ccfe009f126170dc7d10b0c139",
    },
    "sanguozhi": {
        "required": ["glossary.md", "patterns.md", "cheatsheet.md", "corpus.txt"],
        "chapters": 65,
        "corpus_sha256": "56b346a14a2ef5529abe26e5cea265350d6a0cc56a8b752f28cc557c9d8b67e0",
    },
    "sanguosha": {
        "required": ["data/official.json", "data/characters.json",
                     "data/metadata.json", "references/schema.md",
                     "references/official-check.md", "scripts/query.py"],
        "chapters": 0,
        "self_test": True,
    },
    "houhanshu": {
        "required": ["chapter-index.md", "glossary.md", "patterns.md",
                     "cheatsheet.md", "references/ocr-notes.md", "corpus.txt"],
        "chapters": 120,
        "corpus_sha256": "715dd23b348b575c13621b3d037751184e2eadcef7effd5023730de1015080f6",
    },
}


def sha256(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def assemble(skill, dest):
    """复制一个 skill 到 dest/<skill>，返回写入的文件数。"""
    src = SKILLS / skill
    if not (src / "SKILL.md").is_file():
        raise SystemExit(f"缺少 skill 定义：{src / 'SKILL.md'}")
    target = dest / skill
    shutil.copytree(src, target, dirs_exist_ok=True)
    return sum(1 for p in target.rglob("*") if p.is_file())


def check(dest):
    """校验 dest 下五个 skill 的元数据、章节索引与语料完整性。"""
    for skill, spec in MANIFEST.items():
        root = dest / skill
        skill_md = root / "SKILL.md"
        assert skill_md.is_file(), f"{skill}: SKILL.md 缺失"

        text = skill_md.read_text(encoding="utf-8")
        match = re.search(r"^name:\s*(\S+)", text, re.MULTILINE)
        assert match and match.group(1) == skill, (
            f"{skill}: frontmatter name 应为 {skill}，实际为 {match.group(1) if match else '缺失'}")
        assert "description:" in text, f"{skill}: description 缺失"

        for name in spec["required"]:
            assert (root / name).is_file(), f"{skill}: {name} 缺失"

        chapters = root / "chapters"
        if spec["chapters"]:
            assert chapters.is_dir(), f"{skill}: chapters/ 缺失"
            actual = sum(1 for p in chapters.glob("*.md"))
            assert actual == spec["chapters"], (
                f"{skill}: 章节数应为 {spec['chapters']}，实际为 {actual}")
        else:
            assert not chapters.exists(), f"{skill}: 路由技能不应带 chapters/"

        if "corpus_sha256" in spec:
            corpus = root / "corpus.txt"
            actual = sha256(corpus)
            assert actual == spec["corpus_sha256"], (
                f"{skill}: corpus.txt 校验失败，期望 {spec['corpus_sha256']}，实际 {actual}")

        if spec.get("self_test"):
            proc = subprocess.run(
                ["python3", str(root / "scripts" / "query.py"), "--self-test"],
                capture_output=True, text=True)
            assert proc.returncode == 0 and proc.stdout.strip() == "ok", (
                f"{skill}: query.py --self-test 失败：{proc.stdout}{proc.stderr}")

        print(f"ok  {skill}")


def main():
    p = argparse.ArgumentParser(description="组装并安装 book-sanguo 系列 skill")
    p.add_argument("--target", type=Path, default=DEFAULT_TARGET,
                   help=f"安装目标目录（默认 {DEFAULT_TARGET}）")
    p.add_argument("--check", action="store_true", help="仅校验，不安装")
    args = p.parse_args()

    if args.check:
        check(args.target)
        print("结构校验通过")
        return

    args.target.mkdir(parents=True, exist_ok=True)
    total = 0
    for skill in MANIFEST:
        n = assemble(skill, args.target)
        total += n
        print(f"installed {skill}: {n} files -> {args.target / skill}")
    check(args.target)
    print(f"done: {len(MANIFEST)} skills, {total} files")


if __name__ == "__main__":
    main()
