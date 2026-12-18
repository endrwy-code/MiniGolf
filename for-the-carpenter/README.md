# For the carpenter: the plywood order and every cut (16–17 Dec)

**For the cutter (18 Dec): [`MiniGolf-Cut-List-by-Hole.pdf`](cutter-sheets/MiniGolf-Cut-List-by-Hole.pdf)**: finished piece sizes in mm, hole by hole 1–8, then the shapes and holes, then the colour-coded layouts (made by `tools/make_cut_list_by_hole.py`). **Rev 10 for holes 1–8 (18 Dec)** · [34-page cutter PDF](cutter-sheets/MiniGolf-1-8-Cutter-Rev10.pdf): Rev 08 with **B1–B6 replaced** after hole 7 changed, plus **12 shapes-and-holes pages: the cutter cuts every hole and shape, no curves**. Page 2 says what changed. **Use Rev 10 only.** Add B7 and B8 once to the original 1–7 order. Total 17 × 12 mm and 2 × 3.6 mm including one thin spare, S$427.08 plywood only. Measure stock and test the prototype before release. The earlier 15 + 2 proposal covers holes 1–7 only. **Print one PDF for the cutter, never both:** sheets A1–B6 appear in both this PDF and `cutter-sheets.pdf`. Its sizes are in mm. Hole 8's build sheets alone: [`holes/08-midnight-pinball/`](../holes/08-midnight-pinball/README.md).

**The whole order, colour-coded by hole (18 Dec):** [`colour-coded-order.png`](colour-coded-order.png) shows all 19 sheets, every piece in its hole's colour (teal 1 · green 2 · red 3 · blue 4 · orange 5 · yellow 6 · purple 7 · pink 8), with how many pieces each hole has: [`colour-coded-order.md`](colour-coded-order.md). The same colours are now on `combined-cutting-A/B.png` and the cutter sheets. **Buy 17 × 12 mm + 2 × 3.6 mm (one an uncut spare), S$427.08; no other thickness.** 341 parts in 12 mm and 14 in 3.6 mm; 278 pieces off the saw.

## Earlier reference for holes 1–7

All sizes in cm. This folder is what you hand the cutter or carpenter. **Only cut a hole whose status says so.**

**Proposal (17 Dec), waiting for the team's OK: cut holes 1–7 as one combined order,** `combined-order.md`, `combined-cutting-A.png` and `combined-cutting-B.png` (made by `tools/make_combined_cut_list.py`). Every hole's pieces are nested together, so one hole's spare holds another's parts: **15 × 12 mm + 2 × 3.6 mm (one a spare), S$379.60, instead of the 18 + 2 (S$450.82) below,** in two batches: A (holes 1, 2, 5 and 6: 9 × 12 mm + the 3.6 mm sheets) first, B (holes 3, 4 and 7: 6 × 12 mm) after hole 3's loop test. It has the same pieces as the per-hole diagrams; the hole 1 band is cut in four pieces instead of three, and hole 6's 3.6 mm false floor and the small offcut parts are now planned on the sheets. Label every piece hole·part (for example 2·E3) as it comes off the saw, and keep every offcut. The shop cuts the strips and every piece 25 cm or longer; the small pieces come as labelled strips, cut at home. The per-hole diagrams below stay the build reference: they show which pieces make each hole.

- **`cutter-sheets/cutter-sheets.pdf`: print this for the cutter** (17 Dec). The combined order as shop drawings, in mm: a cover page (the order, notes for the cutter, the sheet index), then one A4 page per sheet: the layout to scale with every piece's mark and size, strips numbered S1, S2 … with their widths, the cutting sequence (rip → cross-cut → rip/trim) and the parts list. The same pages as PNGs in `cutter-sheets/`. Made by `tools/make_cutter_sheets.py` from `make_combined_cut_list.py`; re-run it after that one.
- `all-holes.png`: the order, then every hole's cutting diagram on one picture.
- `hole-01-cutting.png`, `hole-02-cutting.png`, `hole-03-cutting.png`, `hole-04-cutting.png`, `hole-05-cutting.png`, `hole-06-cutting.png`, `hole-07-cutting.png`: one diagram per hole, showing where each piece sits on each sheet.
- **Made by** `tools/make_cut_list.py` (the combined picture) and each hole's tool. When a hole's design changes, re-run its tool, update this file, then re-run `make_cut_list.py`.

