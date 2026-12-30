# For the printer: every 3D print, in order

Made 22 Dec by Claude, checked again 24 Dec, for whoever runs the team's Bambu Lab H2C (and their Claude: paste this page into the chat with the files). A team member checks it before anyone relies on it.

**One 3MF file is one plate, already laid out.** Everything is smooth and chunky on purpose: no fine detail, and **no supports except on the statue's top piece.**

**Internal:** keep these files within the team.

## Update, 30 Dec (team): read first

- **The loop is the MIRRORED one** (settled 30 Dec: the funnel boards were nailed on mirrored, and nothing was printed yet). The original's plates are deleted: if you downloaded any, delete them, because the pieces don't fit together. The test plates 0a and 0b are the same for both. The ball goes in on the right and out on the left. A test slice warns of a sagging overhang on plate 3; the unmirrored loop, the same shape, gave none: watch that plate. **As STL too** (team asked, 30 Dec; in mm, one file a piece): `base-half` **twice** in PLA, quarters 1 to 4 once each in PETG. The 3MF plates are the same pieces, already laid out: print one or the other, not both.
- **The loop and the statue are new (30 Dec).** Delete every older loop or statue file, except the flame and its pins.
- **No screws.** The loop now clicks together and the statue twists together. The other parts are superglued down, so ignore the screw holes still in the passengers and cylinders.
- **Print the three test plates first** (0a, 0b, 0c), about 2.5 hours in all, or start them on different printers. If one doesn't fit, say how (too tight, too loose, by how much) and Claude re-makes the files.
- **Superglue holds PLA well, PETG hardly.** So the loop's base is PLA; its ring is PETG and clicks on. It doesn't hold on grass: cut the grass away and glue to the wood. Gel superglue, on sanded wood, not on loose paint.
- **Finished:** hole 4's standing passengers. The other passengers are printing.
- **Hole 6's pipes are already fixed,** so its stands and wedges may not be needed: [the test](../holes/06-pipes/README.md).

## Print in this order

| # | File | Print | Plastic | Hours | Grams | Why here |
|---|---|---|---|---|---|---|
| 0a | [`hole-03-loop/hole-03-loop-0-TEST-PETG.3mf`](hole-03-loop/) | 1× | PETG | 0.8 | 33 | **First.** Two bits of a ring joint, and a foot. The ring bits must click and not pull apart |
| 0b | `hole-03-loop/hole-03-loop-0-TEST-PLA.3mf` | 1× | PLA | 0.8 | 36 | **First.** The PETG foot must click into this socket; the flat clip into its pocket |
| 0c | [`hole-01-statue/hole-01-0-TEST-TWIST.3mf`](hole-01-statue/) | 1× | PLA | 0.8 | 49 | **First.** Drop the ring over the plug, turn it anticlockwise: it must stop firm |
| 1 | [`hole-03-loop-MIRRORED/hole-03-loop-MIRRORED-1-base.3mf`](hole-03-loop-MIRRORED/) | **2×** | **PLA**, red | 2 × 5.3 | 2 × 293 | The loop is the longest job |
| 2 | `hole-03-loop-MIRRORED/hole-03-loop-MIRRORED-2-quarters-1-and-2.3mf` | 1× | PETG, red | 7.1 | 357 | Can go on a second printer |
| 3 | `hole-03-loop-MIRRORED/hole-03-loop-MIRRORED-3-quarters-3-and-4.3mf` | 1× | PETG, red | 7.1 | 363 | Not the same as plate 2: print both |
| 4a | `hole-01-statue/hole-01-1-base.3mf` | 1× | PLA, pale green | 4.2 | 305 | **New, 30 Dec: lower and quicker** (was 6.5 h). The part balls hit: **7 wall loops** (10 with a 0.4 hotend) |
| 4b | `hole-01-statue/hole-01-2-lower.3mf` | 1× | PLA, pale green | 4.7 | 308 | |
| 4c | `hole-01-statue/hole-01-3-upper.3mf` | 1× | PLA, pale green | 8.1 | 425 | **Tree supports ON,** brim 6 |
| 4d | [`liberty-kracken-60cm-3-flame.3mf`](../holes/01-statue-of-liberty/statue/kracken-60cm/) and `-4-pins.3mf` | 1× each | PLA, yellow | 0.4 | 10 | Brim 8 and 5. Glued on with superglue |
| 5 | [`hole-04-subway/hole-04-subway-1-pole-caps-and-flanges.3mf`](hole-04-subway/) | 1× | PLA, grey | 1.1 | 70 | |
| 6 | `hole-04-subway/hole-04-subway-2-riders.3mf` | 1× | PLA, any | 4.9 | 280 | They make hole 4 hard enough to be fun |
| 7 | `hole-04-subway/hole-04-subway-3-seated.3mf` | 1× | PLA, any | 6.8 | 350 | |
| 8 | `hole-04-subway/hole-04-subway-4-walker-and-doorway.3mf` | 1× | PLA, any | 4.5 | 260 | |
| 8b | [`hole-06-pipes/hole-06-pipe-stands-and-wedges.3mf`](hole-06-pipes/) | 1× | PLA, any (the wedges brown, or painted) | 4.5 | 250 | Maybe not needed: the pipes are fixed (30 Dec) |
| 9 | `hole-04-subway/hole-04-subway-5-seat-covers.3mf` | **3×** | PLA, blue (team, 23 Dec) | 3 × 3.1 | 3 × 180 | **First to drop** if time runs out: paint the plywood seats |
| 10 | `hole-04-subway/hole-04-subway-6-seat-covers-last.3mf` | 1× | PLA, the same | 3.1 | 180 | |
| 11 | [`hole-08-cylinders/hole-08-cylinders-2-per-plate.3mf`](hole-08-cylinders/) | **4×** | PLA, one colour a plate | 4 × 4.3 | 4 × 295 | Hole 8's eight pinball cylinders, two of each colour (two on a plate since 27 Dec: four colours on one plate would swap filament on every layer). All in one colour? Print `hole-08-cylinders.3mf` twice instead. The same parts are there as STL too, in mm. **These are the ones that go in** (team, 28 Dec), not wood |
| – | [`hole-02-wheels/hole-02-wheel-fillers-WAIT-measure-the-wheels.3mf`](hole-02-wheels/) | wait | PLA | 1.9 | 120 | Not until the real wheels are measured: then Claude re-makes the file |

