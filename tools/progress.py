"""Rebuilds the Progress table in README.md from the day folders.

Every folder week_NN/day_NN_Some_Topic is one row:
  Topic        = the folder name after day_NN_, underscores as spaces, linked to the folder
  What I built = `description` in that day's pyproject.toml (uv init writes it; change the placeholder),
                 else the first plain line of that day's README.md, else "-"
The table sits between <!-- progress:start --> and <!-- progress:end --> in README.md. Standard library only.
Run: python tools/progress.py          (rewrites README.md if needed)
     python tools/progress.py --check  (exit 1 if README.md is out of date, changes nothing)
"""

import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
START, END = "<!-- progress:start -->", "<!-- progress:end -->"
PLACEHOLDER = "Add your description here"
DAY = re.compile(r"^day_(\d+)_(.+)$")
WEEK = re.compile(r"^week_(\d+)$")


def cell(text):
    """One table cell: a single line, no pipes, at most 140 characters."""
    text = " ".join(str(text).split()).replace("|", "/")
    return text if len(text) <= 140 else text[:137].rstrip() + "..."


def summary(day):
    toml = day / "pyproject.toml"
    if toml.is_file():
        try:
            desc = tomllib.loads(toml.read_text(encoding="utf-8")).get("project", {}).get("description", "")
        except tomllib.TOMLDecodeError:
            desc = ""
        if desc and desc.strip() != PLACEHOLDER:
            return cell(desc)
    readme = day / "README.md"
    if readme.is_file():
        fence = False
        for line in readme.read_text(encoding="utf-8").splitlines():
            s = line.strip()
            if s.startswith("```"):
                fence = not fence
                continue
            if fence or not s or s.startswith(("#", "<!--", "|", "!", "---")):
                continue
            return cell(s)
    return "-"


def rows():
    out = []
    for week in sorted(p for p in ROOT.iterdir() if p.is_dir() and WEEK.match(p.name)):
        w = int(WEEK.match(week.name).group(1))
        for day in sorted(p for p in week.iterdir() if p.is_dir() and DAY.match(p.name)):
            n, topic = DAY.match(day.name).groups()
            link = f"{week.name}/{day.name}"
            out.append((w, int(n), f"[{cell(topic.replace('_', ' '))}]({link})", summary(day)))
    return sorted(out)


def table(found):
    lines = ["| Week | Day | Topic | What I built |", "|---|---|---|---|"]
    lines += [f"| {w} | {d:02d} | {t} | {s} |" for w, d, t, s in found]
    days = len(found)
    weeks = len({w for w, *_ in found})
    lines += ["", f"_{days} day{'s' if days != 1 else ''} done in {weeks} week{'s' if weeks != 1 else ''}. "
              "This table is updated automatically from each day's `pyproject.toml` description._"]
    return "\n".join(lines)


def main():
    text = README.read_text(encoding="utf-8")
    if text.count(START) != 1 or text.count(END) != 1 or text.index(START) > text.index(END):
        sys.exit(f"README.md needs exactly one {START} ... {END} block")
    head, rest = text.split(START, 1)
    _, tail = rest.split(END, 1)
    new = f"{head}{START}\n{table(rows())}\n{END}{tail}"
    if "--check" in sys.argv[1:]:
        if new != text:
            sys.exit("README.md progress table is out of date: run python tools/progress.py")
        print("progress table up to date")
        return
    if new != text:
        README.write_text(new, encoding="utf-8", newline="\n")
        print("README.md progress table updated")
    else:
        print("progress table already up to date")


if __name__ == "__main__":
    main()
