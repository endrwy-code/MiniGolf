# Hole 8, Midnight Pinball: working sheet

The short design is in `README.md`. This file keeps where Rev 08 came from, the checks made on it, and the answers log.

## Where it came from

- 17 Dec: hole 8 was "Sand" in the deck, then Claude's "Ball Drop" idea (`../08-ball-drop/`). Neither was taken.
- 18 Dec: the team chose Midnight Pinball, drawn up in a separate session as a "Rev 08" handoff: this README, four build sheets (`Midnight-Pinball-Rev08.pdf`, same as pages 18–21 of the full order), four PNGs and a 21-page cutter PDF for holes 1–8 (`for-the-carpenter/cutter-sheets/MiniGolf-1-8-Cutter-Rev08.pdf`).
- An earlier flat "Pinball Run" layout and its drilling plan came before the ramp. They're obsolete and not in the repo. Don't use them.
- The Rev 08 PDFs and its four PNGs (`B7.png`, `B8.png`, `layout.png`, `workshop.png`) were made outside the repo's tools. `tools/make_combined_cut_list.py` and `make_cutter_sheets.py` still describe the 15 + 2 order for holes 1–7.
- 18 Dec, round 1 drawings in the house style (cm): `tools/make_hole08_build.py` (plan, build, cutting) and `tools/make_hole08_pinball_look.py` (look), sizes in `P8`. It asserts the Rev 08 numbers on every run. If sizes change after the mock-up, the Rev 08 PDFs must be redrawn by hand; the tool redraws only the cm drawings.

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

## Round 1: Claude's reading, for the team to correct (18 Dec)

How it plays, as Claude reads Rev 08 (`plan.png` §3):

- A 2 m putt down the middle of a level lane 240 × 80. Eight fixed bumpers, four on each side of a removable hump ramp, punish a miss. The ramp tests pace. The two side lanes beside it, 28 wide, are the safe way round, past a wedge and two bumpers each.
- No moving parts, no bonus scoring: every stroke counts, as on every other hole.

Questions:

1. **The straight line is open.** From the tee, every putt from −1.8° to +2.4° off the cup line misses all eight bumpers, and the cup itself needs ±1.5°. A putt aimed at the cup never meets a bumper, so a good straight putt over the ramp can hole in one, and the bumpers only catch misses. Is that the intent (a line-and-pace test like hole 7), or should a bumper sit on the centre line, for example just after the ramp, so every route has to beat one?
2. **Firm putts will hop.** The ball needs about 0.8 m/s at the ramp's foot to get over, and leaves the skin above about 1.9 m/s at the crest (crest radius 36.5 cm; estimates without the grass's drag). Is a hop acceptable, or should the ramp be longer and gentler (for example 80 long: same height, crest radius ≈ 65)? The mock-up decides.
3. **The sign** stands on the floor, 30 high, so the skyline shows only 10 above the rails. Is that enough, or should it be taller on its own feet?
4. **Where it goes:** the deck puts hole 8 in the External Meeting Room, which isn't measured, and which has the refreshments. Still there?
5. **Grass:** one piece at least 242 × 82, or a seam (where)? Garden Group listed only 1 × 2 m pieces.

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

## 22 Dec: the simple version (answers log)

**The team member:** carpenters can't take on last-minute work this complicated, so give them only the wooden shape, nailed together. No ribs or extra layers beyond what it needs to stand, no decorations or 3D prints; the cut-outs for them stay, and the team fits them. Hole 6 loses its pipes. One copy for the carpenter, one for the team.

**What Claude did here:** 14 pieces (was 27). Only the frame and the cup hole. The bumpers, ramp, wedges and sign are the team's, so the frame no longer waits for the mock-up. Deck top 10 (was 9.2). Sizes: `tools/make_skeleton_model.py`. How the simplification was done is Claude's proposal.

## 23 Dec: the colours (answers log)

**The team member** (sketches on the team copy, and a list): "yellow triangle, grass, blue borders, blue ramp, 3d printed cylinders obstacles". The paints are Nippon Paint chips they picked.

**In the model now:** Tremont Blue (NP PB 1519 A): side and end boards, centre ramp; Grass: the whole lane; Deep Marigolds (NP AC 2054 A): four wedges. The centre ramp is blue too. The eight obstacles are now 3D-printed cylinders (11 across, 15.8 tall) in the four colours drawn so far. **No print file exists yet;** 110 mm pipe does the same job. Picture: `docs/colours/hole-08.png`; codes and amounts: `docs/colours/README.md`.

