# Countdown party mini golf

A DIY indoor mini golf course for a New York countdown party on Thu 31 Dec 2026 at The Yard (TLR 1). The repository is private and internal.

**Start with [`STATUS.md`](STATUS.md):** what each hole is, what's done, what's not, and what can go to the carpenter.

| Folder | What's in it |
|---|---|
| [`STATUS.md`](STATUS.md) | The source of truth |
| [`for-the-carpenter/`](for-the-carpenter/README.md) | **The simple wooden frames to build now: [`skeleton/`](for-the-carpenter/skeleton/README.md)**, a carpenter's copy and a team copy. The rest is the earlier plywood order |
| [`for-the-printer/`](for-the-printer/README.md) | Every 3D print file, in the order to print them, with settings and how to put them together |
| [`holes/`](holes/) | One folder per started hole, each with a short `README.md` (the current design), a `working-sheet.md` (the full reasoning and answers) and drawings: [1 Statue of Liberty](holes/01-statue-of-liberty/README.md), [2 Bike wheels](holes/02-bike-wheels/README.md), [5 Arcade Board](holes/05-arcade-board/README.md), [6 Pipes](holes/06-pipes/README.md), [7 Bridge](holes/07-bridge/README.md), [8 Midnight Pinball](holes/08-midnight-pinball/README.md) |
| [`venue/`](venue/README.md) | The Yard to scale, measured vs estimated |
| [`docs/`](docs/) | [The team's deck](docs/team-deck.md), [design rules](docs/design-rules.md), [the printer](docs/printer-h2c.md), [the brief and decision log](docs/project-brief.md) |
| [`reference/`](reference/) | Inputs: deck slides, photos, the printer's spec sheet, statue models, Kulnari stills |
| [`tools/`](tools/) | Scripts that draw the plans and cutting diagrams |
| [`archive/`](archive/README.md) | Everything before the 15 Dec pivot (factory route, old auditorium, old hole numbers). Not current |

## Redrawing and checking

Every drawing comes from the numbers at the top of its script (`tools/make_*.py`). Change a number, re-run that script, then the ones that combine it:

```bash
python3 tools/check.py --redraw         # re-runs every tool changed since main, and the tools that use it, in the right order
python3 tools/check.py --redraw --all   # re-runs every drawing tool (about 8 minutes)
python3 tools/check.py                  # fast checks: links, tools compile, no secrets (GitHub runs this on every push)
python3 tools/make_all_drawings.py      # the printable bundle, docs/all-drawings.pdf (dated, so run it by hand)
python3 tools/make_statue.py            # hole 1's statue print files (needs tools/requirements-3d.txt)
python3 tools/make_hole03_print.py      # the other print files: also hole02, hole04 and hole07 (same requirements)
```

PNGs need node and Playwright, which are pre-installed in Claude's cloud sessions.

**Claude's sessions check themselves** (`.claude/settings.json`): at the start and with each message they bring in the other person's pushes to `main`; after each edit a script must still compile and a doc's links must work; and before Claude finishes, any drawing that no longer matches its tool is redrawn, and the work must be committed and on `main`. Claude can't read `.env` files or SSH keys, force-push, delete branches or throw away uncommitted work.