**The loop is about 25 h, the statue about 18.** Loop with its tests: one printer 26 h, two 15 h, four 8 h. With what's left of the passengers, and the cylinders (17 h), that is more than one printer can do before Thursday 5:30 pm. A 0.4 mm hotend takes about 1.6 times as long. If it falls behind, drop the seat covers first.

**Checked by computer, 30 Dec:** every part is one closed solid, fits the bed and slices for the 0.6 mm hotend. The loop's joints fit, hold when pulled 1 mm, and slide together freely; the statue's go in, turn and lock. A fresh reviewer tried to break both; its four blockers are fixed. **Not checked: a real print, or Bambu Studio itself.**

**Where the hours come from:** a test slice in PrusaSlicer with H2C-like limits, for the 0.6 mm hotend. They lean cautious. **Bambu Studio's own slice is the real number:** note its hours and grams for each plate and send them back.

## Colours to buy (27 Dec, Claude's suggestion except where it says decided)

**The files carry no colour: whatever spool is loaded is the colour.** Every part is one solid colour, so load one spool, print, and change it for the next plate. No part needs a mid-print colour change.

| Spool (1 kg each) | How many | For | Grams needed |
|---|---|---|---|
| **Red PETG** (decided: nearest to Talk Of The Town, `#CF3E43`) | 1 | Hole 3's ring | ≈ 745 |
| **Red PLA** | 1 | Hole 3's base | ≈ 590 |
| **Pale copper green PLA**, matt | 2 | Hole 1's statue and base | ≈ 1,040 |
| **Warm yellow PLA** | 1 | The statue's flame; hole 4's two seated passengers, the walker and the one in the doorway | ≈ 620 |
| **Blue PLA** | 1 | Hole 4's three riders at the poles | 284 |
| **Grey PLA** | 1 | Hole 4's pole caps and flanges, hole 6's stands and wedges (paint the wedges brown), hole 2's fillers | ≈ 440 |

- **Not on the list:** hole 4's seat covers (715 g of blue; paint the plywood seats instead, they're the first to drop). Hole 8's cylinders are printed (28 Dec) and need their own filament, about 1.2 kg, in the four colours chosen.
- **Never put PLA and PETG on one plate:** they need different heat.
- **Filament won't match the paint exactly.** Take a paint chip to the shop.

## Settings (Bambu Studio)

Start from Bambu's standard 0.30 mm profile for the **0.6 mm hotend**, then:

| | Loop | Statue | Passengers | Cylinders | Seat covers | Caps and flanges |
|---|---|---|---|---|---|---|
| Plastic | base PLA, ring PETG | PLA | PLA | PLA | PLA | PLA |
| Wall loops | 2 | base **7**, the rest 3 | 2 | 3 | 2 | 3 |
| Sparse infill | 10%, **lightning** | 10% **lightning**; upper piece gyroid | 10%, **lightning** | 8%, **lightning** | 12%, gyroid | 20% |
| Brim | 4 mm on the quarters | 6 mm on the upper piece | 4 mm | none | none | none |
| Supports | **off** | **tree, on the upper piece only,** not "on build plate only" | **off** | **off** | **off** | **off** |

- **Lightning infill matters.** It only fills under the top surfaces. Ordinary infill takes much longer.
- **Only have a 0.4 mm hotend?** It works with 3 walls at 0.2 mm layers, but allow 1.5 to 1.8 times the time (test slices): then drop the seat covers and the cylinders.
- **"Not from Bambu Lab, load geometry only":** say yes. **Convert units?** Say no: the files are in mm.
- **Don't scale, mirror, or tip anything over.** Each part already lies the way it prints best. If something needs to change, tell Claude: the tool re-makes every matching part.
- **Watch the first layers.** On a plate with two parts, use the skip-object button if one comes loose.
- **"Outside the printable area"?** The plates are centred so that either nozzle should reach, but that's worked out from the spec sheet, not tried. Move the whole plate a few mm; don't rotate or scale it.
- **Dry the PETG** if it's been open for a while; wet PETG strings and pops.

