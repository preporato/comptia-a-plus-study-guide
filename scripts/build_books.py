#!/usr/bin/env python3
"""Build the PDF and EPUB edition of each study guide into downloads/.

Each book is the exam's guide.md, its cheat sheet, its 30 practice questions and an
answer key, built from the same banks as the practice pages.

Needs pandoc 3 and Chrome or Chromium:
    PANDOC=/path/to/pandoc CHROME=/path/to/chrome python3 scripts/build_books.py
(both default to the names on PATH: pandoc and chromium)
"""
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build  # noqa: E402  (the practice-page builder: banks, option order, links)

ROOT = build.ROOT
REPO = build.REPO
PANDOC = os.environ.get("PANDOC", "pandoc")
CHROME = os.environ.get("CHROME", "chromium")
EDITION = "December 2026 edition"
OUT = ROOT / "downloads"
HERE = Path(__file__).resolve().parent


def run(cmd, **kw):
    subprocess.run(cmd, check=True, **kw)


def absolute_links(text, exam):
    """Rewrite repo-relative links so they work outside GitHub."""
    def fix(m):
        label, target = m.group(1), m.group(2)
        if target.startswith(("http://", "https://", "mailto:", "#")):
            return m.group(0)
        if target.startswith("./practice-questions.md"):
            return f"[{label}](#practice-questions)"
        if target.startswith("./cheat-sheet.md"):
            return f"[{label}](#cheat-sheet)"
        if target.startswith("./guide.md#"):
            return f"[{label}]({target[len('./guide.md'):]})"
        path = os.path.normpath(os.path.join(exam, target.split("#")[0]))
        anchor = "#" + target.split("#", 1)[1] if "#" in target else ""
        kind = "tree" if target.endswith("/") or "." not in os.path.basename(path) else "blob"
        return f"[{label}]({REPO}/{kind}/main/{path}{anchor})"
    return re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", fix, text)


def without_footer(text):
    """Drop the closing lines after the last rule: in a book they would take a page alone."""
    head, _, _ = text.rpartition("\n---\n")
    return head or text


def appendix(bank, questions):
    domains = {d["id"]: d["name"] for d in bank["domains"]}
    scenarios = {s["id"]: s for s in bank.get("scenarios", [])}
    md = build.md
    lines = [
        "# Practice questions",
        "",
        f"{len(questions)} questions for {bank['code']}, written for this guide and spread across the domains by their official weights. "
        "Some questions ask for two answers. The answers and explanations are in the next section.",
        "",
        f"Timed practice tests with a score for each domain are on [the {bank['code']} page on Preporato]({bank['cert_page']}).",
        "",
    ]
    seen = None
    for q in questions:
        if q["scenario"] and q["scenario"] != seen:
            seen = q["scenario"]
            s = scenarios[seen]
            lines += [f"## Scenario: {s['title']}", "", f"> {md(s['text'])}", ""]
        if not q["scenario"] and seen is not None and seen != "standalone":
            seen = "standalone"
            lines += ["## Standalone questions", ""]
        lines += ['<div class="q">', "", f"**Question {q['n']}** *({domains[q['domain']]})*", "", md(q["stem"]), ""]
        if q.get("code"):
            lines += [f"```{q['code']['lang']}", q["code"]["text"], "```", ""]
        for o in q["options"]:
            lines.append(f"- **{o['letter']}.** {md(o['text'])}")
        lines += ["", "</div>", ""]
    lines += ["# Answers and explanations", ""]
    for q in questions:
        answer = " and ".join(q["answer"]) if len(q["answer"]) == 2 else ", ".join(q["answer"])
        lines += [f"**Question {q['n']}: {answer}.** {md(q['explanation'])}", ""]
    lines += [
        "## Keep going",
        "",
        f"- [The {bank['code']} page on Preporato]({bank['cert_page']}) has more free sample questions, interactive lessons, and timed practice tests (paid).",
        f"- The newest edition and the guide for the other exam are at [github.com/preporato/comptia-a-plus-study-guide]({REPO}).",
        "",
    ]
    return "\n".join(lines)


def short(bank):
    """('Core 1', '220-1201') from 'Core 1 (220-1201)'."""
    name, number = bank["code"].rstrip(")").split(" (")
    return name, number


