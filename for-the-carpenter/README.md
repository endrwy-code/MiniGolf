# For the carpenter: the plywood order and every cut

**30 Dec: the frames are standing. For the last pieces, send only [`new-wood/MiniGolf-Build-Only-These.pdf`](new-wood/MiniGolf-Build-Only-These.pdf)** (issue 6, 11 pages, mm, with hole 3's taxis): orange = make it, grey = already built, red = a cut in a standing box. The files below draw the standing boxes in the same colours as the new pieces, and the woodworker read that as "build everything again", so **don't send those.** For a copy with their name on it: `python3 tools/make_wood_to_build.py --to "NAME" --out FOLDER` (a folder outside the repo).

**For the team:** the sizes alone, [`new-wood/MiniGolf-Wood-Measurements.pdf`](new-wood/MiniGolf-Wood-Measurements.pdf) (3 pages, mm, every size on the team's list, hole by hole, with the taxis). **The longer one:** [`new-wood/MiniGolf-Cut-List.pdf`](new-wood/MiniGolf-Cut-List.pdf) (7 pages, with sheet layouts, where the pieces go, and hole 4's pole blocks, which aren't on that list; page 6 is hole 8's middle box, on its own sheet; page 7 is the support under hole 3's loop). [`new-wood/MiniGolf-New-Wood.pdf`](new-wood/MiniGolf-New-Wood.pdf) (9 pages) adds how they go together. 49 pieces (hole 1's skirt was dropped on 29 Dec; an older copy still shows it) off one 12 mm sheet and one piece of 3 mm, the holes to cut in the standing boxes, and the paint. For a copy with the woodworker's name on the front: `python3 tools/make_new_wood.py --to "NAME" --out FOLDER` (a folder outside the repo). The loop and hole 8's cylinders are printed, so the 25 Dec wood version below is dropped.

**Since 22 Dec, use the simple version (decks 16.5 high since 23 Dec): [`skeleton/`](skeleton/README.md).** Give the carpenter [`MiniGolf-Woodcut-Sheets.pdf`](skeleton/MiniGolf-Woodcut-Sheets.pdf) to cut from, and [`MiniGolf-Carpenter-Copy.pdf`](skeleton/MiniGolf-Carpenter-Copy.pdf) if they also build: 24 Dec, issue 3, 188 pieces, 20 sheets of 12 mm, S$474.80. ~~For holes 3 and 8 in wood (the 25 Dec trial, dropped 28 Dec), send [`wood-version/Holes-3-and-8-Carpenter.pdf`](wood-version/Holes-3-and-8-Carpenter.pdf) instead of those two holes' pages:~~ 10 pages, almost no words. The frames in it are the same pieces as issue 3, so don't cut them twice. **Everything below on this page is the earlier, superseded order,** kept for reference. Don't hand it out.

## Superseded: the 360-piece order

**It was one file: [`MiniGolf-Cut-List-by-Hole.pdf`](cutter-sheets/MiniGolf-Cut-List-by-Hole.pdf) (22 Dec, issue 2, in mm).** Page 1 says what to cut now, what waits and what changed since 18 Dec; then every piece hole by hole, the shapes and holes, and the sheet layouts. Made by `tools/make_cut_list_by_hole.py`. **Buy 17 × 12 mm + 2 × 3.6 mm, S$427.08; no other thickness:** 343 pieces in 12 mm and 17 in 3.6 mm.

- **The cutter makes every cut, hole and shape (18 Dec), and there are no curves.** Only three things are trimmed at the build: hole 3's funnel walls, and hole 6's 5C and 7C.
- **Cut now or wait** is one table, `RELEASE` in `tools/make_combined_cut_list.py`: holes 1–7 are released (22 Dec), hole 8 waits for its mock-up. `HOLD` beside it lists what stays uncut on those sheets: hole 3's loop notch and hole 7's D2 and D3 (keep B4's top two strips whole). Hole 2's wheel slots wait too.
- **The layouts matter:** the 12 mm pieces fill about 93% of the 17 sheets. Colour-coded pictures: [`colour-coded-order.png`](colour-coded-order.png), counts in [`colour-coded-order.md`](colour-coded-order.md).
- **Optional, the cutting steps for each sheet:** [Rev 10, 37 pages](cutter-sheets/MiniGolf-1-8-Cutter-Rev10.pdf). Its A sheets, B7 and B8 are Rev 08's pages, so they still say "home" in places; its page 2 corrects that.
- Hole 8's build sheets alone: [`holes/08-midnight-pinball/`](../holes/08-midnight-pinball/README.md).

## Earlier reference for holes 1–7

All sizes in cm. What each hole's pieces are and how they were first laid out, hole by hole. **For the build and for checking; the cutter works from the PDF above.**

**The combined order (17 Dec):** `combined-order.md`, `combined-cutting-A.png` and `combined-cutting-B.png`, made by `tools/make_combined_cut_list.py`. Every hole's pieces are nested together, so one hole's spare holds another's parts: holes 1–7 take 15 × 12 mm + 2 × 3.6 mm (S$379.60) instead of the 18 + 2 (S$450.82) below, in two batches: A (holes 1, 2, 5, 6) and B (holes 3, 4, 7). Hole 8 adds B7 and B8. The per-hole diagrams below stay the build reference: they show which pieces make each hole.

- `cutter-sheets/cutter-sheets.pdf` and its PNGs: the combined order for holes 1–7, one page a sheet with the cutting sequence. Rev 10 takes its B1–B6 pages from here; don't print both.
- `all-holes.png`: the order, then every hole's cutting diagram on one picture.
- `hole-01-cutting.png`, `hole-02-cutting.png`, `hole-03-cutting.png`, `hole-04-cutting.png`, `hole-05-cutting.png`, `hole-06-cutting.png`, `hole-07-cutting.png`: one diagram per hole, showing where each piece sits on each sheet.
- **Made by** `tools/make_cut_list.py` (the combined picture) and each hole's tool. When a hole's design changes, re-run its tool, update this file, then re-run `make_cut_list.py`.

## The order, hole by hole (if the combined order isn't used)

| Hole | 12 mm sheets | 3.6 mm sheets | S$ (incl. GST) | Status |
|---|---|---|---|---|
| 1 Statue of Liberty | 2 | 1 | 59.23 | **Settled.** Combined order: batch A |
| 2 Bike wheels | 4 | – | 94.96 | **Settled.** Batch A (the slots only after measuring the wheels) |
| 3 Loop | 2 | – | 47.48 | **Settled 17 Dec, released 22 Dec** (batch B); the notch after the loop test. Module tops 173 and 159 long |
| 4 Subway Car | 3 | – | 71.22 | **Settled 17 Dec, released 22 Dec** (batch B). Modules 121.2, 120, 121.2 long |
| 5 Arcade Board | 2 | 1 | 59.23 | **Settled 17 Dec.** Batch A |
| 6 Pipes | 3 | – | 71.22 | **Build OK'd 17 Dec, with the four play fixes.** Batch A (greens 126 long) |
| 7 Bridge | 2 | – | 47.48 | **Build OK'd 17 Dec; released 22 Dec** (batch B), D2 and D3 last. Half a sheet spare |
| **Total** | **18** | **2** | **450.82** | |

- **Holes 9 and 10 have no cut list** (see `STATUS.md`).
- **Sheets:** 122 × 244. Prices are from Sing Mah Hup Kee's list (1078 Eunos Ave 6, the team member's screenshot of 15 Dec): 12 mm S$23.74, 3.6 mm S$11.75.
- **Cutting:** the team has its own contact, a manual cutter with a 3 mm saw. Still to confirm: do they supply the plywood or do we bring it, and the price a cut.
- **Saw allowance:** 0.3 cm between parts (0.4 on hole 5's diagram).

## Hole 1, Statue of Liberty: settled (batch A)

**Sheet 1-A, 12 mm**

| Part | Size | Qty | Notes |
|---|---|---|---|
| A1 island top | 122 × 122, then an octagon 120 across its flats (corners 30 off at 45°) | 1 | One 60 side meets the ramp; cup ⌀ 11.1, 95 from that side |
| A2, A3 island ribs | 110 × 8.8 | 2 | Run along the hole, 15 either side of the centre |
| A4, A5 island ribs | 79 × 8.8 | 2 | 45 either side of the centre |
| A6 block | 28.8 × 8.8 | 1 | Between the two middle ribs, under the statue |
| A7 ramp top | 76 × 60 | 1 | Trim to fit; its low end rests on the floor against the lane base |
| A8 ramp walls | One 75 × 31.2 piece, cut on the diagonal | 2 | Trapezoids: 75 long, 11.2 tall at the foot, 20 at the island |
| A9, A10 ramp ribs | 75 × 8.8, each cut on the diagonal | 3 (+1 spare) | Right triangles; they stand on the floor |
| Bumper discs | Octagons 14.1 across the flats, to fit inside the 160 mm PVC pipe | 2 | From A's spare |

**Sheet 1-B, 12 mm:** B1 lane base 150 × 62.4 (1); B3, B4 side rails 148.8 × 10 (2); B5 back rail 62.4 × 10 (1). Spare: a 94 × 62 piece and a 244 × 39 strip.

**Sheet 1-C, 3.6 mm:** seven flat skirt faces 10 tall, SK1–SK3 60 long and SK4–SK7 42.4 long. In the combined order they come from the second 3.6 mm sheet.

**Shop cuts:** the 122 × 122 square; the 8.8 and 10 cm strips; the lane base 150 × 62.4; the ramp top 76 × 60; the 75 × 31.2 piece; the skirt strips.

## Hole 2, Bike wheels: settled (batch A)

Version 3 (16 Dec): whole 16-inch wheels stand on the floor through slots in the deck, with about a quarter of each wheel below the grass. Four modules, each a hollow box: a 122 × 121.8 top on four 8.8 cm ribs, with 10 cm rails on top. The surface is 10 above the floor, the same as hole 1's island.

**Sheets 2-A and 2-B, 12 mm:** each cut once across the middle, giving 4 module tops of 122 × 121.8.
- Four wheel slots, 37 × 6; positions on `hole-02-cutting.png`. Measure the real wheels first: the slot is the wheel's width where it meets the grass, plus 1, by the tyre's width, plus 0.6.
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

## Hole 3, Loop: settled (batch B; the notch after the loop test)

Two modules, each a hollow box: a 60.85-wide top on three 8.8 cm ribs (two at the edges, one down the middle), with 10 cm rails on top. The surface is 10 above the floor. **Module 1 is 173.2 long and module 2 is 159.2,** so the only seam sits under the loop. Measure the car.

**Sheet 3-A, 12 mm:** rip down the middle (two strips of 60.85); cut A1 (173.2) from one and A2 (159.2) from the other.
- A 23 × 27 notch in each top at the joint end, centred across. The loop's two printed base halves sit in it, flush with the road, on cleats screwed under the notch edges and on the middle rib.
- Cup hole in A2: ⌀ 11.1, centre 140 from the joint edge and 47.4 from the left edge (as seen from the tee).
- Taxi blanks: four 30 × 10 from the offcut, glued in pairs (24 mm): a straight-line shape, solid down to the road (no gap under the body).

**Sheet 3-B, 12 mm:** rip into six 8.8 strips and four 10 strips; cut each at its module's length.

| Part | Size | Qty | Notes |
|---|---|---|---|
| Ribs | 173.2 × 8.8 (module 1), 159.2 × 8.8 (module 2) | 3 each | Edges and middle. Trim the middle ones 2.4 short, to fit between the end caps |
| End caps | 58.45 × 8.8 | 4 | The two ends and both sides of the joint, between the edge ribs |
| Side rails | 173.2 × 10, 159.2 × 10 | 2 each | On top of the long edges |
| End rails | 58.45 × 10 | 2 | Tee end and far end, between the side rails |
| Funnel walls | 60 × 10, square ends (≈ 48 and ≈ 54 once fitted) | 2 | Mark the angled ends against the real loop and trim them at the build |
| Splice plates | 20 × 8.8 | 2 | Across the joint, outside the rails |
| Cleats | ≈ 27 × 4 | 4 | From the spare strip; under the notch edges |

**Shop cuts:** 1 rip and 2 cross-cuts on A; 9 rips on B, then a cross-cut on each strip. Spare: about a third of A and a 26 cm strip of B.

## Hole 4, Subway Car: settled (batch B)

3 sheets of 12 mm, every part a rectangle. Diagram and part list: `hole-04-cutting.png` (made by `tools/make_hole04_build.py`). Floor decks 120 × 60 (3), side walls 121.2 × 35 (4) and 120 × 35 (2), end walls 60 × 35 (2), ribs 60 × 8.8 (11), seat parts 9 and 8.8 wide in 17.5, 65 and 95 lengths, door boards 25 × 10 (4) and 12.5 × 10 (8), pole feet 8 × 8 (30). Cup bottom 10.5 × 10.5 (1). Holes: the 111 mm cup hole, six 21 mm pole holes in the decks and one in each foot.

## Hole 5, Arcade Board: settled (batch A)

Two modules: a run-up and a ramp box. `hole-05-cutting.png` shows where each part sits on the three sheets; the hole positions are on `holes/05-arcade-board/plan.png`.

| ID | Part | mm | Size | Qty | Notes |
|---|---|---|---|---|---|
| 1A | Run-up base | 12 | 106.2 × 82.4 | 1 | Flat on the floor. Both corners of the ramp end notched 4 × 1.2: the last 4 is an 80-wide tongue under the ramp skin |
| 1B | Run-up rails | 12 | 102.2 × 10.4 | 2 | On the base's edges, glued and screwed from below every 15 |
| 1C | Back rail (tee end) | 12 | 80 × 10.4 | 1 | Between the run-up rails |
| 1D | Run-up skin | 3.6 | 101.0 × 80 | 1 | Glued to the base between the rails |
| 2A | Side boards | 12 | 151.2 × 37.5 | 2 | A nested pair from one 151.2 × 52 blank. Each is 11.6 tall at the joint, rises straight to 37.5 at 138 along, then runs level for the last 13.2 |
| 2B | Cross ribs | 12 | 80 wide; 4.0, 11.4, 16.6 and 25.7 high (ribs at 20, 55.5, 80.5 and 124.4 up the slope) | 4 | Stand on the floor; square top edge |
| 2C | Ramp deck | 12 | 109.2 × 80 | 1 | On the ribs, between the side boards |
| 2D | Formers | 12 | 27.2 × 4.5 | 6 | Straight sloping top, 1.6 to 4.5 tall; about 15 apart |
| 2F | Gutter floor | 12 | 80 × 12 | 1 | Felt on top |
| 2G | Gutter cleats | 12 | 12 × 3 | 2 | Under the gutter floor |
| 2H | Sign | 12 | 98 × 80 | 1 | Gable top (18 rise) |
| 2J | Ramp skin | 3.6 | 141.7 × 80 | 1 | One piece over the formers and the deck; cut 1 long, trim at the gutter |
| 3A | Cup box sides | 12 | 6 high | 24 | Four per box, all six the same: 12.1, 12.1, 14.5, 14.5 (every hole is ⌀ 11.1) |
| 3B | Cup box bottoms | 3.6 | The box's outside size | 6 | 1 cm foam inside each |

**The holes:**
- **Deck:** six square holes 12.1 × 12.1, each 1 cm wider than its finished size.
- **Skin:** six ⌀ 11.1 holes, all with the 111 mm hole saw. The layout copies the team's reference photo (16 Dec): positions in `holes/05-arcade-board/plan.png`.

## Hole 6, Pipes (round 4): build OK'd 17 Dec, with the four play fixes

Diagram: `hole-06-cutting.png`. Build: `holes/06-pipes/build.png`. **All 12 mm.** Round 3's cut list is gone.

- **Four modules:** D1 tee deck 60 × 120 (top 24), BX pipe box 60 × 70 (37 tall), G1 and G2 the green, 125 × 60 each (top 10).
- **The parts** (cm): tee deck 1A sides 121.2 × 34.8 (2), 1B back rail 60 × 34.8, 1C top 60 × 120, 1D ribs 60 × 22.8 (3); box 4A sides 70 × 37 (2), 4B front 60 × 37, 4C far wall 60 × 37, 4D floor 60 × 67.8, 4E lid 62.4 × 70, 4G stop board 21.5 × 12; green 5A 95 × 20.8, 5B 30 × 20.8, 5C bevel 45 × 20.8 (trim), 5D 63.8 × 20.8, 5E top 125 × 60, 5F ribs 60 × 8.8 (4), 5G rib 58.8 × 8.8, 6A sides 126.2 × 20.8 (2), 6B end rail 60 × 20.8, 6C top 125 × 60, 6D ribs 60 × 8.8 (4); 7A wall 36 × 10.8, 7B kicker 17 × 10.8, 7C bank 31.1 × 10.8. From offcuts: cleats and cradles (4F), the bank's back (7D, 22 × 10.8), and the funnel wedges: 7E, 8 triangles 10 wide × 12 deep, and 7F, 8 right triangles 8 × 12 (4 layers glued into each of 4 wedges, 4.8 tall; screwed to the box's front wall, 4B).
- **Shapes and holes (the cutter):** the 30 × 30 corner off 5E, three 111 mm mouths in 4B (bottoms at 24), the far wall's three square openings 14 × 10 (from 10.8 up), and the 111 mm cup hole in 6C. **At the build:** trim 5C and 7C to fit.

## Hole 7, Bridge: bridge 20 wide; no river, one width 82.4 (18 Dec)

The bridge is 20 wide (team member, 17 and 18 Dec). Since 18 Dec there's no river: the whole hole is 82.4 wide, and two side boards S1 run between the platforms. The sizes below are for that.

Diagram: `hole-07-cutting.png`. Build: `holes/07-bridge/build.png`. **All 12 mm, every part a rectangle.**

- **Tee platform (Brooklyn):** T1 top 70 × 80; T2 side rails 71.2 × 20.8 (2); T3 back rail 80 × 20.8; T4 ribs 80 × 8.8 (3); T5 front rails 22 × 10.8 (2).
- **Goal platform (Manhattan):** G1 top 110 × 80; G2 side rails 111.2 × 20.8 (2); G3 back rail 80 × 20.8; G4 ribs 80 × 8.8 (4); G5 front rails 22 × 10.8 (2).
- **Side boards (18 Dec):** S1 180 × 20.8 (2): they stand on the floor between the platforms, in line with their side rails, and catch a ball that falls off the bridge.
- **Bridge (20 wide, 17 Dec):** D1 deck 180 × 20 (one piece); D2 ribs 180 × 9.6 (2); D3 spacers 17.6 × 9.6 (3). Front rails: T5 22 × 10.8 (2), G5 22 × 10.8 (2). **Cut D2 and D3 last, all five to one height:** the measured grass top less the deck (plywood sold as 12 mm is often 11.5).
- **The cup hole:** 111 mm in G1, 55 from its front edge on the centre line.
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
