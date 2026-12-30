# STATUS: where the project is (Thu 31 Dec 2026)

Countdown party mini golf, **Thu 31 Dec 2026, 5:30–11:30 pm**, The Yard (TLR 1). Eight holes, built by the team. This file is the source of truth for what is done and what isn't; both team members' Claude sessions read it from `main`. Tell Claude what happened in real life and it updates this page. Nothing counts as done until someone reports it.

**All eight holes stand in the hall with a second coat of paint (team, 30 Dec).** None is reported play-tested. The last wood order has gone to the woodworker.

**See every hole in 3D, as it stands and exploded:** [Mini golf in 3D](https://claude.ai/artifact/Sv9dUCQZHJm6gSwRttgkzN) (private until its owner shares it), or download [`3d-viewer.html`](for-the-carpenter/skeleton/3d-viewer.html).

## The board

| Hole | Done | Left |
|---|---|---|
| [1 Statue of Liberty](holes/01-statue-of-liberty/README.md) | Lane, ramp, island, grass, paint. No skirt, no blue mat | **Statue: not printed.** Without her the putt is straight. **Her base: now 3D printed too, not a PVC pipe** and built to be hit |
| [2 Bike Wheels](holes/02-bike-wheels/README.md) | Boxes, grass, 4 wheels in, paint | **Balls drop into the slots beside the rims (team, 31 Dec): [six fixes in pictures](holes/02-bike-wheels/stop-the-ball-dropping.jpg)**, none chosen; Claude suggests foam plugs with a grass lid. Tyres are a little too small: cut them open and stick them on. Check the wheels are held firmly. Humps: only a proposal |
| [3 Loop](holes/03-loop/README.md) | Boxes, road, paint. Funnel boards nailed on, mirrored (photo, 30 Dec). Stools were due 30 Dec | **[The mirrored loop](for-the-printer/hole-03-loop-MIRRORED/)** (settled 30 Dec; not printed yet), its opening cut wider ([build sheet](holes/03-loop/MiniGolf-Loop-and-Funnel.pdf): swap left and right), cup hole (not cut), road markings. Taxis: here or on hole 7? |
| [4 Subway Car](holes/04-subway-car/README.md) | Train, seats, paint. Standing passengers printed | 6 poles to buy (no 20 mm aluminium found: [alternatives](docs/shopping-list.md)), their holes and blocks. Foamboard windows and doors: at the printer. Other passengers and caps: printing |
| [5 Boardwalk Roll](holes/05-arcade-board/README.md) | Lane, ramp, six holes, paint touched up | **How to number the holes: open.** No sign planned |
| [6 Pipes](holes/06-pipes/README.md) | The L, grass, striped lid. **Pipes cut and fixed** | Back panel, stop board. Then 20 balls down each mouth |
| [7 Bridge](holes/07-bridge/README.md) | Platforms and bridge, painted | Towers, 3 supports, ropes, red paint |
| [8 Midnight Pinball](holes/08-midnight-pinball/README.md) | Two boxes, painted. No sign | Middle box, 8 printed cylinders, ramp, 4 wedges: [build sheet at the new length, 360](holes/08-midnight-pinball/MiniGolf-Pinball-360.pdf) |

Holes 9 and 10 are dropped (team, 30 Dec).

## To do now

1. **Woodworker's last pieces:** [`MiniGolf-Build-Only-These.pdf`](for-the-carpenter/new-wood/MiniGolf-Build-Only-These.pdf) (sent). It also says which cuts to make in the standing boxes. **It leaves out hole 4's six pole holes and blocks**: page 5 of [`MiniGolf-New-Wood.pdf`](for-the-carpenter/new-wood/MiniGolf-New-Wood.pdf). Nobody is down to do them. **Tell the woodworker: hole 3 is mirrored, so its cup hole goes 13 from the LEFT side,** not the right as their page 5 says ([where everything goes](holes/03-loop/mirrored-2-whole-hole.png)).
2. **Printing:** the loop first (≈ 26 h with its tests on one printer, 15 on two, 8 on four). **Only one printer (team, 30 Dec, 10:30 pm), so the loop can't be ready.** Claude's advice, not confirmed: drop it, [close hole 3's road with a board](holes/03-loop/README.md#build-and-play-night), and print the statue instead (≈ 18 h; [≈ 14 h with a wooden base](holes/01-statue-of-liberty/README.md#tips-tests-and-fallbacks)). A second printer started by about 11:30 pm would still save the loop, but not the statue too. Files: [`for-the-printer/`](for-the-printer/README.md).
3. **Superglue** holds the prints down (team). Not on grass, and sand the paint off first. **[Picture guide: join the prints and glue them in](for-the-printer/MiniGolf-Print-Assembly.pdf)** (7 pages).
4. **Buy:** poles, rope, cups and the rest on the [shopping list](docs/shopping-list.md).
5. **Test every hole:** 20 balls at each tricky part, before anything loose is fixed for good.

## Open questions

- **Prints:** besides the standing passengers, which are finished, and how many printers are running?
- **Hole 3 or 7:** do the taxis move to the bridge? An idea, not decided. A taxi is 30 long and the bridge 20 wide, so only the cup platform has room, and hole 3 would lose the brake that stops the ball after the loop.
- **Hole 5:** how to put the numbers 1 to 6 on.
- **Hole 6:** are the printed stands and wedges still needed? See its page.
- **With the two routes gone,** does each team of 5 play all eight holes in 25 minutes (about 3 minutes a hole)?
- **Rules:** a stroke limit (Claude suggests 7; without one a stuck player holds everyone up); a score per player or per team; a coloured ball each; a knocked ball goes back. On hole 7, a ball stopped on the bridge.
- **Venue:** when can the team set up; the fire rules for foam and turf; is the lorry booked; do 125 × 125 boxes fit the doors and lift?
- **Not reported either way:** cups, putters, balls, scorecards, LED strips.

## Rules (team, 28 Dec; the routes were dropped 30 Dec)

- Fewest strokes wins. Players stand outside the holes.
- Ball off the course, on any hole: +1 stroke, restart the hole.
- Hole 5: strokes taken + the number of the hole the ball drops into (1 at the top, hardest, to 6).
- Teams of 5; 25 minutes to play + 5 buffer.

## Money

Budget about S$3,000–4,000. **Reported spent: S$140** (7 rolls of grass). The wood (S$474.80 for 20 sheets at the 15 Dec price, plus ≈ S$58 for the last pieces), wheels, paint and prints are here or ordered, but what they cost isn't reported.

## Where things are

| Folder | What's in it |
|---|---|
| `holes/NN-name/README.md` | One page per hole: the design, sizes, what's left, why it's like this |
| `for-the-carpenter/` | The last wood (`new-wood/`); the building manual and 3D viewer (`skeleton/`) |
| `for-the-printer/` | Every print file, settings and assembly |
| `docs/` | [Decisions and lessons](docs/decisions.md), [design rules](docs/design-rules.md), [running the night](docs/running-the-night.md), [shopping list](docs/shopping-list.md), colours, poster, slides brief, the team's deck |
| `venue/` | The room to scale, and the floor plan (Claude's proposal) |
| `tools/` | Scripts that draw the drawings from the numbers in them |
| `reference/` | The team's photos and slides, the statue's source models |

**Removed on 30 Dec to keep this lean:** everything from before 15 Dec, superseded drawings, orders and print files, the working sheets, holes 9 and 10. The last full copy is commit `e01d16a`: `git show e01d16a:STATUS.md`, or browse it on GitHub.
