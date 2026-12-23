# For the printer: every 3D print, in order

Made 22 Dec by Claude, for whoever runs the team's Bambu Lab H2C (and their Claude: paste this page into the chat with the files). A team member checks it before anyone relies on it.

**One 3MF file is one plate, already laid out.** Everything is smooth and chunky on purpose: no fine detail, and **no supports except on the statue's top piece.**

**Internal:** keep these files within the team.

## Print in this order

| # | File | Print | Plastic | Hours | Grams | Why here |
|---|---|---|---|---|---|---|
| 1 | [`hole-03-loop/hole-03-loop-1-base.3mf`](hole-03-loop/) | **2×** | PETG | 2 × 6.3 | 2 × 350 | **Start tonight.** The loop must be tested with a ball |
| 2 | `hole-03-loop/hole-03-loop-2-quarters.3mf` | 1× | PETG | 12.9 | 710 | |
| 3 | `hole-03-loop/hole-03-loop-3-pins.3mf` | 1× | PETG | 0.1 | 3 | |
| 4 | [`../holes/01-statue-of-liberty/statue/kracken-60cm/`](../holes/01-statue-of-liberty/statue/HANDOFF-printing-kracken-60cm.md): bottom, top, flame, pins | 1× each | PLA, pale green; flame yellow | 9.2 + 8.6 + 0.4 | 990 | Smoothed 22 Dec: **delete the old files.** Its top piece needs supports: follow its own page |
| 5 | [`hole-04-subway/hole-04-subway-1-pole-caps-and-flanges.3mf`](hole-04-subway/) | 1× | PLA, grey | 1.1 | 70 | |
| 6 | `hole-04-subway/hole-04-subway-2-riders.3mf` | 1× | PLA, any | 4.9 | 280 | They make hole 4 hard enough to be fun |
| 7 | `hole-04-subway/hole-04-subway-3-seated.3mf` | 1× | PLA, any | 6.8 | 350 | |
| 8 | `hole-04-subway/hole-04-subway-4-walker-and-doorway.3mf` | 1× | PLA, any | 4.5 | 260 | |
| 9 | [`hole-07-towers/hole-07-towers-1-piers.3mf`](hole-07-towers/) | 1× | PLA, stone or grey | 14.6 | 950 | Looks only: the bridge plays without them |
| 10 | `hole-07-towers/hole-07-towers-2-tops.3mf` | **2×** | PLA, stone or grey | 2 × 8.7 | 2 × 560 | |
| 11 | `hole-04-subway/hole-04-subway-5-seat-covers.3mf` | **3×** | PLA, blue (team, 23 Dec) | 3 × 3.1 | 3 × 180 | **First to drop** if time runs out: paint the plywood seats |
| 12 | `hole-04-subway/hole-04-subway-6-seat-covers-last.3mf` | 1× | PLA, the same | 3.1 | 180 | |
| – | Hole 8's eight cylinders, 110 across × 158 tall (team, 23 Dec) | wait | PLA, four colours | ≈ 14 (a guess) | ≈ 900 | **No file yet.** The queue is already tight, so the team decides first: print them, or cut 110 mm pipe |
| – | [`hole-02-wheels/hole-02-wheel-fillers-WAIT-measure-the-wheels.3mf`](hole-02-wheels/) | wait | PLA | 1.9 | 120 | Not until the real wheels are measured: then Claude re-makes the file |

**In all: about 107 h and 6.3 kg** (1.4 kg PETG, 4.9 kg PLA). From tonight (Tue 22 Dec) to Tuesday morning's play test is about 156 h, so the printer has to run about 70% of the time, Christmas Day included. If it falls behind, stop at line 8, then add 9–10.

**Where the hours come from:** a test slice in PrusaSlicer with H2C-like limits, for the 0.6 mm hotend. They lean cautious. **Bambu Studio's own slice is the real number:** note its hours and grams for each plate and send them back.

## Settings (Bambu Studio)

Start from Bambu's standard 0.30 mm profile for the **0.6 mm hotend**, then:

| | Loop | Passengers | Towers | Seat covers | Caps and flanges |
|---|---|---|---|---|---|
| Plastic | PETG | PLA | PLA | PLA | PLA |
| Wall loops | 2 | 2 | 2 | 2 | 3 |
| Sparse infill | 8%, gyroid | 10%, **lightning** | 10%, **lightning** | 12%, gyroid | 20% |
| Brim | 4 mm on the quarters | 4 mm | 4 mm | none | none |
| Supports | **off** | **off** | **off** | **off** | **off** |