## The order, hole by hole (if the combined order isn't used)

| Hole | 12 mm sheets | 3.6 mm sheets | S$ (incl. GST) | Status |
|---|---|---|---|---|
| 1 Statue of Liberty | 2 | 1 | 59.23 | **Settled.** Combined order: batch A |
| 2 Bike wheels | 4 | – | 94.96 | **Settled.** Batch A (the slots at home, after measuring the wheels) |
| 3 Loop | 2 | – | 47.48 | **Settled 17 Dec.** Cut after the loop test (combined order: batch B). Module tops 173 and 159 long |
| 4 Subway Car | 3 | – | 71.22 | **Settled 17 Dec.** Batch B. Modules 121.2, 120, 121.2 long |
| 5 Arcade Board | 2 | 1 | 59.23 | **Settled 17 Dec.** Batch A |
| 6 Pipes | 3 | – | 71.22 | **Build OK'd 17 Dec, with the four play fixes.** Batch A (greens 126 long) |
| 7 Bridge | 2 | – | 47.48 | **Build OK'd 17 Dec; bridge 20 wide (17 Dec).** Combined order: batch B. Half a sheet spare |
| **Total** | **18** | **2** | **450.82** | |

- **Holes 8, 9 and 10 have no cut list yet** (see `STATUS.md`).
- **Sheets:** 122 × 244. Prices are from Sing Mah Hup Kee's list (1078 Eunos Ave 6, the team member's screenshot of 15 Dec): 12 mm S$23.74, 3.6 mm S$11.75.
- **Cutting:** the team has its own contact to cut the wood (17 Dec). Hand them this folder: every hole's cutting diagram and parts list. Still to confirm with them: do they supply the plywood or do we buy it and bring it, and do they also cut the curves, circles and holes, or only the straight cuts?
- **The shop makes the straight cuts:** squares, strips and rectangles. Ask the price a cut.
- **At home:** circles, curves, diagonals, short trims and holes.
- **Saw allowance:** 0.3 cm between parts (0.4 on hole 5's diagram).

## Hole 1, Statue of Liberty: settled (batch A)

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

## Hole 2, Bike wheels: settled (batch A)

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

## Hole 3, Loop: settled (batch B, after the loop test)

Two modules, each a hollow box: a 60.85-wide top on three 8.8 cm ribs (two at the edges, one down the middle), with 10 cm rails on top. The surface is 10 above the floor. **Module 1 is 173.2 long and module 2 is 159.2,** so the only seam sits under the loop. Measure the car.

**Sheet 3-A, 12 mm:** rip down the middle (two strips of 60.85); cut A1 (173.2) from one and A2 (159.2) from the other.
- At home: a 23 × 27 notch in each top at the joint end, centred across. The loop's two printed base halves sit in it, flush with the road, on cleats screwed under the notch edges and on the middle rib.
- Cup hole in A2: ⌀ 11.1, centre 140 from the joint edge and 47.4 from the left edge (as seen from the tee).
- Taxi blanks: four 30 × 10 from the offcut, glued in pairs (24 mm). Cut the taxi shapes at home, solid down to the road (no gap under the body).

**Sheet 3-B, 12 mm:** rip into six 8.8 strips and four 10 strips; cut each at its module's length.

| Part | Size | Qty | Notes |
|---|---|---|---|
| Ribs | 173.2 × 8.8 (module 1), 159.2 × 8.8 (module 2) | 3 each | Edges and middle. Trim the middle ones 2.4 short, to fit between the end caps |
| End caps | 58.45 × 8.8 | 4 | The two ends and both sides of the joint, between the edge ribs |
| Side rails | 173.2 × 10, 159.2 × 10 | 2 each | On top of the long edges |
| End rails | 58.45 × 10 | 2 | Tee end and far end, between the side rails |
| Funnel walls | ≈ 48 × 10 and ≈ 54 × 10 | 1 each | Ends cut to the angle at home (`holes/03-loop/plan.png`) |
| Splice plates | 20 × 8.8 | 2 | Across the joint, outside the rails |
| Cleats | ≈ 27 × 4 | 4 | From the spare strip; under the notch edges |

**Shop cuts:** 1 rip and 2 cross-cuts on A; 9 rips on B, then a cross-cut on each strip. Spare: about a third of A and a 26 cm strip of B.

## Hole 4, Subway Car: settled (batch B)

3 sheets of 12 mm, every part a rectangle. Diagram and part list: `hole-04-cutting.png` (made by `tools/make_hole04_build.py`). Floor decks 120 × 60 (3), side walls 121.2 × 35 (4) and 120 × 35 (2), end walls 60 × 35 (2), ribs 60 × 8.8 (11), seat parts 9 and 8.8 wide in 17.5, 65 and 95 lengths, door boards 25 × 10 (4) and 12.5 × 10 (8), pole feet 8 × 8 (30). At home: the 111 mm cup hole and six 20 mm pole holes.

## Hole 5, Arcade Board: settled (batch A)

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

## Hole 6, Pipes (round 4): build OK'd 17 Dec, with the four play fixes

Diagram: `hole-06-cutting.png`. Build: `holes/06-pipes/build.png`. **All 12 mm, every part a rectangle.** Round 3's cut list is gone.

- **Four modules:** D1 tee deck 60 × 120 (top 24), BX pipe box 60 × 70 (37 tall), G1 and G2 the green, 125 × 60 each (top 10).
- **The parts** (cm): tee deck 1A sides 121.2 × 34.8 (2), 1B back rail 60 × 34.8, 1C top 60 × 120, 1D ribs 60 × 22.8 (3); box 4A sides 70 × 37 (2), 4B front 60 × 37, 4C far wall 60 × 37, 4D floor 60 × 67.8, 4E lid 62.4 × 70, 4G stop board 21.5 × 12; green 5A 95 × 20.8, 5B 30 × 20.8, 5C bevel 45 × 20.8 (trim), 5D 63.8 × 20.8, 5E top 125 × 60, 5F ribs 60 × 8.8 (4), 5G rib 58.8 × 8.8, 6A sides 126.2 × 20.8 (2), 6B end rail 60 × 20.8, 6C top 125 × 60, 6D ribs 60 × 8.8 (4); 7A wall 36 × 10.8, 7B kicker 17 × 10.8, 7C bank 31.1 × 10.8. From offcuts: cleats and cradles (4F), the bank's back (7D, 22 × 10.8), and the funnel wedges: 7E, 8 triangles 10 wide × 12 deep, and 7F, 8 right triangles 8 × 12 (4 layers glued into each of 4 wedges, 4.8 tall; screwed to the box's front wall, 4B).
- **At home:** the 30 × 30 corner off 5E, trim 5C and 7C to fit, three 111 mm mouths in 4B (bottoms at 24), the far wall's three arches 14 × 10 (from 10.8 up), and the 111 mm cup hole in 6C.

