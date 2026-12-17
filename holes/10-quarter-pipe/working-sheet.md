# Hole 10: Quarter pipe (working sheet)

Started 17 Dec. This is a working sheet: the team's idea, the facts that fill its gaps, the questions to settle, and the answers as they come. Nothing here is decided until the answers log says so.

Drawing: `holes/10-quarter-pipe/plan.png`, from `tools/make_hole10_sheet.py` (sizes in its `H10` table).

## 1. The idea, as the team described it

Slide 13 of the 15 Dec deck: "10", "Grass", and a photo of an outdoor course. The photo shows a flat grass lane in a timber border, with a big turfed quarter-pipe wall curving up its left side, and a white hand lying along the lane with its fingers spread at the far end. No notes. Slide 14 shows the modular plastic skate ramps the team had in mind for ramps generally (`docs/team-deck.md` §4).

## 2. How Claude reads it (round 1: correct anything)

**The shot:** the hand lies on the tee-to-cup line, so the straight putt hits it. There are two ways round:
- **the safe line,** through the 22 cm gap between the hand and the right rail, leaves a short putt back to the cup: par 2;
- **the wall ride,** up the quarter pipe on the left. The curve sends the ball back down toward the middle, and with the right pace it comes down behind the fingers, near the cup. It can give an ace, and a bad one leaves a long putt.

**Why it's good:** it's a risk-and-reward choice you can read from the tee, the wall ride is fun to watch from the queue, and it's the only hole where the ball rides a wall (doc 13 §4 rated Kulnari's quarter pipe "the best single wow build to copy").

**The sizes (cm, all a proposal):**

| Part | Size | Why |
|---|---|---|
| Overall | ≈ 302 × 122; ≈ 3.3 × 3.3 m with standing room | Three modules of 100 |
| Flat lane | 300 × 80, grass on a hollow deck 10 high | A cup needs depth (design rules), as holes 1, 2 and 7 |
| Quarter pipe | Radius 40 up the left side, then a 10 vertical lip; the top 61 off the floor | Set by the physics (3.1), not the photo |
| The hand | 120 × 36 × 10 tall; four fingers, 6 cm gaps | Gaps wider than a ball (4.3), so nothing wedges (design rules: about 2.4 cm traps) |
| Tee | 30 from the back rail, 40 from the pipe's foot | |
| Cup | 272 along, on the tee's line, 32 behind the fingers | Hidden from the straight putt |

## 3. Claude's check, with the facts

### 3.1 How high does a putt ride? Much less than the photo's wall

- A rolling ball climbs h = 0.7 v² / g, where v is its speed square to the wall (rolling energy: (7/10) m v² = m g h). Physics, not measured.
- **The numbers:** 1.0 m/s rises 7 cm; 1.5 m/s, 16 cm; 2.0 m/s, 29 cm; 2.5 m/s, 45 cm.
- A putt that rolls 3 m on carpet starts at about 1.9 m/s (carpet drag about 0.6 m/s², doc 14). Hitting the wall at 30–45°, only 1.0–1.3 m/s of that is square to it, so the ball rides about 7–12 cm up.
- **So a 40 cm curve is plenty,** and the 10 cm lip catches the rare slammed putt. The photo's wall (well over a metre) is for the look; it changes nothing for the ball.

### 3.2 Buying a skate quarter pipe: possible, but not a good fit

- Skate quarter pipes are built for wheels: typically 60 cm or more tall, with a big radius and a steep top, and they're heavy and costly. A putt uses only the bottom 10–15 cm.
- Their plastic or steel surface is fast, so the ball rides higher and further than on grass: harder to judge.
- **Plywood is cheaper and sized to the putt:** 3.6 mm ply bent over 12 mm quarter-circle formers, as hole 5's curve (radius 150 there; 40 here is a tighter bend, so test-bend a strip first, or use two thinner layers).
- Claude couldn't check Decathlon Singapore's stock online (its search loads in the browser). Not checked in person.

### 3.3 Things to watch

- **Grass on a tight curve:** 8 mm event grass is stiff; on a 40 cm radius it may lift at the edges. Glue it down well, or use felt or carpet on the curve (it also rolls faster, so the ball rides a little higher).
- **The pipe's skin must meet the flat lane with no step** (design rules: 12 mm stops a ball). The curve starts tangent to the lane, so the skin runs on from the deck top with the grass over the joint.
- **Reach:** a ball stopped at the pipe's foot is about 80 cm from the right rail: reach it from the pipe side, over the lip (61 off the floor). Keep standing room on that side.
- **Overlap with other holes:** holes 1 (ramp), 3 (loop) and 5 (ramp) already lift the ball. A wall ride is different, but the course has 10 holes and the team expects to cut to 8 (Q1).
- **The hand:** at 10 tall it can't be jumped; screw it down. Plywood layers glued up and sanded, or dense foam with a ply base, painted. A New York version could swap it (Q3).

