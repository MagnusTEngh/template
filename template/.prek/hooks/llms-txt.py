#!/usr/bin/env python3
"""Generate docs/llms.txt, the docs index for LLMs.

Combines the `what` and `when` frontmatter fields of every page in docs/ with
its file name. Run from the project root; pass --check to verify the committed
index without writing it. Requires PyYAML.
"""

import re
import sys
from pathlib import Path

import yaml

DOCS = Path("docs")
OUT = DOCS / "llms.txt"
FIELDS = ("what", "when")
# Skeletons to copy, not documentation.
IGNORED = {"adr/adr-template.md"}
# Diataxis folders come first; any other folder follows alphabetically.
ORDER = ("", "tutorials", "how-to", "explanation", "reference")


def site_name() -> str:
    """Return the project name from zensical.toml."""
    config = Path("zensical.toml").read_text(encoding="utf-8")
    match = re.search(r'^site_name\s*=\s*"(.*)"', config, re.MULTILINE)
    return match[1] if match else "Project"


def frontmatter(page: Path) -> dict:
    """Return the page's YAML frontmatter, or an empty dict without one."""
    text = page.read_text(encoding="utf-8")
    match = re.match(r"---\n(.*?)\n---(?:\n|$)", text, re.DOTALL)
    data = yaml.safe_load(match[1]) if match else None
    return data if isinstance(data, dict) else {}


def section_title(folder: str) -> str:
    """Return the folder's navigation title, falling back to its name."""
    if not folder:
        return "Overview"
    nav = DOCS / folder / ".nav.yml"
    data = yaml.safe_load(nav.read_text(encoding="utf-8")) if nav.is_file() else None
    title = data.get("title") if isinstance(data, dict) else None
    return title or folder


def build() -> tuple[str, list[str]]:
    """Return the index and a list of problems found in the pages."""
    sections: dict[str, list[str]] = {}
    problems = []
    for page in sorted(DOCS.rglob("*.md")):
        path = page.relative_to(DOCS)
        if path.as_posix() in IGNORED:
            continue
        try:
            data = frontmatter(page)
        except yaml.YAMLError as error:
            problems.append(f"{page}: invalid frontmatter: {error}")
            continue
        what, when = (" ".join(str(data.get(f) or "").split()) for f in FIELDS)
        if not what or not when:
            problems.append(f"{page}: frontmatter needs both `what` and `when`")
            continue
        folder = path.parts[0] if len(path.parts) > 1 else ""
        link = f"[{path.as_posix()}]({path.as_posix()})"
        entry = f"- {link}: {what.rstrip('.')}. Read when {when.rstrip('.')}."
        sections.setdefault(folder, []).append(entry)

    def position(folder: str) -> tuple[int, str]:
        return (ORDER.index(folder) if folder in ORDER else len(ORDER), folder)

    parts = [
        f"# {site_name()}",
        "> Index of the project documentation. Paths are relative to docs/.",
    ]
    for folder in sorted(sections, key=position):
        parts += [f"## {section_title(folder)}", "\n".join(sections[folder])]
    return "\n\n".join(parts) + "\n", problems


def main() -> int:
    """Write or check the index and return an exit code."""
    index, problems = build()
    if "--check" in sys.argv[1:]:
        current = OUT.read_text(encoding="utf-8") if OUT.is_file() else None
        if current != index:
            problems.append(f"{OUT} is out of date: run `prek run -a llms-txt`")
    else:
        OUT.write_text(index, encoding="utf-8", newline="\n")
    for problem in problems:
        print(problem, file=sys.stderr)
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
