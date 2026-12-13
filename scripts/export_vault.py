#!/usr/bin/env python3
"""Export the Collatz Obsidian vault into content/ for the public Quartz site.

Usage: python3 scripts/export_vault.py [VAULT_DIR]

The public site holds the mathematics pages only. Working files of the vault
(its inbox, its drop folder, its about page for the AI assistants) stay out,
and the dashboard becomes the site's home page. The script fails if anything
that should stay private would be published.
"""

from __future__ import annotations

import re
import shutil
import sys
from pathlib import Path

DEFAULT_VAULT = Path.home() / "Library/Mobile Documents/iCloud~md~obsidian/Documents/Collatz"
REPO = Path(__file__).resolve().parent.parent
CONTENT = REPO / "content"
PUBLIC_ABOUT = REPO / "site" / "About.md"

# Paths (relative to the vault) that never go public.
EXCLUDE_NAMES = {"Update Log.md",  # the nightly Sibyl-written log is private working notes (2026-12-12)
                 ".git", ".obsidian", ".trash", ".coven-vault", ".gitignore", ".DS_Store",
                 "Incoming", "Inbox.md", "About This Vault.md"}

# Exact edits to the dashboard. Each must apply exactly once.
DASHBOARD_EDITS = [
    ("📚 [Directory ↗](obsidian://open?vault=Directory&file=Directory) › **Collatz**\n📝 [[Update Log|What's new]]\n\n", ""),
    (" **It's open to the whole Coven**, so any Sibyl or Siren can read it and suggest additions through [[Inbox]].",
     " It's written with the **Coven**, Roy's group of AI research assistants; see [[About]]."),
    ("[[About This Vault]] · [[Inbox]] · [[Sources]]", "[[About]] · [[Sources]]"),
]

# Exact edits to other pages: (vault path, old, new). Each must apply exactly once.
PAGE_EDITS = [
    ("News Log.md", " Add new items through [[Inbox]] or directly if you're a caretaker.", ""),
]

# Nothing matching these may appear in the exported pages.
FORBIDDEN = [r"obsidian://", r"\[\[Inbox", r"\[\[About This Vault", r"Incoming/", r"/Users/",
             r"\bSibyls?\b", r"\bSirens?\b", r"Megha", r"Memories"]


def excluded(rel: Path) -> bool:
    return any(part in EXCLUDE_NAMES for part in rel.parts)


def main() -> int:
    vault = Path(sys.argv[1]).expanduser() if len(sys.argv) > 1 else DEFAULT_VAULT
    if not (vault / "Collatz.md").is_file():
        sys.exit(f"not the Collatz vault: {vault}")

    if CONTENT.exists():
        shutil.rmtree(CONTENT)
    CONTENT.mkdir()

    copied = 0
    for src in sorted(vault.rglob("*")):
        rel = src.relative_to(vault)
        if src.is_dir() or excluded(rel):
            continue
        dst = CONTENT / ("index.md" if rel == Path("Collatz.md") else rel)
        dst.parent.mkdir(parents=True, exist_ok=True)
        if src.suffix == ".md":
            text = src.read_text(encoding="utf-8")
            if rel == Path("Collatz.md"):
                for old, new in DASHBOARD_EDITS:
                    if text.count(old) != 1:
                        sys.exit(f"dashboard edit no longer matches, update the script: {old[:60]!r}")
                    text = text.replace(old, new)
            for path, old, new in PAGE_EDITS:
                if rel == Path(path):
                    if text.count(old) != 1:
                        sys.exit(f"edit to {path} no longer matches, update the script: {old[:60]!r}")
                    text = text.replace(old, new)
            # The dashboard is the home page now.
            text = re.sub(r"\[\[Collatz(#[^]|]*)?\|", r"[[index\1|", text)
            text = text.replace("[[Collatz]]", "[[index|Collatz]]")
            dst.write_text(text, encoding="utf-8")
        else:
            shutil.copy2(src, dst)
        copied += 1

    shutil.copy2(PUBLIC_ABOUT, CONTENT / "About.md")

    problems = []
    for page in CONTENT.rglob("*.md"):
        text = page.read_text(encoding="utf-8")
        for pattern in FORBIDDEN:
            for m in re.finditer(pattern, text):
                line = text.count("\n", 0, m.start()) + 1
                problems.append(f"{page.relative_to(CONTENT)}:{line}: {pattern}")
    if problems:
        print("refusing to publish; private references found:", *problems, sep="\n  ")
        shutil.rmtree(CONTENT)
        CONTENT.mkdir()
        return 1
    print(f"exported {copied} files from {vault.name} plus About.md into content/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
