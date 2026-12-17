> Archived notice: This is the verbatim README copy from the upstream `book-sanguozhi` repository before its deletion, kept for provenance only. For installation and usage, refer to the root `README.md` of this repository; the install commands below point to the removed upstream repository and are no longer valid.

# book-sanguozhi

Agent skill generated from **《三国志》**(*Records of the Three Kingdoms*) by **陈寿** (233–297), with annotations by **裴松之** (372–451), using [book-to-skill](https://github.com/virgiliojr94/book-to-skill).

This skill turns the 65-volume classical history into a structured, on-demand knowledge base: Chen Shou's character-judgment framework (评曰), Pei Songzhi's source-criticism method (补缺/备异/纠谬/评论), and the governance, strategy, and talent-management patterns embedded in the text. It is built for studying Three Kingdoms history, analyzing figures such as 曹操/刘备/诸葛亮/孙权/关羽/周瑜/陆逊, and referencing any specific volume.

## Install

On any Agent Skills host:

```
npx skills add https://github.com/Huauauaa/book-sanguozhi --skill book-sanguozhi
```

Or clone manually into your skills directory:

```
git clone git@github.com:Huauauaa/book-sanguozhi.git ~/.agents/skills/book-sanguozhi
```

## Usage

- Ask `book-sanguozhi` → load the core frameworks
- Ask about a figure/event → e.g. 「诸葛亮」「赤壁」「隆中对」「九品中正」
- Ask for `ch35` → read a specific volume (诸葛亮传)

## File inventory

| Path | Contents |
|---|---|
| `SKILL.md` | Core frameworks + full 65-volume index + topic index (entry point) |
| `chapters/ch01.md`–`ch65.md` | One analysis file per volume: core idea, verbatim 评曰, frameworks, anti-patterns, takeaways, cross-references |
| `glossary.md` | Key figures, institutions, and events (卷 references) |
| `patterns.md` | Reusable governance / strategy / talent / self-preservation patterns |
| `cheatsheet.md` | Decision rules, personality→outcome tables, quick-lookup cards |
| `corpus.txt` | Full text of all 65 volumes (~1.03M characters), with Pei annotation markers preserved; for grep-level retrieval |

**Structure**: 魏书 30 卷 (ch01–ch30) · 蜀书 15 卷 (ch31–ch45) · 吴书 20 卷 (ch46–ch65).

## Provenance & extraction notes

- Source PDF: `三国志.pdf` (6.8 MB, 1,326 pages).
- Text layer extracted with `pypdf` (pdftotext/poppler unavailable on the build machine). PDF outline/bookmark titles were encoded incorrectly and discarded; volume structure was reconstructed from the 65 in-body `三国志卷N` headings, which were clean.
- The PDF uses a vertical layout that emitted one token per line. `corpus.txt` rejoins those fragments into sentences. The original 陈寿 text and 裴注 markers (①, 臣松之以为, etc.) are preserved; no content was added.
- Chapter files are **synthesized analyses and summaries**, not raw book text. They annotate and structure the source; they do not replace it. Consult `corpus.txt` or a authoritative punctuated edition for exact quotations.

## Copyright & fair use

《三国志》 and 裴松之注 are 3rd/5th-century works in the public domain. The skill's chapter files are original analytical summaries derived from that public-domain source. The extraction is for study and reference; please respect the terms of any specific modern edition you use.

## Generation

Generated with the [book-to-skill](https://github.com/virgiliojr94/book-to-skill) converter (text mode, study depth). A security scan of the generated skill passed with no findings.
