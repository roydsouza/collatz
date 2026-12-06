# Collatz

A public, read-only guide to the Collatz (3n + 1) conjecture: the problem, its history, what has been proved, the 2026 AI and Lean claims, and why it is still open.

**Read it at https://roydsouza.github.io/collatz/**

## How the site is made

- `content/` is an export of a private Obsidian notebook. Don't edit it by hand: run `python3 scripts/export_vault.py`, which copies the mathematics pages, leaves out the notebook's working files, and refuses to export if any private reference slips through.
- `site/About.md` is the public About page.
- `scripts/publish_new_finds.py` re-exports and pushes when new research finds are filed into the notebook's `Freya Finds/` folder; it runs after each filing pass and does nothing when there's nothing new.
- The site is built with [Quartz](https://quartz.jzhao.xyz/) v4.5.2 (MIT; see `LICENSE.txt`). Every push to `main` rebuilds and deploys it through GitHub Actions.

To preview locally: `npm ci`, then `npx quartz build --serve` and open http://localhost:8080.

Corrections are welcome as issues.
