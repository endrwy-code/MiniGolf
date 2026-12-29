# Hole 4: working sheet

## Answers log

| Date | Who | What |
|---|---|---|
| 17 Dec | Team member | Replace the deck's Broadway hole (a marquee with three target holes worth 10/100/50) with an NYC subway car, seen from above: no roof, seats along both sides, grab poles down the middle, played from outside by reaching in "like a Sylvanian Families dollhouse". The sketch is `sketch-team-member.jpg`. They asked whether to print the colour work and paste it on the plywood instead of painting it. |
| 17 Dec | Team member | Round 1 answers: 3D-print the seats and poles? Would a high-fidelity interior make it more exciting? Both walls low. Can the floor be printed? Hole 6 sharing the subway theme is fine. Cup far at the end; "Mind the gap" dropped (not easy to build). Print, don't paint, detail: yes, course-wide. Claude's check: `README.md` round 2. |
| 17 Dec | Team member | The touching rule: "nah" (declined; Claude's why: a ball against a wall or pole leaves no room for a backswing). Seat covers printed: agreed. Artwork: Claude gives the prompts; the team may send the ChatGPT images for Claude to lay out. "Then this hole should be OK." |
| 17 Dec | Team member | Round 3 answers: plan "sure" (settled); the touching rule: "why?"; seat covers 3D-printed "so it has some texture"; artwork via ChatGPT (Claude writes the prompts, `print-artwork.md`), print shops near Paya Lebar; what is floor vinyl printing? |
| 17 Dec | Team member | Round 2 answers: floor printed; poles "okay but go for it" (Claude chooses); size: "is it proportionate?" → Claude drew 60 × 360 (6 : 1) in round 3. |
| 22 Dec | Claude | Correction: the 9 cm cup sleeve plus the 1.2 ply bottom made 10.2, but there's only 10 from the deck's top to the room floor. Now 8.6 + 1.2 = 9.8, with 2.2 foam: 6.4 deep. The wood is unchanged |
| 22 Dec | Team member | "Release holes 3, 4 and 7": the wood can be cut now, without waiting for hole 3's loop test. Three of the four S1 seat blocks come last, from the piece of sheet B4 kept for hole 7's D2 |
| 22 Dec | Team member | "Generate the rest of our 3D models", and smooth, not bumpy. Claude made the seven passengers, seat covers, caps and flanges as plain smooth shapes (`tools/make_hole04_print.py`, round 5 below) |

## Round 1 (17 Dec): Claude's reading and check

Claude's first reading of the deck's Broadway hole, before the team member replaced it:
- a printed tower and marquee;
- three target holes worth 10/100/50;
- a red-carpet lane.

It clashed with:
- hole 5, also "aim at holes for a score";
- the course's stroke scoring.

The subway car fixes both. The check is in `README.md`.

### Reach over a wall

- A putter shaft leans at about 70° to the ground, so at a horizontal distance d from the ball it is about 2.75·d high.
- To clear a wall of height h, the ball must be at least h ÷ 2.75 inside it:

| Wall height | Ball at least this far in |
|---|---|
| 20 | 7 cm |
| 30 | 11 cm |
| 45 | 16 cm |
| 60 | 22 cm |

- The seats (about 10 deep) already keep the aisle about 10 cm off the wall, so walls up to about 30 suit the side you stand on.
- The design rules' 60 cm reach limit means a car up to about 70 wide is playable from one side.
- Check this with a real putter and a box before cutting.

### Scale

- A real car is about 3.05 m wide and about 15–18 m long (estimate from general knowledge, not measured).
- At 70 wide (about 1:4.4) a true-length car would be over 3.4 m, so shorten it to 250–300.
- Show one or two door sections.

## Round 2 (17 Dec): printer-hours for the seats

- Six benches ≈ 60 × 10 × 8 each, printed as 30 cm halves (12 pieces). A half with 2.4 mm walls and 10% infill is ≈ 500 cm³ ≈ 600 g; at a real 15–25 mm³/s on the 0.6 mm hotend, ≈ 6–9 h each, so ≈ 70–110 h in all. Too much: only ≈ 70–150 h are left for the course (`STATUS.md`).
- Thin seat covers (≈ 30 × 10 × 1, ≈ 60 g) are ≈ 1 h each, ≈ 12 h for twelve. All estimates; slicing gives the real numbers.

## Round 3 (17 Dec): the drawing

- Tool: `tools/make_hole04_build.py` (sizes in B4 at its top). Output: `plan.png`, `for-the-carpenter/hole-04-cutting.png`.
- Proportion: R160 18.35 × 2.98 m (6.2 : 1); R142 15.65 × 2.68 m (5.8 : 1) (Wikipedia via web search, 17 Dec). 60 × 360 = 6 : 1.
- Door positions are spaced for play and the module joints, not copied from a real car (a real B-division car has four door pairs a side).
- Gaps, after the review (20 mm poles, door boards): 75 and 290: 20 / 20; 110, 165, 200, 250: 11 / 29. The ball is 4.3.
- Bank line: a mirror bounce from the tee (22, 0) to the cup (330, 0) hits the seat front at x = (22 + 330) / 2 = 176. With the pole at 110 moved to the right (−9), the left bank clears every pole by up to 3.0 cm for 11 of 17 aim points across the cup (±4); the right bank never clears. A real rail rebounds steeper than a mirror (design rules): find the spot in the play test.
- Ribs are placed clear of the pole feet (8 × 8) and the cup pipe.
- Printing: no Singapore per-m² price found online (17 Dec); get quotes.

### Adversarial review (17 Dec) and what changed

- **Blocker: door pockets** (25 × 9, eight of them, two beside the cup) left a ball playable only sideways. Fixed: door boards 10 tall in line with the seat fronts; the 16 seat end caps are dropped.
- **Blocker: the bank claim was wrong** (138–150 and 212–232 aren't mirror bounces; the real point is 176 and the pole at 110 blocked it). Fixed: pole 110 moved to −9; one left bank ace at about 176.
- **Fixes made:** poles 20 mm aluminium with a 5-layer foot (7.2 grip, was 4.8); the cup sleeve glued flush in the deck with a ply disc, not standing on the floor; a foam strip on the cab wall; wall tops clipped at the joints, seat backs screwed to the walls every 15; flanges 3 mm or less.
- **Kept:** seat back boards (simpler than cleats for volunteers); 3 sheets still.
- **Checked correct by the review:** packing, rib clearances, dimensions, deck stiffness (≈ 2 mm under 300 N on the 59.4 span), reach and gap numbers.

### "Is it proportionate?" clarified (17 Dec): to the room, the 3D prints and the play

- **Room:** 362.4 × 62.4, with about 1 m to stand on each long side and 0.5 at each end: ≈ 4.4 × 2.6 ≈ 11.5 m², inside the ≈ 19–21 m² a hole (`venue/`). As long as hole 7 (362); thin, so it can run along a wall. Wall tops at 35, below knee height.
- **3D prints at 1:5:** a real seat is ≈ 45 wide a person, so 9 here: seat covers of 3 seats (27 long) fit the 30 × 32 bed. A real pole is ≈ 4 thick (8 mm at scale); ours are 20 mm, 2.5× too thick, on purpose, for play and strength. A 1:5 standing passenger would be ≈ 34 tall, taller than the walls, as in a real car. Each hole keeps its own scale (design rules: "life-sized" means in proportion to the hole).
- **Play:** the golf ball (4.3) is ≈ 21 cm at 1:5, a beach ball in the car: unavoidable, and toy-like rather than wrong. Aisle 42 is narrower than most lanes (hole 6: 60) but wider than hole 7's bridge (20): a precision hole. 360 long, par 3, ≈ 3 min a group of four (estimate).

### Round 4 (18 Dec): passengers as obstacles (PROPOSAL)

- **Asked (team member):** "it's a bit too easy because the poles are obstacles but they're thin". The idea: 3D-print people sitting, holding the handrail or pole, walking and standing.
- **Claude's check:** right; see the README for the reasons, what was missed and the questions.
- **The geometry:** `tools/make_hole04_people.py` sweeps the aisle and lists the free gaps at every station. Result: 11–14 cm gates, one closed 2 cm slot (pole 165 and S2's knees), and no 2.5–10.5 cm ball traps.
- **Figure sizes at 1:5:** standing 30 tall (true 1:5 is 34, more than the printer's 32.5); seated ≈ 22 above the car floor; feet and footprint ≈ 7 × 8; the case 10 × 4 × 13.
- **Hours:** 4 × 4–6 h + 2 × 3–4 h + 5–7 h ≈ 27–39 h (estimate, not sliced).
- **Not decided:** awaiting the round 4 answers.
- **18 Dec, applied** (the team member: "update all the plans with what we have discussed"): the seven passengers are drawn into `plan.png` and `plan-simple.png`. No wood change. The ball is confirmed as 42.7 mm (Decathlon), and the gaps were checked for it. The figure count, the printer-hours and "as it lies" are still open, but they don't block cutting.

### Round 5 (22 Dec): the printed parts

- **The files:** `for-the-printer/hole-04-subway/`, made by `tools/make_hole04_print.py`. Footprints come from `CAST` and are checked at ball height against it.
- **Style:** smooth commuters in long winter coats, because the statue came out too bumpy. Coats and boots are solid to the floor, so no ball can stick between feet. No pointed hats: over a long coat they read as a hood.
- **Riders:** the hand is a closed ring; the pole slides down through it. Their hand hole is 50 mm from the figure's middle, so place each figure by its pole (that puts it 5 mm from `CAST`'s position, which makes no difference to the gates).
- **Seated:** legs and body are separate pieces, each with a flat bottom, joined by two 8 mm dowels.
- **Seat covers:** 306 × 67 mm, four seats each; 14 full ones and 4 halves.
- **Test slice (0.6 mm hotend):** passengers ≈ 16 h, covers ≈ 12 h, caps and flanges ≈ 1 h.

## 22 Dec: the simple version (answers log)

**The team member:** carpenters can't take on last-minute work this complicated, so give them only the wooden shape, nailed together. No ribs or extra layers beyond what it needs to stand, no decorations or 3D prints; the cut-outs for them stay, and the team fits them. Hole 6 loses its pipes. One copy for the carpenter, one for the team.

**What Claude did here:** 32 pieces (was 95). One long bench each side instead of separate seats and door boards; the aisle is still 42. The poles need six wood blocks under the deck, which the team fits. Sizes: `tools/make_skeleton_model.py`. How the simplification was done is Claude's proposal.

## 23 Dec: the colours (answers log)

**The team member** (sketches on the team copy, and a list): "light grey, blue seats". The paints are Nippon Paint chips they picked.

**In the model now:** Jumbo Elephant (NP N 3107 P): floor, walls and bench fronts; Tremont Blue (NP PB 1519 A): seats. **Assumed, to confirm:** the grey paint replaces the printed vinyl on the floor and walls. Picture: `docs/colours/hole-04.png`; codes and amounts: `docs/colours/README.md`.

## 24 Dec: painted walls (answers log)

**The team member:** the train looks flat; "let's go with either painting or printing".

**What Claude did:** paint, because no print shop is needed over Christmas and every colour is already on the list. Windows, doors, stripe and front are drawn in the team copy and the 3D viewer (`train_paint` in `tools/make_skeleton_pack.py`). A taller front (70) is offered, not decided.

## 28 Dec: foamboard windows and doors (answers log)

**The team member:** thinking of A1 foamboard for the windows, doors and other train detail, cut out and stuck on. How many sheets, and is it possible?

**Claude's answer:** yes. 104 pieces fit on 5 sheets (3 black, 2 white), worked out piece by piece in `tools/make_hole04_foam.py`. Better than masking and painting now: no drying time, crisp edges, and 5 mm of relief so the train looks less flat.
- **The ball never meets it:** inside, every piece sits above the bench, 10 above the car's floor.
- **Changed from the painted version:** the windows are one size (27.5 wide) so they pack three to a row, black instead of dark grey, and the front door is 13.5 wide, not 18.
- **Risks:** shoes catching the outside door bottoms (tape all four edges, not just the middle); polystyrene foam burns (ask the venue with the other foam); solvent glue melts it.
- **Not decided:** the taller front, 59.4 × 70, from a sixth sheet, with two battens behind the 28.5 that stands above the wall.

## 29 Dec: print files for the foamboard (answers log)

**The team member:** "Give me what I needed to print for the subway, in full quality on foamboards in a way that's easy to understand" (with the 28 Dec sheet).

**Claude's answer:** `foamboard-print/`, made by `tools/make_hole04_foam_print.py`: a 5-page A1 file for the shop, all vector with no fonts, and a 4-page guide.
- **Changed from 28 Dec:** one white board type, since the colour is printed. The door windows are part of the doors (73 pieces, was 104). Outside and inside are on separate sheets. All cuts are straight.
- **Fixed first:** the 28 Dec layout filled the sheets to within 1 mm of the edge, which a printer can't be trusted with. Now at least 8 mm is left all round.
- **Limits, before printing:** bench top to wall top at least 14.5, each box's side wall at least 119.8 long, outside wall at least 37 high. Planned: 15, 120, 41.5. Not measured.
- **Reviewed by a fresh reviewer (29 Dec):** the print file's sizes, counts and places are right against the wood plan. Fixed after it: "long cuts first" would have cut through other pieces on sheets 3 and 5, so numbered orange first cuts are printed on every sheet; the cut line and the artwork lines now look different; the length limit wrongly failed an end box (121.2 with its end wall); the joint plates clash with the doors unless they sit in the bottom 6; about 40 m of tape.
- **Shops (search results of 29 Dec, pages not opened, nobody phoned):** GPG Printing, an A1 on foamboard S$25, same day "may be possible"; VZ Print, from S$37.10, a one-day express with a 5 pm cut-off Monday to Thursday; Lightningprints, S$24, same day +150%, an old page.