def front_page(bank):
    return (
        '<section class="cover-page">\n'
        f'<img src="{ROOT}/assets/cover-{bank["id"]}.webp" alt="">\n'
        f'<p class="kicker">CompTIA A+ study guide · {EDITION}</p>\n'
        f'<p class="code">{short(bank)[0]}</p>\n'
        f'<p class="name">Exam {short(bank)[1]}</p>\n'
        '<p class="what">Every objective in plain English, a cheat sheet, and 30 practice questions with answers</p>\n'
        '<div class="facts">\n'
        f'<p>Timed practice tests and interactive lessons: <a href="{bank["cert_page"]}">{bank["cert_page"].replace("https://", "")}</a></p>\n'
        f'<p>Updates and the guide for the other exam: <a href="{REPO}">{REPO.replace("https://", "")}</a></p>\n'
        '</div>\n'
        '<p class="legal">MIT license. Maintained by Preporato. Not affiliated with, endorsed by, or sponsored by CompTIA. CompTIA and A+ are trademarks of CompTIA, Inc. '
        'We checked the exam facts in December 2026. CompTIA can change them, so look at comptia.org before you book.</p>\n'
        '</section>\n\n'
    )


def build_pdf(exam, bank, body_md, tmp):
    src = tmp / f"{exam}.md"
    html = tmp / f"{exam}.html"
    css = (HERE / "book.css").read_text().replace("__FOOTER__", f"{bank['code']} study guide · More practice: {bank['cert_page'].replace('https://', '')}")
    (tmp / "book.css").write_text(css)
    src.write_text(front_page(bank) + body_md)
    run([PANDOC, "-f", "gfm", "-t", "html5", "--standalone", "--embed-resources",
         "--metadata", f"title={bank['name']} study guide", "--metadata", "lang=en",
         "--css", str(tmp / "book.css"), "-o", str(html), str(src)])
    out = OUT / f"{exam}-study-guide.pdf"
    run([CHROME, "--headless", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
         f"--print-to-pdf={out}", html.as_uri()], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return out


def build_cover(exam, bank, tmp):
    page = (HERE / "cover.html").read_text()
    page = page.replace("__PICTURE__", (ROOT / "assets" / f"cover-{exam}.webp").as_uri())
    page = page.replace("__CODE__", short(bank)[0]).replace("__NAME__", "Exam " + short(bank)[1]).replace("__EDITION__", EDITION)
    path = tmp / f"{exam}-cover.html"
    path.write_text(page)
    png = tmp / f"{exam}-cover.png"
    run([CHROME, "--headless", "--no-sandbox", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
         f"--screenshot={png}", "--window-size=1600,2400", path.as_uri()], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return png


def build_epub(exam, bank, body_md, tmp):
    src = tmp / f"{exam}-epub.md"
    src.write_text(body_md)
    out = OUT / f"{exam}-study-guide.epub"
    run([PANDOC, "-f", "gfm", "-t", "epub3", "--toc", "--toc-depth=2", "--split-level=1",
         "--epub-cover-image", str(build_cover(exam, bank, tmp)),
         "--css", str(HERE / "epub.css"),
         "--metadata", f"title={bank['name']} study guide",
         "--metadata", "author=Preporato",
         "--metadata", "lang=en-US",
         "--metadata", "rights=MIT license. Not affiliated with CompTIA.",
         "--metadata", f"description={EDITION}. Every objective in plain English, a cheat sheet, and 30 practice questions with answers. More practice: {bank['cert_page']}",
         "-o", str(out), str(src)])
    return out


def main():
    OUT.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t)
        for exam in build.EXAMS:
            bank = build.load_bank(exam)
            questions = build.arrange(bank)
            guide = without_footer(absolute_links((ROOT / exam / "guide.md").read_text(), exam))
            sheet = without_footer(absolute_links((ROOT / exam / "cheat-sheet.md").read_text(), exam))
            sheet = re.sub(r"^# .*$", "# Cheat sheet", sheet, count=1, flags=re.M)
            body = guide.rstrip() + "\n\n" + sheet.rstrip() + "\n\n" + appendix(bank, questions)
            pdf = build_pdf(exam, bank, body, tmp)
            epub = build_epub(exam, bank, body, tmp)
            print(f"{pdf.relative_to(ROOT)} ({pdf.stat().st_size // 1024} KB), {epub.relative_to(ROOT)} ({epub.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
