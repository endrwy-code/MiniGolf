# Countdown party mini golf

A DIY indoor mini golf course for a New York countdown party on Thu 31 Dec 2026 at The Yard (TLR 1). The repository is private and internal.

**Start with [`STATUS.md`](STATUS.md):** what each hole is, what's done, what's not, and what can go to the carpenter.

| Folder | What's in it |
|---|---|
| [`STATUS.md`](STATUS.md) | The source of truth |
| [`for-the-carpenter/`](for-the-carpenter/README.md) | The plywood order and every cut list and cutting diagram ([all holes as one picture](for-the-carpenter/all-holes.png)) |
| [`holes/`](holes/) | One folder per started hole, each with a short `README.md` (the current design), a `working-sheet.md` (the full reasoning and answers) and drawings: [1 Statue of Liberty](holes/01-statue-of-liberty/README.md), [2 Bike wheels](holes/02-bike-wheels/README.md), [5 Arcade Board](holes/05-arcade-board/README.md), [6 Pipes](holes/06-pipes/README.md), [7 Bridge](holes/07-bridge/README.md), [8 Midnight Pinball](holes/08-midnight-pinball/README.md) |
| [`venue/`](venue/README.md) | The Yard to scale, measured vs estimated |
| [`docs/`](docs/) | [The team's deck](docs/team-deck.md), [design rules](docs/design-rules.md), [the printer](docs/printer-h2c.md), [the brief and decision log](docs/project-brief.md) |
| [`reference/`](reference/) | Inputs: deck slides, photos, the printer's spec sheet, statue models, Kulnari stills |
| [`tools/`](tools/) | Scripts that draw the plans and cutting diagrams |
| [`archive/`](archive/README.md) | Everything before the 15 Dec pivot (factory route, old auditorium, old hole numbers). Not current |

## Redrawing

Every drawing comes from the numbers at the top of its script. Change a number, then re-run the script:

```bash
python3 tools/make_yard_sheets.py      # the room (venue/) and hole 1 (holes/01-…, for-the-carpenter/hole-01-cutting)
python3 tools/make_hole02_sheets.py    # hole 2
python3 tools/make_hole05_build.py     # hole 5 (look, plan, cutting); round 1 ideas: make_hole05_sheets.py; odds: hole05_board_sim.py
python3 tools/make_hole06_sheets.py    # hole 6
python3 tools/make_hole07_sheet.py     # hole 7
python3 tools/make_cut_list.py         # for-the-carpenter/all-holes.png (run last)
python3 tools/make_statue.py           # hole 1's statue print files (needs tools/requirements-3d.txt)
```

PNGs need node and Playwright, which are pre-installed in Claude's cloud sessions.
