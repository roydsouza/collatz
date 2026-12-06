#!/usr/bin/env python3
"""Publish the Collatz site when the filing pass has filed new finds into the vault.

Usage: python3 scripts/publish_new_finds.py [--dry-run]

Roy, 2026-12-06: "publish Collatz whenever you file new finds there". Galena's
filing pass (factory bin/freya-filing-runner) calls this after every run.

1. Lists the vault's `Freya Finds/` folder. If no file is new since the last
   publish, it stops: nothing is exported and nothing is pushed.
2. Runs scripts/export_vault.py, which refuses (and publishes nothing) if any
   private reference is found.
3. Commits content/ and pushes main; GitHub Actions rebuilds the site.

The push carries the whole vault as it stands, so Roy's own edits since the
last publish go out with the finds. Published find names are recorded in
~/.local/state/collatz-publish/published-finds.txt only after a successful push.
A failure prints one line and raises a macOS notification; the next run retries.
"""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
VAULT = Path(os.environ.get("COLLATZ_VAULT", Path.home() / "Library/Mobile Documents/iCloud~md~obsidian/Documents/Collatz"))
FINDS = VAULT / "Freya Finds"
STATE = Path(os.environ.get("COLLATZ_PUBLISH_STATE", Path.home() / ".local/state/collatz-publish/published-finds.txt"))


def notify(msg: str) -> None:
    print(f"collatz-publish: {msg}", flush=True)
    subprocess.run(["/usr/bin/osascript", "-e", f'display notification "{msg}" with title "Collatz publish"'],
                   capture_output=True, check=False)


def git(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(["/usr/bin/git", "-C", str(REPO), *args], capture_output=True, text=True, check=False)


def main(argv: list[str]) -> int:
    dry = "--dry-run" in argv
    finds = sorted(p.name for p in FINDS.glob("*.md")) if FINDS.is_dir() else []
    done = set(STATE.read_text().split("\n")) if STATE.exists() else set()
    new = [f for f in finds if f not in done]
    if not new:
        print("collatz-publish: no new finds; nothing published", flush=True)
        return 0
    if dry:
        print(f"collatz-publish: dry run; would publish {len(new)} new find(s): {', '.join(new)}", flush=True)
        return 0
    if git("branch", "--show-current").stdout.strip() != "main":
        notify("the collatz repo is not on main; nothing published")
        return 1
    exp = subprocess.run([sys.executable, str(REPO / "scripts" / "export_vault.py"), str(VAULT)],
                         capture_output=True, text=True, check=False)
    if exp.returncode != 0:
        git("checkout", "--", "content")          # the refused export wiped content/; put the published copy back
        git("clean", "-fdq", "--", "content")
        notify("export refused (private text found?); nothing published")
        print(exp.stdout[-2000:], exp.stderr[-2000:], sep="\n", flush=True)
        return 1
    git("add", "-A", "--", "content")
    if git("diff", "--cached", "--quiet").returncode != 0:
        msg = (f"docs: {len(new)} new find(s) from Freya's scout\n\n"
               "Published automatically after Galena's filing pass (Roy, 2026-12-06).\n")
        c = git("commit", "-m", msg, "--", "content")
        if c.returncode != 0:
            notify("commit failed; nothing published")
            print(c.stderr[-1000:], flush=True)
            return 1
    if git("rev-list", "--count", "origin/main..main").stdout.strip() not in ("", "0"):   # also retries a failed push
        p = git("push", "origin", "main")
        if p.returncode != 0:
            notify("push failed; will retry after the next filing run")
            print(p.stderr[-1000:], flush=True)
            return 1
        print(f"collatz-publish: pushed {len(new)} new find(s); the site rebuilds in about a minute", flush=True)
    else:
        print("collatz-publish: finds already on the site; nothing to push", flush=True)
    STATE.parent.mkdir(parents=True, exist_ok=True)
    STATE.write_text("\n".join(sorted(done | set(finds))) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