- **Lightning infill matters.** It only fills under the top surfaces. With ordinary infill the towers take about 50% longer.
- **Only have a 0.4 mm hotend?** It works with 3 walls at 0.2 mm layers, but allow 1.5 to 1.8 times the time (test slices): then drop the seat covers and make the towers from plywood.
- **"Not from Bambu Lab, load geometry only":** say yes. **Convert units?** Say no: the files are in mm.
- **Don't scale, mirror, or tip anything over.** Each part already lies the way it prints best. If something needs to change, tell Claude: the tool re-makes every matching part.
- **Whole-plate files** (the four quarters, the piers) lose everything if they fail. Watch the first layers, and use the skip-object button if one part comes loose.
- **Start the tower piers on a full 1 kg spool:** that plate uses about 950 g. The loop needs two spools of PETG.
- **"Outside the printable area"?** The plates are centred so that either nozzle should reach, but that's worked out from the spec sheet, not tried. Move the whole plate a few mm; don't rotate or scale it.
- **Dry the PETG** if it's been open for a while; wet PETG strings and pops.

## What to buy to put them together

| Item | How many | For |
|---|---|---|
| 4 × 30 mm wood screws | ≈ 50 | Loop quarters to base 6 · passengers up through the floor 14 · towers up through the platform 16 · wheel fillers 6 · spares |
| 4 × 20 mm wood screws | 15 | The loop's base down into the cleats and the middle rib 12 · the statue up through its disc 3 |
| M4 × 20 bolts, nuts and washers | 9 sets | The loop's three upper joints, 3 each |
| 8 mm wooden dowel | 1.2 m, cut into 39 mm lengths | Statue 2 · towers 20 · seated passengers 4 |
| Two-part 5-minute epoxy, and superglue | 1 each | Statue, towers, seated passengers, seat covers |

All pilot holes are 3.4 mm, for 4 mm screws. Drill 4.5 mm clearance holes through the plywood.

**Finding the hidden screw holes** (passengers and towers): stand the part on paper, trace round its foot, and prick the paper through each hole. That's your drilling template.

## Putting them together

**Hole 3, the loop** (picture: `hole-03-loop/preview.png`)
1. **Test it on the floor first.** Stand both base halves end to end, joined with the two pins, and lead up to them with an offcut of the 12 mm plywood: the base is made to sit level with it.
2. Bolt the four quarters into two pairs (M4 bolts from outside, finger-tight). Each joint's cone pegs line the track up. The quarter with pegs at **both** ends is the lower one, and its foot is the end with the **unevenly** spaced pegs: they only fit the base.
3. Screw each pair's foot onto its sloping base face (3 screws), then bolt the top joint. Tighten everything once it all lines up.
4. Run a fingertip along the inside. Every joint has a hair-wide dip on purpose; sand anything that sticks **up.**
5. Check the joint between the two base halves with a fingertip: the ball starts to climb there, so it must be dead level. Shim the low side.
6. Putt a ball in on the **left** lane. It should come out on the **right.** Try soft, firm and hard, 10 each, and say how many get round. A simulation says it takes a firm putt, about 3 m/s.
7. **In the hole, the base goes in first, without the quarters:** with them on, a driver can't reach the screws. Each half sits in its notch on the cleats, two screws down each side and two into the middle rib. If it sits low, shim it up level with the road.
8. Trim the funnel's plywood walls to meet the lane's 11 cm mouth exactly, so no lip edge sticks out into the ball's way.

**Hole 4, the passengers** (picture: `hole-04-subway/preview.png`)
1. **Set the positions in the play test before screwing anyone down** (cans or boxes first, or the figures standing loose).
2. **Riders R1–R3: the pole first.** Drop it through their hand into its hole in the floor, then mark and screw the feet. The hand has only 1 mm of slack, so a rider screwed down first may miss the hole. The cap goes on last. Skip the flange on those three poles: the boots cover it.
3. Seated S1 and S2: glue the body to the legs with two dowels. The body rests on the seat cover. If the covers aren't printed, pack 4 mm under it.
4. Two screws up through the car floor into each figure's feet.

**Hole 4, the seat covers:** three on each 95 seat run, two on each 65, one half cover on each 17.5. Glue them flush with the seat's front edge. Paint the plywood first: about 2 cm shows behind and 1–2 cm at the ends.

**Hole 7, the towers** (picture: `hole-07-towers/preview.png`)
1. Dowel and epoxy the two top halves together, then the middle pier up into the joint, then the two outer piers. Build it upside down on a flat table.
2. The outer piers' plain side faces the bridge.
3. Four screws up through the platform into each outer pier, before the platform's top goes onto its ribs.
4. The small holes near the top take the main cables' cord. The ones 8 cm above the bridge take the thin rod or cord for the strings.

## Send back

For each plate: the hours and grams Bambu Studio shows, the hotend size, any warnings, and a photo of the first of each part. For the loop: does the ball get round?

## Remaking a file

Sizes come from the same numbers as the drawings, so a changed hole means re-running its tool (Claude does this):

```
pip install -r tools/requirements-3d.txt
python3 tools/make_hole03_print.py                 # also make_hole04_print.py, make_hole07_print.py
python3 tools/make_hole02_print.py 40.5 5.1 0.8    # the real wheel: across, tyre width, gap to the rail at hub height (cm)
python3 tools/make_statue.py kracken 60            # how smooth she is: SMOOTH at its top
```