## What to buy to put them together

| Item | How many | For |
|---|---|---|
| Gel superglue | several tubes | Everything that is stuck down |
| 8 mm wooden dowel | 0.2 m, cut into 39 mm lengths | Seated passengers 4 |

## Putting them together

**With pictures, to print or open on a phone: [`MiniGolf-Print-Assembly.pdf`](MiniGolf-Print-Assembly.pdf)** (7 pages, cm, 31 Dec): joining each print, where it goes, gluing it down. Tool: `tools/make_print_assembly.py`.

**Hole 3, the loop** ([picture](hole-03-loop/preview.png), of the unmirrored loop). No tools.
1. **Write its number on each part as it comes off the plate** (Bambu Studio lists the names). Quarters 1 and 4 are the same part; 2 has clips at both ends; the one left is 3. A wrong quarter clicks into the base too, and doesn't come out again. Clean strings and blobs out of every socket.
2. Push quarter 1 down into one base half until it **clicks,** then quarter 2 onto it. Do the same with quarter 4 and quarter 3 on the other half. Check: each joint's barbs show in its windows.
3. **Before any glue,** lay both halves on a flat floor and push them together along the road. The base and the top click together.
4. Run a fingertip along the track. Every joint dips a hair on purpose; sand anything that sticks **up.**
5. **Test it on the floor before gluing:** ball in on the **right** lane, out on the **left.** Soft, firm and hard, 10 each. A simulation says it takes a firm putt, about 3 m/s.
6. Set it on the two stools, level with the road, and put the funnel to it. Glue the base down last, after 20 balls, keeping glue off the clips. **[Build sheet: loop, stools and funnel](../holes/03-loop/MiniGolf-Loop-and-Funnel.pdf)** (swap its left and right).
- **To take a joint apart:** press the barbs in through the windows with a flat screwdriver. The two feet in the base have no windows: they don't come out again.

**Hole 1, the statue** ([picture](hole-01-statue/preview.png)). No pipe, no screws.
1. Take the supports off the upper piece and clean out its socket.
2. Put a few drops of superglue on the base's plug, drop her lower half over it, and turn her **anticlockwise** (seen from above) until it stops. Same for the upper half. You have a few seconds, so try it dry first.
3. Superglue on the tablet's corner and the flame.
4. Cut a circle of grass, 16.2 cm across, out of the middle of the island and sand the wood. Glue the base down with gel superglue all over its underside. She faces the tee.
- Put the credit sign at the hole (the licence needs it): [hole 1](../holes/01-statue-of-liberty/README.md).

**Hole 4, the passengers** (picture: `hole-04-subway/preview.png`)
1. **Set the positions in the play test before gluing anyone down** (cans or boxes first, or the figures standing loose).
2. **Riders R1–R3: the pole first.** Drop it through their hand into its hole in the floor, then glue the feet. The hand has only 1 mm of slack, so a rider glued down first may miss the hole. The cap goes on last. Skip the flange on those three poles: the boots cover it.
3. Seated S1 and S2: glue the body to the legs with two dowels. The body rests on the seat cover. If the covers aren't printed, pack 4 mm under it.
4. Superglue under each figure's feet, on sanded paint. They get knocked: test one with a push.

**Hole 4, the seat covers:** three on each 95 seat run, two on each 65, one half cover on each 17.5. Glue them flush with the seat's front edge. Paint the plywood first: about 2 cm shows behind and 1–2 cm at the ends.

**Hole 6, the pipe stands and wedges:** the bridge, taxi and pipe plans, pages 6 and 7. One to four dots on a stand say which is which.

**Hole 8, the cylinders** (picture: `hole-08-cylinders/preview.png`): find their places with loose posts first, on the painted deck. Then superglue them down on sanded paint (team, 30 Dec). Paint is the weak point: sand to the wood under each one.

## Send back

For each plate: the hours and grams Bambu Studio shows, the hotend size, any warnings, and a photo of the first of each part. For the loop: does the ball get round?

## Remaking a file

Sizes come from the same numbers as the drawings, so a changed hole means re-running its tool (Claude does this):

```
pip install -r tools/requirements-3d.txt
python3 tools/make_hole03_print.py --mirror        # the mirrored loop, 3MF and STL
python3 tools/make_hole03_print.py                 # its test plates (and the original loop: delete its plates 1 to 3 again); also make_hole04_print.py, make_hole08_print.py
python3 tools/make_hole02_print.py 40.5 5.1 0.8    # the real wheel: across, tyre width, gap to the rail at hub height (cm)
python3 tools/make_statue.py kracken 60            # how smooth she is: SMOOTH at its top
```
