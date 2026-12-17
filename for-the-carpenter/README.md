# For the carpenter: the plywood order and every cut (16 Dec)

All sizes in cm. This folder is what you hand the cutter or carpenter. **Only cut a hole whose status says so.**

- `all-holes.png`: the order, then every hole's cutting diagram on one picture.
- `hole-01-cutting.png`, `hole-02-cutting.png`, `hole-05-cutting.png`, `hole-06-cutting.png`, `hole-07-cutting.png`: one diagram per hole, showing where each piece sits on each sheet.
- **Made by** `tools/make_cut_list.py` (the combined picture) and each hole's tool. When a hole's design changes, re-run its tool, update this file, then re-run `make_cut_list.py`.

## The order

| Hole | 12 mm sheets | 3.6 mm sheets | S$ (incl. GST) | Status |
|---|---|---|---|---|
| 1 Statue of Liberty | 2 | 1 | 59.23 | **Settled: cut now** |
| 2 Bike wheels | 4 | – | 94.96 | **Settled: cut now** (the slots at home, after measuring the wheels) |
| 5 Arcade Board | 2 | 1 | 59.23 | **Settled 17 Dec: cut now** |
| 6 Pipes | 4 | – | 94.96 | **Do not cut:** round 3, superseded by round 4 (17 Dec), which needs a new cut list (`holes/06-pipes/README.md`) |
| 7 Bridge | 2 | – | 47.48 | **Build OK'd 17 Dec: cut after the tape test** (5 minutes; it sets the bridge's width, which changes D1, D3, T5 and G5). Half a sheet spare |
| **Total** | **14** | **2** | **355.86** | |