## 23 Dec: light grey paint instead of grass (answers log)

**The team member:** "Pinball replace the grass with light gray paint".

**Claude's check (estimates, not measured):** it suits the hole, because bumpers want a lively ball. Three things change:
- **Balls hardly slow down.** Painted plywood was taken as ≈ 0.15 m/s² of drag, against ≈ 1.0 for short grass. A gentle 1 m/s putt stops after about 0.5 m on grass and about 3.3 m on paint, longer than the 2.4 m lane. So most putts reach the end board and come back: how hard you hit matters less, and the angle matters more.
- **It must stand level.** On paint a ball starts to roll by itself at about 1.2° (2 cm in a metre). Check with a spirit level at set-up.
- **To slow it down:** mix fine sand into the last coat, as planned for hole 3's road. Paint an offcut and try both.

Everything on the lane now stands on the wood itself, 0.8 lower than before. In the grass plan this leaves holes 1, 2 and 6.

## 25 Dec: everything in wood (answers log)

**The team member:** "the midnight pinball parts all in wood, ramp etc [...] instead of 3d printed parts i want a manual showing how to build it in wood."

**The design (Claude's, a trial; sizes in `tools/wood_parts.py`):**
- **Bumpers:** a 9 × 9 timber post with its corners sawn off, cut into eight pieces of 15.8. They were round and 11 across. Two 5 × 60 screws each from under the deck; all eight miss the cross pieces.
- **Ramp:** three ribs with straight slopes under a 3 mm skin, 60 × 24, still 5 high. It lifts off.
- **Wedges:** two boards at a right angle and a triangular lid, screwed on from outside.
- **Sign:** 3 mm plywood, straight cuts, screwed behind the far end board.
- **Colours:** red, yellow, blue and white, two of each. The printed ones' orange, purple and light blue would need three more tins. The team can overrule this.

The positions haven't changed, and they're still a guess: lay everything out loose on the painted lane and putt before fixing.

**Later on 25 Dec, the team member:** "i want a simplified carpenter version [...] i want dimensions and a 3d drawings and woodcutouts. thats all". Done: [`Holes-3-and-8-Carpenter.pdf`](../../for-the-carpenter/wood-version/Holes-3-and-8-Carpenter.pdf), 10 pages in mm for holes 3 and 8 together. The sizes are the manuals', from the same `tools/wood_parts.py`.

**27 Dec, the team member** asked for hole 8's print files, as STL too, and then "How about the ramp?". Made: a two-bumper plate, and the ramp as two printable halves (`for-the-printer/hole-08-cylinders/`, `hole-08-ramp/`; `tools/make_hole08_ramp_print.py`). **Not decided: wood or print.** All printed, hole 8 takes about 31 h (17 the bumpers, 14 the ramp).

## 28 Dec: ramp in wood, cylinders printed (answers log)

**The team member** sent eight photos and a list of what isn't done. Here: "a ramp made with wood. It's curved so do we need a specific type of wood or technique?" Then: the cylinders aren't in wood.

**Claude's answer: no.** Three ribs with straight cuts and a skin of ordinary 3 mm plywood, grain across the ramp. The tightest bend is ≈ 37 radius, easy for 3 mm by hand. Same ramp as the 25 Dec trial (60 × 24 × 5). The wedges are the trial's too. The timber bumpers and the 3 mm skyline are dropped.

## 28 Dec, evening: longer (answers log)

**The team member** sent a photo: "i want to make a middle piece extending the whole course to make it longer, just use the measurements we used for this course [...] it is too short".

**Claude's check:** the photo, measured against the 60 cm floor tiles, gives ≈ 245 × 82, about 26 high: built to plan, so a box from the plan's sizes matches (still measure an old one first). The joint in the lane has been filled and painted, so it must be cut open before the boxes are pulled apart. Both new joints have to be level and filled again.

**What changes:** ramp 150 to 210 from the tee end, clear of both joints; the four cylinders and two triangles on the last box move 120 with it. The sizes are in `P8L` and `frame8` in `tools/wood_parts.py`. The frame in `make_skeleton_model.py` stays at two boxes, because the 24 Dec sheets were cut from it.

**The room:** 362 doesn't fit below the bike wheels (it ended 1.1 m from an estimated wall). Moved below the Bridge on the floor plan, a proposal.