### 3.5 How to make the curve from the team's plywood (asked 17 Dec)

The quarter pipe is 12 mm **formers** (curved ribs) with a thin 3.6 mm **skin** bent over them, the same method as hole 5's curve.

1. **Formers (12 mm):** 12, one every 33 cm along the 300 cm lane (4 per module). Each starts as a rectangle **47.2 wide × 61.2 tall**. Mark the curve with a string compass: pin on the front edge, 51.2 up from the floor, string 41.2. Cut along it with a jigsaw. The 41.2 radius leaves room for the skin and grass, so the finished surface is radius 40. A 6 cm strip of solid wood stays behind the curve, so the upright lip has wood to fix to (corrected 17 Dec: the first version, 41 × 61, left none). **Template:** `rib-template.png` (with a table of heights, if you'd rather not use a string) and `rib-template-A4.pdf` (full size on 9 A4 pages; print at 100%). Cut one, check it, then trace it for the rest. They fit in the half-sheets spare from holes 2 and 7.
2. **Skin (3.6 mm):** three pieces 74 × 100, one per module: the 64 cm arc plus the 10 cm lip. The bend runs along the lane, so cut each piece with the sheet's face grain running along the lane too. That bends across the grain, which is the easy way.
3. **Test-bend first.** Rule of thumb (not measured): 3–4 mm plywood bends to roughly a 30–45 cm radius, so 40 is near the limit. If a test strip cracks:
   - lay a hot wet towel on it for 20 minutes, then bend it;
   - or use two layers of 3 mm, bent and glued one at a time;
   - or open the radius to 50 (the formers grow to about 57 × 71).
4. **Fix it:** glue and pin the skin to every former, starting at the bottom edge and working up. Add a 12 mm back wall along the formers' backs: it stiffens the pipe and is the rail people lean on.
5. **No step where the curve meets the flat:** skin the whole lane in 3.6 mm too (three pieces 80 × 100, one sheet), so the flat and the curve are one surface, as on hole 5. Then lay the grass over the joint in one piece.

**Other ways, if bending fails:**
- **Facets:** six flat 12 mm strips, each about 10.5 wide, stepping up 15° at a time. No bending, but the ride is rougher at each kink, so test it.
- **Kerf-bending:** saw cuts across the back of a 12 mm sheet about every 1 cm, two-thirds of the way through, so it bends tight. It's slow and needs a circular saw.

**Wood for this:** 12 mm formers and back wall from spare half-sheets, plus 2 sheets of 3.6 mm for the skins (S$23.50). That's an estimate until the cut list.

### 3.4 What it would take (round 1, rough)

- **Plywood:** deck tops, ribs, formers, rails and a back wall come to about 2 sheets of 12 mm; the curved skin, three pieces 73 × 100, to 1 sheet of 3.6 mm. ≈ S$59.23 at Sing Mah Hup Kee's prices (estimate, not a cut list).
- **Grass:** ≈ 4.6 m² (2.4 flat, 2.2 on the curve).
- **Also:** the hand's material and paint, a cup sleeve and a 4.4 cm foam pad (as hole 7).

## 4. Questions for you

Answer in your own words; short is fine. **1–3 decide most of the rest.**

1. **Keep or drop?** The team said 10 holes, probably cut to 8.
2. **The shot:** is the reading in section 2 right? Or did you picture something else, such as the ball riding up and coming back toward you?
3. **The obstacle:** the photo's hand, or a New York one (a giant pizza slice, a skateboard, a fire hydrant)?
4. **Build or buy** the quarter pipe (3.2)?
5. **Height:** is 40 cm (61 off the floor) enough, or do you want a taller wall for the look?
6. **Surface on the curve:** grass, or felt or carpet?

## 5. Answers log

| Date | Question | Answer | Decided? |
|---|---|---|---|

## Sources

- The deck, slide 13: `reference/team-deck-2026-12-15/13-hole-10-quarter-pipe.jpg`.
- Kulnari's quarter pipe: `archive/docs/13-kulnari-benchmark.md` (K04).
- The rolling-ball climb: standard physics for a solid sphere rolling without slipping (kinetic energy 7/10 m v²).
