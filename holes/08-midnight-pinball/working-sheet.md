# Hole 8, Midnight Pinball: working sheet

The short design is in `README.md`. This file keeps where Rev 08 came from, the checks made on it, and the answers log.

## Where it came from

- 17 Dec: hole 8 was "Sand" in the deck, then Claude's "Ball Drop" idea (`../08-ball-drop/`). Neither was taken.
- 18 Dec: the team chose Midnight Pinball, drawn up in a separate session as a "Rev 08" handoff: this README, four build sheets (`Midnight-Pinball-Rev08.pdf`, same as pages 18–21 of the full order), four PNGs and a 21-page cutter PDF for holes 1–8 (`for-the-carpenter/cutter-sheets/MiniGolf-1-8-Cutter-Rev08.pdf`).
- An earlier flat "Pinball Run" layout and its drilling plan came before the ramp. They're obsolete and not in the repo. Don't use them.
- There's no `tools/make_hole08_*.py` yet. The PDFs and PNGs were made outside the repo's tools, and `tools/make_combined_cut_list.py` and `make_cutter_sheets.py` still describe the 15 + 2 order for holes 1–7. If sizes change after the mock-up, the drawings must be redone by hand or a tool written.

## Checks made on Rev 08 (18 Dec, Claude, on paper only)

All in mm. Nothing below has been tested physically.

| Check | Result |
|---|---|
| Frame | inside 2400 × 800 → outside 2424 × 824 with 12 rails and ends; each half 1212 × 824 ✓ |
| Heights | ribs 80 + deck 12 + turf 8 = turf top 100; rails 200 from the floor = 100 above the turf; ribs = 100 − t − g ✓ |
| B7 | width 800 + 200 + 200 + 3 × 4 = 1212, length 1200 + 1200 + 2 × 4 = 2408, six pieces ✓ |
| B8 | strips 300 + 200 + 200 + 110 + 4 × 80 + 8 × 4 = 1162 ≤ 1220; longest run 2412 ≤ 2440; 3 + 3 + 3 + 2 + 10 = 21 pieces ✓ |
| Blanks | wedges 7 × 100 + 6 × 4 = 724 ≤ 740, 4 strips × 7 = 28 = 4 wedges × 7 layers of 12 = 84 high ✓; plugs 10 + 10 + 5 = 25 = 8 posts × 3 + 1 cup ✓ |
| Ramp | profile is 6.5 + 25 (1 − cos(πx/300)) above the deck: flush at the lips (6.5 + 1.5 skin = 8 turf), crest 50 above the turf ✓; steepest ≈ 15°, tightest radius 365, skin arc ≈ 610 ✓ |
| Ramp clear of bumpers | bumpers 1–4 end at X 845, 5–8 start at X 1555; ramp is X 900–1500: 55 gaps at each end ✓ |
| Bumpers and wedges | closest bumper-to-wedge gap ≈ 115, bumper-to-rail ≥ 100, bumper-to-bumper ≥ 270 centre to centre: a 43 ball passes everywhere ✓ |
| Tee and cup | 200 from each end; nearest bumper 283 from each ✓. Cup clear of ribs at 2050 and 2394 ✓ |
| Cup | 80 sleeve − 12 disc − 3 liner = 65 deep, within `docs/design-rules.md` 60–68 ✓ |
| PVC | 8 × 158 + 80 = 1344 + saw cuts, within 1500 ✓. Posts stand on the deck: 158 − 8 = 150 above the turf ✓ |
| Money | 17 × 23.74 + 2 × 11.75 = 427.08; hole 8 alone 2 × 23.74 = 47.48 ✓ |
| Rest of the order | 21-page PDF's notes on holes 2 (1218 vs 1218.5), 3 (608/584 vs 608.5/584.5) and 6·4F on A1 match `for-the-carpenter/combined-order.md` ✓. Sheet IDs B7/B8 are new (the order stops at B6) ✓ |

## Still open (physical)

- Measure the plywood (thickness, squareness, usable 2408 × 1212 for B7) and the finished turf; rework 824 and rib heights if they differ.
- Measure the External Meeting Room: not measured (`venue/README.md`).
- Full-size mock-up: bumper and wedge positions, putter reach, slow and firm putts over the ramp and both sides, trapped or airborne balls, ramp lips flush.
- Polycarbonate cold-bend at R 365; PVC bore for the plugs; a 111 trial bore in scrap.
- Dry-fit screws, ribs, cup, sign and ramp across the joint before drilling; split and re-join once before trimming the turf.
- Shop: confirm 4 mm kerf and its minimum strip width (80 ribs).

## Answers log

| Date | Answer | Who |
|---|---|---|
| 18 Dec | Hole 8 is Midnight Pinball. Every stroke counts; all eight bumpers score alike; no golden bonus, pendulum or drop grid. Central ramp or either flat side route | Team member |
| 18 Dec | Look: navy rails, yellow edges, lightning graphics, removable New York skyline sign at the cup end | Team member |
