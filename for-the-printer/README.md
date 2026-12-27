# For the printer: every 3D print, in order

Made 22 Dec by Claude, checked again 24 Dec, for whoever runs the team's Bambu Lab H2C (and their Claude: paste this page into the chat with the files). A team member checks it before anyone relies on it.

**One 3MF file is one plate, already laid out.** Everything is smooth and chunky on purpose: no fine detail, and **no supports except on the statue's top piece.**

**Internal:** keep these files within the team.

## Print in this order

**27 Dec: print line 8b first** (Claude's suggestion): hole 6 is half built and its pipes can't be fixed without the stands. Then carry on from the top. The zip follows this order.

| # | File | Print | Plastic | Hours | Grams | Why here |
|---|---|---|---|---|---|---|
| 1 | [`hole-03-loop/hole-03-loop-1-base.3mf`](hole-03-loop/) | **2×** | PETG | 2 × 6.3 | 2 × 350 | **Start tonight.** The loop must be tested with a ball |
| 2 | `hole-03-loop/hole-03-loop-2-quarters.3mf` | 1× | PETG | 12.9 | 710 | |
| 3 | `hole-03-loop/hole-03-loop-3-pins.3mf` | 1× | PETG | 0.1 | 3 | |
| 4 | [`../holes/01-statue-of-liberty/statue/kracken-60cm/`](../holes/01-statue-of-liberty/statue/HANDOFF-printing-kracken-60cm.md): bottom, top, flame, pins | 1× each | PLA, pale green; flame yellow | 8.0 + 8.1 + 0.4 | 920 | Smoothed 22 Dec: **delete the old files.** Its top piece needs supports: follow its own page |
| 5 | [`hole-04-subway/hole-04-subway-1-pole-caps-and-flanges.3mf`](hole-04-subway/) | 1× | PLA, grey | 1.1 | 70 | |
| 6 | `hole-04-subway/hole-04-subway-2-riders.3mf` | 1× | PLA, any | 4.9 | 280 | They make hole 4 hard enough to be fun |
| 7 | `hole-04-subway/hole-04-subway-3-seated.3mf` | 1× | PLA, any | 6.8 | 350 | |
| 8 | `hole-04-subway/hole-04-subway-4-walker-and-doorway.3mf` | 1× | PLA, any | 4.5 | 260 | |
| ✗ | ~~[`hole-07-towers/`](hole-07-towers/), both files~~ | **don't print** | | ~~32~~ | | Hole 7's towers are plywood now (team, 23 Dec) |
| 8b | [`hole-06-pipes/hole-06-pipe-stands-and-wedges.3mf`](hole-06-pipes/) | 1× | PLA, any (the wedges brown, or painted) | 4.5 | 250 | Hole 6's crossing pipes can't be fitted without it: before Sun 27 |
| 9 | `hole-04-subway/hole-04-subway-5-seat-covers.3mf` | **3×** | PLA, blue (team, 23 Dec) | 3 × 3.1 | 3 × 180 | **First to drop** if time runs out: paint the plywood seats |
| 10 | `hole-04-subway/hole-04-subway-6-seat-covers-last.3mf` | 1× | PLA, the same | 3.1 | 180 | |
| 11 | [`hole-08-cylinders/hole-08-cylinders-2-per-plate.3mf`](hole-08-cylinders/) | **4×** | PLA, one colour a plate | 4 × 4.3 | 4 × 295 | Hole 8's eight pinball cylinders, two of each colour (two on a plate since 27 Dec: four colours on one plate would swap filament on every layer). All in one colour? Print `hole-08-cylinders.3mf` twice instead. The same parts are there as STL too, in mm. **Not needed if the wooden bumpers are made,** or cut from the leftover 110 mm pipe |
| 12 | [`hole-08-ramp/hole-08-ramp-half.3mf`](hole-08-ramp/) (or the STL, in mm) | **2×** | PLA, blue, or any and painted | 2 × 6.8 | 2 × 352 | **Only if the team wants it printed: the plan is a wooden ramp.** Made 27 Dec. Two identical halves, tall ends together where the two boxes meet, three 4 × 30 screws up through the deck into each. 2 walls, 10% lightning, no supports, no brim. Needs its own spool: 704 g |
| – | [`hole-02-wheels/hole-02-wheel-fillers-WAIT-measure-the-wheels.3mf`](hole-02-wheels/) | wait | PLA | 1.9 | 120 | Not until the real wheels are measured: then Claude re-makes the file |

**In all: about 76 h and 4.2 kg** (1.4 kg PETG, 2.8 kg PLA), or about 93 h and 5.4 kg with the cylinders. A 0.4 mm hotend takes about 1.6 times as long. If it falls behind, stop after line 8b.

**Checked 24 Dec, and again 27 Dec** (`tools/make_print_zip.py`, which also packs everything into one zip with a start-here page): every file was read back from disk. Each part is one closed solid, stands on the bed, clears its neighbours and fits what either nozzle reaches, and every plate slices for a 0.6 and a 0.4 mm hotend. The parts still fit the wood after the 23 and 24 Dec changes: pole positions, bench height, the loop's notch and the cross pieces under its screws. Rebuilding the files gave the same files. The flame needs an 8 mm brim and the statue's pins 5 mm. Not checked: Bambu Studio itself, and a real print.

**Where the hours come from:** a test slice in PrusaSlicer with H2C-like limits, for the 0.6 mm hotend. They lean cautious. **Bambu Studio's own slice is the real number:** note its hours and grams for each plate and send them back.

## Colours to buy (27 Dec, Claude's suggestion except where it says decided)

**The files carry no colour: whatever spool is loaded is the colour.** Every part is one solid colour, so load one spool, print, and change it for the next plate. No part needs a mid-print colour change.

| Spool (1 kg each) | How many | For | Grams needed |
|---|---|---|---|
| **Red PETG** (decided: nearest to Talk Of The Town, `#CF3E43`) | 2 | Hole 3's loop. **None if the wooden loop passes its test** | 1,416 |
| **Pale copper green PLA**, matt | 1 | Hole 1's statue. About 80 g spare, so no room for a failed print | 920 |
| **Warm yellow PLA** | 1 | The statue's flame; hole 4's two seated passengers, the walker and the one in the doorway | ≈ 620 |
| **Blue PLA** | 1 | Hole 4's three riders at the poles | 284 |
| **Grey PLA** | 1 | Hole 4's pole caps and flanges, hole 6's stands and wedges (paint the wedges brown), hole 2's fillers | ≈ 440 |

- **Not on the list:** hole 4's seat covers (715 g of blue; paint the plywood seats instead, they're the first to drop), and hole 8's cylinders (wood or pipe instead).
- **Never put PLA and PETG on one plate:** they need different heat.
- **Filament won't match the paint exactly.** Take a paint chip to the shop.