## Hole 7, Bridge: bridge 20 wide; no river, one width 82.4 (18 Dec)

The bridge is 20 wide (team member, 17 and 18 Dec). Since 18 Dec there's no river: the whole hole is 82.4 wide, and two side boards S1 run between the platforms. The sizes below are for that.

Diagram: `hole-07-cutting.png`. Build: `holes/07-bridge/build.png`. **All 12 mm, every part a rectangle.**

- **Tee platform (Brooklyn):** T1 top 70 × 80; T2 side rails 71.2 × 20.8 (2); T3 back rail 80 × 20.8; T4 ribs 80 × 8.8 (3); T5 front rails 22 × 10.8 (2).
- **Goal platform (Manhattan):** G1 top 110 × 80; G2 side rails 111.2 × 20.8 (2); G3 back rail 80 × 20.8; G4 ribs 80 × 8.8 (4); G5 front rails 22 × 10.8 (2).
- **Side boards (18 Dec):** S1 180 × 20.8 (2): they stand on the floor between the platforms, in line with their side rails, and catch a ball that falls off the bridge.
- **Bridge (20 wide, 17 Dec):** D1 deck 180 × 20 (one piece); D2 ribs 180 × 9.6 (2); D3 spacers 17.6 × 9.6 (3). Front rails: T5 22 × 10.8 (2), G5 22 × 10.8 (2). **Cut the bridge ribs last,** to the measured grass top less the deck (plywood sold as 12 mm is often 11.5).
- **At home:** the 111 mm cup hole in G1, 55 from its front edge on the centre line.
- **Two sheets, laid out by hand** (`hole-07-cutting.png`): sheet 1 is filled to 121.6 of its 122 height, so measure the real sheets first. In the combined order the pieces sit on B2–B6.

