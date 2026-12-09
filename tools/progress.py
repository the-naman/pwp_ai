"""Rebuilds two generated blocks in README.md: the Progress table and the Layout tree.

Progress (between <!-- progress:start --> and <!-- progress:end -->), one row per folder week_NN/day_NN_Some_Topic:
  Topic        = the folder name after day_NN_, underscores as spaces, linked to the folder
  What I built = the first of these that has text:
                   1. `description` in that day's pyproject.toml (uv init writes a placeholder; replace it)
                   2. the first plain line of that day's README.md
                   3. the `##` headings under `# Theory` in that day's notebooks, joined with "; "
                 else "-"
Layout (between <!-- layout:start --> and <!-- layout:end -->): a tree of the files in git's index (tracked or
staged), so .env, .venv and other ignored files never show. Each day folder lists its own code files
(.py first, then notebooks).
Output is already in Prettier's Markdown style, so formatting README.md in VS Code does not fight the bot.
Standard library only.
Runs on GitHub after every push (.github/workflows/progress.yml) and, once the hook is switched on with
`git config core.hooksPath .githooks`, on every local commit (.githooks/pre-commit).
Run: python tools/progress.py          (rewrites README.md if needed)
     python tools/progress.py --check  (exit 1 if README.md is out of date, changes nothing)
"""

import json
import re
import subprocess
import sys
import tomllib
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
PLACEHOLDER = "Add your description here"
DAY = re.compile(r"^day_(\d+)_(.+)$")
WEEK = re.compile(r"^week_(\d+)$")

# Notes shown next to known root files in the Layout tree. Anything else is listed without a note.
NOTES = {
    ".env.example": "key names only, no values",
    ".gitattributes": "keeps the hook's line endings Unix-style",
    "uv.toml": "uv uses the Python installed on the PC",
    ".githooks/pre-commit": "updates Progress and Layout on every local commit",
    "tools/progress.py": "rebuilds Progress and Layout in this README",
    ".github/workflows/progress.yml": "runs tools/progress.py on GitHub after each push",
}
FIRST = ["README.md", ".gitignore", ".gitattributes", ".env.example"]  # these root files come first, in this order
CODE = (".py", ".ipynb")  # day files worth naming in the Layout tree


def width(text):
    """Display width, the way Prettier measures it (wide East Asian characters count 2)."""
    return sum(2 if unicodedata.east_asian_width(ch) in "WF" else 1 for ch in text)


def cell(text):
    """One table cell: a single line, no pipes, at most 140 characters."""
    text = " ".join(str(text).split()).replace("|", "/")
    return text if len(text) <= 140 else text[:137].rstrip() + "..."


# ---------- Progress ----------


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
    theory = notebook_theory(day)
    return cell(theory) if theory else "-"


def heading(line):
    """('#' count, clean text) for a Markdown heading line, else None. Strips *, _, ` and a trailing colon."""
    m = re.match(r"^(#{1,6})\s+(.*)$", line.strip())
    if not m:
        return None
    text = re.sub(r"(?<!\w)_+|_+(?!\w)", "", re.sub(r"[*`]", "", m.group(2)))  # keeps snake_case words
    text = re.sub(r"\s*:\s*", ": ", text).strip().rstrip(":").strip()
    return len(m.group(1)), " ".join(text.split())


def notebook_theory(day):
    """The `##` headings under a `# Theory` heading in the day's notebooks (top folder only), in order."""
    found = []
    for nb in sorted(day.glob("*.ipynb")):
        try:
            cells = json.loads(nb.read_text(encoding="utf-8")).get("cells", [])
        except (ValueError, OSError):
            continue
        in_theory = False
        for c in cells:
            if c.get("cell_type") != "markdown":
                continue
            src = c.get("source", "")
            fence = False
            for line in (src if isinstance(src, str) else "".join(src)).splitlines():
                if line.strip().startswith("```"):
                    fence = not fence
                    continue
                h = None if fence else heading(line)
                if not h:
                    continue
                level, text = h
                if level == 1:
                    in_theory = text.lower().startswith("theory")
                elif level == 2 and in_theory and text and text not in found:
                    found.append(text)
    return "; ".join(found)


def rows(files):
    """(week, day, topic link, summary) for every day folder that has at least one tracked file."""
    days = set()
    for f in files:
        parts = f.split("/")
        if len(parts) >= 3 and WEEK.match(parts[0]) and DAY.match(parts[1]):
            days.add((parts[0], parts[1]))
    out = []
    for week, day in days:
        n, topic = DAY.match(day).groups()
        link = f"{week}/{day}"
        out.append((int(WEEK.match(week).group(1)), int(n), f"[{cell(topic.replace('_', ' '))}]({link})",
                    summary(ROOT / week / day)))
    return sorted(out)