- **Holes 3, 4, 8, 9 and 10 have no cut list yet** (see `STATUS.md`).
- **Sheets:** 122 × 244. Prices are from Sing Mah Hup Kee's list (1078 Eunos Ave 6, the team member's screenshot of 15 Dec): 12 mm S$23.74, 3.6 mm S$11.75.
- **Cutting:** the team has its own contact to cut the wood (17 Dec). Hand them this folder: every hole's cutting diagram and parts list. Still to confirm with them: do they supply the plywood or do we buy it and bring it, and do they also cut the curves, circles and holes, or only the straight cuts?
- **The shop makes the straight cuts:** squares, strips and rectangles. Ask the price a cut.
- **At home:** circles, curves, diagonals, short trims and holes.
- **Saw allowance:** 0.3 cm between parts (0.4 on hole 5's diagram).

## Hole 1, Statue of Liberty: settled, cut now

**Sheet 1-A, 12 mm**

| Part | Size | Qty | Notes |
|---|---|---|---|
| A1 island top | 122 × 122, then a ⌀ 120 circle with a straight 60 edge | 1 | The shop cuts the square; the circle is cut at home (string compass and jigsaw) |
| A2, A3 island ribs | 110 × 8.8 | 2 | Run along the hole, 15 either side of the centre |
| A4, A5 island ribs | 79 × 8.8 | 2 | 45 either side of the centre |
| A6 block | 28.8 × 8.8 | 1 | Between the two middle ribs, under the statue |
| A7 ramp top | 76 × 60 | 1 | Trim to fit; its low end rests on the floor against the lane base |
| A8 ramp walls | One 75 × 31.2 piece, cut on the diagonal at home | 2 | Trapezoids: 75 long, 11.2 tall at the foot, 20 at the island |
| A9, A10 ramp ribs | 75 × 8.8, each cut on the diagonal at home | 3 (+1 spare) | Right triangles; they stand on the floor |
| Bumper discs | ⌀ ≈ 15, to fit inside the 160 mm PVC pipe | 2 | From A's spare |

**Sheet 1-B, 12 mm:** B1 lane base 150 × 62.4 (1); B3, B4 side rails 148.8 × 10 (2); B5 back rail 62.4 × 10 (1). Spare: a 94 × 62 piece and a 244 × 39 strip.

**Sheet 1-C, 3.6 mm:** C1–C3 island band, 122 × 10, cut across the sheet (3; 314 needed round the island; test-bend one in the shop). Spare: about 85%.

**Shop cuts:** the 122 × 122 square; the 8.8 and 10 cm strips; the lane base 150 × 62.4; the ramp top 76 × 60; the 75 × 31.2 piece; the band strips.

## Hole 2, Bike wheels: settled, cut now

Version 3 (16 Dec): whole 16-inch wheels stand on the floor through slots in the deck, with about a quarter of each wheel below the grass. Four modules, each a hollow box: a 122 × 121.8 top on four 8.8 cm ribs, with 10 cm rails on top. The surface is 10 above the floor, the same as hole 1's island.

**Sheets 2-A and 2-B, 12 mm:** each cut once across the middle, giving 4 module tops of 122 × 121.8.
- At home: four wheel slots, 37 × 6 (jigsaw); positions on `hole-02-cutting.png`. Measure the real wheels first: the slot is the wheel's width where it meets the grass, plus 1, by the tyre's width, plus 0.6.
- The cup hole goes in the fourth top: ⌀ 11.1, centre 61 from each long edge and 46 from the far end.

**Sheet 2-C, 12 mm:** cut across the middle. Rip the left half into 10 cm strips and the right half into 8.8 cm strips.

**Sheet 2-D, 12 mm:** cut across the middle. Rip one half into 8 strips of 8.8 cm; the other half is spare for other holes.

| Part | Size | Qty | Notes |
|---|---|---|---|
| Side rails | 121.8 × 10 | 8 | Two per module, on top of the long edges |
| End rails | 119.6 × 10 | 2 | 10 cm strips trimmed; modules 1 and 4 |
| Splice plates | 20 × 8 | 6 | From the leftover strip; across each joint, outside the rails |
| Edge ribs | 121.8 × 8.8 | 8 | Two per module, under the long edges |
| Inner ribs | 121.8 × 8.8 | 4 | Modules 2 and 3 |
| Inner ribs, short | 120.6 × 8.8 | 4 | Modules 1 and 4, leaving room for the end caps |
| End caps | 119.6 × 8.8 | 2 | Close the hollow at the two ends |
| Wheel guides | 34 × 8.8 | 8 | Two per wheel, under the top, one on each side of its slot, 6 apart |

- **The inner ribs move from module to module, so none crosses a wheel.** Their left faces, measured from the left edge as seen from the tee, are:
  - module 1: 52 and 88;
  - module 2: 30 and 91;
  - module 3: 46 and 76;
  - module 4: 40 and 80.8.

**Shop cuts:** 4 cuts across the middle, 10 rips at 10 cm, and 21 rips at 8.8 cm. Spare: a half sheet, part of another, and one 10 cm strip.

## Hole 5, Arcade Board: settled, cut now

Two modules: a run-up and a ramp box. `hole-05-cutting.png` shows where each part sits on the three sheets; the curve and hole positions are on `holes/05-arcade-board/plan.png`.

| ID | Part | mm | Size | Qty | Notes |
|---|---|---|---|---|---|
| 1A | Run-up base | 12 | 106.2 × 82.4 | 1 | Flat on the floor. The last 4 is notched to 80 wide: a tongue under the ramp skin |
| 1B | Run-up rails | 12 | 102.2 × 10.4 | 2 | On the base's edges, glued and screwed from below every 15 |
| 1C | Back rail (tee end) | 12 | 80 × 10.4 | 1 | Between the run-up rails |
| 1D | Run-up skin | 3.6 | 101.0 × 80 | 1 | Glued to the base between the rails |
| 2A | Side boards | 12 | 151.2 × 37.5 | 2 | 11.6 high at the joint, 37.5 at the top: a nested pair on the diagonal, cut at home |
| 2B | Cross ribs | 12 | 80 wide; 4.0, 11.4, 16.6 and 25.7 high (ribs at 20, 55.5, 80.5 and 124.4 up the slope) | 4 | Stand on the floor; square top edge |
| 2C | Ramp deck | 12 | 109.2 × 80 | 1 | On the ribs, between the side boards |
| 2D | Curve formers | 12 | 27.2 × 4.5 | 6 | Top edge from the offsets on the plan sheet, cut at home; about 15 apart |
| 2F | Gutter floor | 12 | 80 × 12 | 1 | Felt on top |
| 2G | Gutter cleats | 12 | 12 × 3 | 2 | Under the gutter floor |
| 2H | Sign | 12 | 98 × 80 | 1 | Arched top (18 rise), cut at home |
| 2J | Ramp skin | 3.6 | 141.7 × 80 | 1 | One piece over the formers and the deck; cut 1 long, trim at the gutter |
| 3A | Cup box sides | 12 | 6 high | 24 | Four per box, all six the same: 12.1, 12.1, 14.5, 14.5 (every hole is ⌀ 11.1) |
| 3B | Cup box bottoms | 3.6 | The box's outside size | 6 | 1 cm foam inside each |

**The holes, at home:**
- **Deck:** six holes, each 1 cm wider than its finished size (jigsaw).
- **Skin:** six ⌀ 11.1 holes, all with the 111 mm hole saw. The layout copies the team's reference photo (16 Dec): positions in `holes/05-arcade-board/plan.png`.

## Hole 6, Pipes: wait for the team's OK on the build

Diagram: `hole-06-cutting.png`. Build: `holes/06-pipes/build.png`. **All 12 mm, every part a rectangle,** so the shop can cut them all.

- **Six modules:** D1 tee deck and D2 leg 1 deck (60 × 100 each), D3 corner deck (90 × 60), BX the pipe box (70 × 60), G1 and G2 the green (85 × 60 each). Decks 24 high, green 10, box 37; side boards are the rails (10 above the surface).
- **The parts** (cm): side boards 1A 101.2 × 34 (2), 2A 100 × 34 (2), 3A 60 × 34, 3B 30 × 34, 3C bank 45 × 34 (trim to fit), 3D 28.8 × 34, 5A 85 × 20 (2), 6A 86.2 × 20 (2); end rails 1B 60 × 34, 6B 60 × 20; tops 1C, 2C 60 × 100, 3E 90 × 60, 5C, 6C 60 × 85; ribs 60 × 22.8 (9: 1D, 2D, 3F) and 60 × 8.8 (6: 5D, 6D); box 4A sides 70 × 37 (2), 4B front 60 × 37, 4C far wall 60 × 21, 4D floor 60 × 69.2 (bevel both ends), 4E lid 62.4 × 70, 4F cleats 60 × 3 (4); tray 7A 32.4 × 32.4, 7B 32.4 × 8 (2), 7C 30 × 8, 7D back board 30 × 20.
- **At home:** the 30 × 30 corner off 3E, the bevels on 3C, three 111 mm mouths in 4B, the 111 mm cup hole in 5C, and the Wrong Way slot in the outer 4A (mark it round the pipe, about 19 × 11, then open its downstream edge 2–3 cm).

## Hole 7, Bridge: OK'd 17 Dec; cut after the tape test

The tape test (`holes/07-bridge/working-sheet.md` §3.2) sets the bridge's width. At 25 the sizes below stand; at another width, re-run `tools/make_hole07_build.py` first (D1, D3, T5 and G5 change).

Diagram: `hole-07-cutting.png`. Build: `holes/07-bridge/build.png`. **All 12 mm, every part a rectangle.**

- **Tee platform (Brooklyn):** T1 top 70 × 80; T2 side rails 71.2 × 20.8 (2); T3 back rail 80 × 20.8; T4 ribs 80 × 8.8 (3); T5 front rails 19.5 × 10.8 (2).
- **Goal platform (Manhattan):** G1 top 110 × 100; G2 side rails 111.2 × 20.8 (2); G3 back rail 100 × 20.8; G4 ribs 100 × 8.8 (4); G5 front rails 29.5 × 10.8 (2).
- **Bridge:** D1 deck 180 × 25 (one piece); D2 ribs 180 × 9.6 (2); D3 spacers 22.6 × 9.6 (3). **Cut the bridge ribs last,** to the measured grass top less the deck (plywood sold as 12 mm is often 11.5).
- **At home:** the 111 mm cup hole in G1, 55 from its front edge on the centre line.
- **Sheet 1** is filled to 121.2 of its 122 cm height: measure the real sheets first.

## Bought with the wood (same trip if possible)

- **Hole 1:**
  - 10 cm of 160 mm PVC pipe;
  - a 110 mm uPVC offcut;
  - two flat steel mending plates;
  - grass, lawn edging and blue felt or carpet.
- **Hole 2:**
  - 10 cm of 110 mm uPVC and a 3.6 cm foam pad;
  - 100, 40 and 25 mm screws;
  - ≈ 6 m² of grass and carpet tape;
  - four whole 16-inch wheels (Shopee), and three small printed fillers.
- **Hole 5:**
  - screws, panel pins and PVA glue;
  - 4 angle brackets, 8 M6 bolts and 2 mending plates;
  - felt and 1 cm EVA foam;
  - non-slip rug underlay;
  - paint and varnish.
- **Hole 6:**
  - about 1.6 m of 110 mm uPVC (two open channels, the closed Wrong Way pipe, the cup sleeve);
  - ≈ 3.1 m² of 8 mm grass and carpet tape (join pieces mid-module, not over a joint);
  - 8 M6 × 50 bolts, 2 mending plates, 30 mm screws, PVA glue;
  - 1 cm EVA foam and a 4.4 cm foam pad (the cup); paint for the subway sign.
- **Hole 7:**
  - 10 cm of 110 mm uPVC and a 4.4 cm foam pad (the cup);
  - one 1 × 2 m piece of 8 mm grass (the goal needs the roll's full 1 m width: check it);
  - blue felt 180 × 130 and floor tape; about 4.4 m of 10 cm lawn edging. With hole 1's 5.2 m that's 9.6 m of a 10 m roll: buy a second roll;
  - 4 L-brackets for the bridge ends, metallic grey and stone grey paint, cord, two battery LED strings.
- **Shared:** the 111 mm hole saw (holes 1, 2, 5, 6 and 7).