## Hole 8, Midnight Pinball: chosen 18 Dec; cut after the mock-up

Two sheets of 12 mm, **B7 and B8**, S$47.48, drawn in cm in `hole-08-cutting.png` exactly as Rev 08's pages 18–19 lay them out (in mm there).

- **B7:** two decks 120 × 80 and four side rails 120 × 20.
- **B8:** two end panels 82.4 × 20 (E1 ripped from 30: keep the trim), the sign 82.4 × 30, ten ribs 80 × 8, and blanks for the ramp (60 × 30), wedges (4 × 74 × 20) and post plugs (115 × 11 ×2, 58 × 11).

Every part is a rectangle; nothing is drilled at the shop. Measure the plywood first: if it isn't 1.2, the ends and sign become 80 + 2t and the ribs 10 − t − grass. How it's built: `holes/08-midnight-pinball/build.png`.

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
- **Hole 3:**
  - 10 cm of 110 mm uPVC and a 3.6 cm foam pad (the cup);
  - textured grey floor paint (or grey paint and fine sand), yellow and white line paint, clear matt varnish, yellow and black paint for the taxis;
  - a strip of felt for T1's face; half a pool noodle for the end;
  - wood glue, screws and two small angle brackets for the taxis.
- **Hole 5:**
  - screws, panel pins and PVA glue;
  - 4 angle brackets, 8 M6 bolts and 2 mending plates;
  - felt and 1 cm EVA foam;
  - non-slip rug underlay;
  - paint and varnish.
- **Hole 6:**
  - about 1.8 m of 110 mm uPVC (three open channels cut lengthways, and the cup sleeve);
  - weights to hold the wall, kicker and bank on the grass for the test (then screwed up from below through pilot holes); spare pipe offcuts (to raise the drop's sides if balls hop out);
  - ≈ 2.3 m² of 8 mm grass and carpet tape (join pieces mid-module, not over a joint);
  - 4 M6 × 50 bolts, 2 mending plates, 30 mm screws, PVA glue;
  - foam to fill round the channels (with a 3.6 mm offcut top) and face the stop board, and a 4.4 cm foam pad (the cup); paint for the box and lid.
- **Hole 7:**
  - 10 cm of 110 mm uPVC and a 4.4 cm foam pad (the cup);
  - one 1 × 2 m piece of 8 mm grass (the goal needs the roll's full 1 m width: check it);
  - no felt and no lawn edging since 18 Dec (optional: a dark felt strip 180 × 80 between the side boards);
  - 12 L-brackets (4 for the bridge ends, 8 for the side boards), metallic grey and stone grey paint, cord, two battery LED strings.
- **Shared:** the 111 mm hole saw (holes 1, 2, 5, 6 and 7).