def table(found):
    head = ["Week", "Day", "Topic", "What I built"]
    body = [[str(w), f"{d:02d}", t, s] for w, d, t, s in found]
    cols = [max([3, width(head[i])] + [width(r[i]) for r in body]) for i in range(len(head))]

    def line(cells):
        return "| " + " | ".join(c + " " * (cols[i] - width(c)) for i, c in enumerate(cells)) + " |"

    lines = [line(head), "| " + " | ".join("-" * c for c in cols) + " |"] + [line(r) for r in body]
    days, weeks = len(found), len({w for w, *_ in found})
    note = (f"_{days} day{'s' if days != 1 else ''} done in {weeks} week{'s' if weeks != 1 else ''}. "
            "Updated automatically from each day's `pyproject.toml` description (or its notebook's Theory headings)._")
    lines += ["", note]
    return "\n".join(lines)


# ---------- Layout ----------


def tracked():
    """Files in git's index (what the next commit holds), as POSIX paths. The commit hook and GitHub's bot
    therefore see the same list. Falls back to a plain walk when git is not available."""
    try:
        out = subprocess.run(["git", "ls-files", "--cached", "-z"],
                             cwd=ROOT, capture_output=True, check=True).stdout.decode("utf-8")
        return sorted(f for f in out.split("\0") if f)
    except (OSError, subprocess.CalledProcessError):
        skip = {".git", ".venv", "__pycache__", ".ipynb_checkpoints", "node_modules"}
        files = []
        for p in ROOT.rglob("*"):
            rel = p.relative_to(ROOT)
            secret = p.name.startswith(".env") and p.name != ".env.example"
            if p.is_file() and not secret and not skip & set(rel.parts):
                files.append(rel.as_posix())
        return sorted(files)


def nest(files):
    tree = {}
    for f in files:
        node = tree
        *dirs, name = f.split("/")
        for d in dirs:
            node = node.setdefault(d + "/", {})
        node[name] = None
    return tree


def day_note(node):
    names = [k for k, v in node.items() if v is None and k.endswith(CODE)]
    names.sort(key=lambda n: (not n.endswith(".py"), n.lower()))
    return ", ".join(names)


def entries(node, path, depth):
    """(label, note, child entries) for one folder level; chains of single folders collapse into one line."""
    def order(key):
        if depth == 0:
            if key in FIRST:
                return (0, FIRST.index(key), "")
            is_week = bool(WEEK.match(key.rstrip("/")))
            return (1 if key.endswith("/") and not is_week else 2 if is_week else 0, 99, key.lower().lstrip("."))
        return (key.endswith("/"), 0, key.lower().lstrip("."))

    out = []
    for key in sorted(node, key=order):
        child, label, full = node[key], key, path + key
        if child is None:
            out.append((label, NOTES.get(full, ""), []))
            continue
        if WEEK.match(full.split("/")[0]) and DAY.match(key.rstrip("/")):
            out.append((label, day_note(child), []))  # a day folder: one line, its code files as the note
            continue
        if not WEEK.match(key.rstrip("/")):
            while child is not None and len(child) == 1:  # tools/ + progress.py -> tools/progress.py
                (k, v), = child.items()
                label, full, child = label + k, full + k, v
            if child is None:
                out.append((label, NOTES.get(full, ""), []))
                continue
        out.append((label, NOTES.get(full, ""), entries(child, full, depth + 1)))
    return out


def tree_lines(items, prefix=""):
    lines = []
    for i, (label, note, kids) in enumerate(items):
        last = i == len(items) - 1
        lines.append((prefix + ("└── " if last else "├── ") + label, note))
        lines += tree_lines(kids, prefix + ("    " if last else "│   "))
    return lines


def layout(files):
    lines = [("pwp_ai/", "")] + tree_lines(entries(nest(files), "", 0))
    col = max(width(t) for t, n in lines if n) + 2 if any(n for _, n in lines) else 0
    text = "\n".join(t + " " * (col - width(t)) + "# " + n if n else t for t, n in lines)
    return f"```\n{text}\n```\n\n_Updated automatically from the files in the repo (ignored files such as `.env` never show)._"


# ---------- README ----------


def replace(text, name, body):
    start, end = f"<!-- {name}:start -->", f"<!-- {name}:end -->"
    if text.count(start) != 1 or text.count(end) != 1 or text.index(start) > text.index(end):
        sys.exit(f"README.md needs exactly one {start} ... {end} block")
    head, rest = text.split(start, 1)
    _, tail = rest.split(end, 1)
    return f"{head}{start}\n\n{body}\n\n{end}{tail}"


def main():
    text = README.read_text(encoding="utf-8")
    files = tracked()
    new = replace(text, "progress", table(rows(files)))
    new = replace(new, "layout", layout(files))
    if "--check" in sys.argv[1:]:
        if new != text:
            sys.exit("README.md is out of date: run python tools/progress.py")
        print("README.md up to date")
        return
    if new != text:
        README.write_text(new, encoding="utf-8", newline="\n")
        print("README.md updated")
    else:
        print("README.md already up to date")


if __name__ == "__main__":
    main()