## Settings (Bambu Studio)

Start from Bambu's standard 0.30 mm profile for the **0.6 mm hotend**, then:

| | Loop | Passengers | Cylinders | Seat covers | Caps and flanges |
|---|---|---|---|---|---|
| Plastic | PETG | PLA | PLA | PLA | PLA |
| Wall loops | 2 | 2 | 3 | 2 | 3 |
| Sparse infill | 8%, gyroid | 10%, **lightning** | 8%, **lightning** | 12%, gyroid | 20% |
| Brim | 4 mm on the quarters | 4 mm | none | none | none |
| Supports | **off** | **off** | **off** | **off** | **off** |

- **Lightning infill matters.** It only fills under the top surfaces. Ordinary infill takes much longer.
- **Only have a 0.4 mm hotend?** It works with 3 walls at 0.2 mm layers, but allow 1.5 to 1.8 times the time (test slices): then drop the seat covers and the cylinders.
- **"Not from Bambu Lab, load geometry only":** say yes. **Convert units?** Say no: the files are in mm.
- **Don't scale, mirror, or tip anything over.** Each part already lies the way it prints best. If something needs to change, tell Claude: the tool re-makes every matching part.
- **Whole-plate files** (the four quarters) lose everything if they fail. Watch the first layers, and use the skip-object button if one part comes loose.
- **The loop needs two 1 kg spools of PETG.** Start the quarters (715 g) on a full one.
- **"Outside the printable area"?** The plates are centred so that either nozzle should reach, but that's worked out from the spec sheet, not tried. Move the whole plate a few mm; don't rotate or scale it.
- **Dry the PETG** if it's been open for a while; wet PETG strings and pops.

## What to buy to put them together

| Item | How many | For |
|---|---|---|
| 4 × 30 mm wood screws | ≈ 65 | Loop quarters to base 6 · passengers up through the floor 14 · cylinders up through the deck 32 · wheel fillers 6 · spares |
| 4 × 20 mm wood screws | 15 | The loop's base down into the cleats and the middle rib 12 · the statue up through its disc 3 |
| M4 × 20 bolts, nuts and washers | 9 sets | The loop's three upper joints, 3 each |
| 8 mm wooden dowel | 0.3 m, cut into 39 mm lengths | Statue 2 · seated passengers 4 |
| Two-part 5-minute epoxy, and superglue | 1 each | Statue, seated passengers, seat covers |

All pilot holes are 3.4 mm, for 4 mm screws. Drill 4.5 mm clearance holes through the plywood.

**Finding the hidden screw holes** (passengers and cylinders): stand the part on paper, trace round its foot, and prick the paper through each hole. That's your drilling template.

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

**Hole 6, the pipe stands and wedges:** the bridge, taxi and pipe plans, pages 6 and 7. One to four dots on a stand say which is which.

**Hole 8, the cylinders** (picture: `hole-08-cylinders/preview.png`): find their places with loose posts first, on the painted deck. Then the middle screw up through the deck, and one or two more so they can't turn.

**Hole 7, the towers: not printed any more, kept for reference** (picture: `hole-07-towers/preview.png`)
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
python3 tools/make_hole03_print.py                 # also make_hole04_print.py, make_hole08_print.py
python3 tools/make_hole02_print.py 40.5 5.1 0.8    # the real wheel: across, tyre width, gap to the rail at hub height (cm)
python3 tools/make_statue.py kracken 60            # how smooth she is: SMOOTH at its top
```
