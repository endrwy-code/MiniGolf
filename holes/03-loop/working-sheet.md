# Hole 3: Loop (working sheet)

Started 16 Dec. This is a working sheet: the team's idea, Claude's reading of it, the facts that fill its gaps, the questions to settle, and the answers as they come. Nothing here is decided until the answers log says so.

Picture: `reference/team-deck-2026-12-15/06-hole-3-loop.jpg`. Deck summary: `docs/team-deck.md` §4. Drawing of round 2: `holes/03-loop/plan.png` (made by `tools/make_hole03_sheet.py`; change a number there and re-run).

**Where it stands (17 Dec): round 2 (section 6).**
- **Settled by the team member:**
  - a New York street;
  - the road is painted wood (no carpet);
  - the loop is 3D printed in one solid colour;
  - two or three taxis after the loop;
  - medium difficulty;
  - the slide's numbers are only a visual reference: sizes come from what prints, the room and players standing outside.
- **Claude's proposal, waiting for confirmation:**
  - the loop ≈ 42 across;
  - the lane 61 × 332 outside;
  - the three taxis' places and the cup behind T2;
  - the paint test and the foam stop;
  - the cut list (6.5).
- Sections 2–4 are round 1. Where they differ, section 6 wins.

## 1. The idea, as the team described it

- **Slide 6's words:**
  - "LOOP: 1. use plastic; 2. 3D print parts of the loop";
  - surface: **"ROAD"**.
- **Slide 6's picture:** a wooden loop-the-loop on a flat base board. The numbers on it are written with decimal commas, like a European DIY plan, and the slide gives no units:
  - **133,0**, with its pointer on the loop;
  - **44,0 × 17,0**: the base;
  - **18,0, 11,0, 8,0 and 2,0** on the track where it enters the loop.
- **The track crosses itself:** it goes into the loop on one side and comes out beside where it went in. It's a spiral, not a flat circle.
- **The archive:**
  - a 27 Nov 3D model found that a loop runs only on a hard, smooth surface; on carpet the ball stalls (`docs/design-rules.md`);
  - an older "Subway" hole had flat loops in a box, which isn't this idea.

## 2. Claude's reading and proposal (round 1)

Drawing: `holes/03-loop/plan.png`. Every size is a proposal.

### 2.1 Reading the slide's numbers

- **The slide's numbers only fit together if they're cm and "133" is the length of the bent strip,** not the loop's size:
  - a strip 133 long bent into a circle is 133 ÷ π ≈ **42 across**;
  - that sits on a **44 × 17 base**, as drawn.
  - Read as a loop 133 across, it would stand on a base a third of its size, which doesn't match the picture.
- **The track:** 11 wide, with 2 cm lips at its sides (Claude's guess for "2"). "18" and "8" look like the run-in to the loop and an offset; Claude couldn't place them for sure.
- **So the picture shows a knee-high loop, about 42 cm across.**

### 2.2 The physics: the loop decides how hard you putt

- **The least speed for a rolling ball to get round a loop:** v² = 27/7 × g × (R − r). R is the loop's radius and r the ball's (2.1 cm). The 27/7 comes from a rolling ball keeping some of its energy as spin. This is textbook physics; real losses add about 20% (Claude's estimate; test it).

  | Loop across | Least speed (physics) | Plan on (≈ +20%) | How far that putt would roll on carpet (≈ 0.6 m/s² drag) |
  |---|---|---|---|
  | 30 | 2.2 m/s | ≈ 2.6 m/s | ≈ 6 m |
  | **42 (the slide)** | **2.7 m/s** | **≈ 3.2 m/s** | **≈ 8–9 m** |
  | 60 | 3.3 m/s | ≈ 3.9 m/s | ≈ 13 m |

- **So this is the "hit it hard" hole.** Every other hole so far rewards a soft touch, which makes this a good contrast.
- **Too soft:** the ball climbs part way, drops back and rolls to the player, who plays again from where it stops. Nobody has to fetch it.
- **Too hard isn't a problem in the loop itself.** After it, the ball needs something to stop it (2.3).
- **The loop must be hard and smooth inside,** and it must start exactly flush with the road. A 2 mm step at the entry costs a lot of speed (the joints rule in `docs/design-rules.md`).
- **Bigger looks more impressive but is harder:** a 60 cm loop needs a putt most kids can't make. Claude proposes keeping the slide's ≈ 42.

### 2.3 The proposed hole

| Part | Proposal (cm) | Why |
|---|---|---|
| Lane | 58.6 wide inside, 330 long inside; ≈ 61 × 332 outside | Half a sheet wide; long enough for a run-up, the loop and a run-out |
| Deck | 10 high, like holes 1 and 2 (12 mm top on 8.8 ribs); rails 10 | The cup needs the depth; the team chose 10 cm for holes 1 and 2 |
| Surface ("road") | Dark grey needle-punch carpet, with a painted dashed yellow centre line and a crosswalk near the cup | Looks like a road; carpet gives a predictable speed. A hard painted road would make the ball run on for metres after the loop |
| Tee | Centre line, 30 from the back rail | |
| Funnel | Two angled walls from 105 to 150 narrow the lane to the loop's 11 cm mouth | Only a straight putt finds the mouth; a miss hits a wall and slows, so it's a skill shot |
| The loop | ≈ 42 across (track floor), 11 wide with 2 cm lips, 3D printed, standing on the deck from 150 to 194. It comes out 13 to the side of where it goes in | The slide's loop. The printer makes the spiral accurately (2.4) |
| Run-out | 136 from the loop to the end rail | The ball leaves the loop at about 2.5–3 m/s, so it needs room and a stop |
| End stop | A foam bumper (a pool noodle cut in half) on the end rail | Hard rails would bounce the ball back a long way. Foam keeps it about 30 cm from the end (estimate) |
| Cup | 290 from the back rail, 18 left of the centre line | **Deliberately off the loop's exit line.** A ball comes out of the loop dead straight and bounces straight back off the foam, so a cup on that line would give too many holes-in-one |
| Par | 2–3 | One firm putt through the loop, a short one into the cup. Kids may need two tries at the loop |
| Footprint with standing room | ≈ 4.3 × 2.2 m | Smaller than holes 1 and 2 |

- **Wood (rough, not a cut list yet):** about 2 × 12 mm sheets, about S$47.
  - The deck tops are two half-sheet strips, 61 wide; the rest goes to ribs and rails.
  - **Modules:** three of about 61 × 111.

### 2.4 The loop: "use plastic" and "3D print parts"

- **Both together are right:** print the loop in plastic.
- **How to print it:**
  - in four quarters plus an entry and an exit piece, bolted together;
  - each quarter fits the H2C's bed (about 30 × 32) easily;
  - each piece carries its share of the 13 cm sideways shift, so the spiral comes out smooth.
- **Material:** PETG, which is stiffer and tougher than PLA when a hard putt hits it.
  - Clear or translucent PETG with an LED strip behind it would glow. That fits the agreed glow lighting.
- **Inside the track:** sand the joins, so the ball doesn't hit a ridge.
- **Printing (estimate):** ≈ 20–30 printer-hours and ≈ 0.6–1 kg of filament. Slice it to check. The printer has ≈ 150–200 hours before 31 Dec, and the statue takes ≈ 15–25.
- **The other way:** bend a strip of 2–3 mm polycarbonate or PVC sheet round plywood ring formers. It's cheaper, but the spiral and the lips are hard to get smooth by hand, so Claude doesn't recommend it.
- **Print the loop first and test it on the floor** with a golf ball, before the wood is cut. It's the hole's one physics risk:
  - do balls get round at a firm putt;
  - how fast do they come out;
  - does the ball hop at the entry.

### 2.5 Verdict on the slide

- **A loop hole: right.**
  - It's the one shot every mini golf player knows, and it looks good from across the room.
  - It's also the one hole where you hit hard.
- **"Use plastic, 3D print parts": right,** for the reasons in 2.4.
- **"Road" as the surface: right, with care.**
  - Carpet that looks like a road, rather than a hard surface. Hard would make the run after the loop far too fast.
  - The loop itself is hard.
- **What the slide leaves open:**
  - what happens after the loop (2.3 proposes a straight run with a foam stop);
  - how big the loop is (2.1);
  - the New York touch (question 7).

## 3. Facts used

- **Golf ball:** 42.67 mm minimum diameter (Rules of Golf).
- **Rolling-ball loop speed:** v² = 27/7 g (R − r): energy conservation for a solid sphere rolling without slipping (textbook mechanics). The +20% for losses is Claude's estimate.
- **Carpet drag:** ≈ 0.6 m/s² (archive doc 14); short grass ≈ 1.0 (assumed).
- **The loop stalls on carpet:** the 27 Nov 3D model (`archive/status/3d-iter1-wip/notes/golf.md`).
- **Printer:** `docs/printer-h2c.md` (build volume 305 × 320 × 325 mm, one nozzle).
- **Taxi scale:** a New York cab is roughly 4.5–5 m long (Claude's general knowledge), so 30 cm is about 1:16.

## 4. Questions for you

1. **Is the reading of the slide right?**
   - Is "133" the length of the strip, making the loop ≈ 42 across?
   - Or did you mean a much bigger loop, 133 cm across?
   - Where did the drawing come from (a plan online, or your own)?
2. **Loop size:** about 30, 42 (the slide) or 60 across? Bigger looks better and needs a much harder putt (2.2).
3. **After the loop:** straight on to the cup (the proposal), or something more, such as a bend or a second obstacle?
4. **The road:**
   - grey carpet with painted lines (the proposal), or a hard road?
   - **What "road" means to you:** a New York street, a highway, a racetrack?
5. **The loop's material:** printed PETG in pieces (the proposal)? Clear, so it can glow, or a solid colour?
6. **Difficulty:** an easy "fun" hole, par 2–3 (the proposal), or harder?
7. **The New York touch:** for example a yellow taxi, a street sign or traffic lights at the loop, a crosswalk, a manhole cover round the cup. Now or later?
8. **The length:** 332 cm (the proposal), or should it be shorter or longer to suit the room?

## 5. Answers log

| Date | Question | Answer | Decided? |
|---|---|---|---|
| 17 Dec | 1. The slide's numbers | "Purely for visual reference." Size the hole to what we can realistically print, the room, and players standing outside | Yes. Claude's sizing: 6.1 |
| 17 Dec | 2. Loop size | "Again purely visual" | Claude proposes ≈ 42 (6.1); not confirmed |
| 17 Dec | 3. After the loop | "Add 2 or 3 NYC taxis to fill in the gaps after the loop", since the theme is the road | Yes: taxis. Claude's layout: three, 6.3; not confirmed |
| 17 Dec | 4. The road | "Probably street. We might even just paint the wood" | Yes: a New York street, painted wood. Partly right; how to make it work: 6.2 |
| 17 Dec | 5. Loop material | "Solid colour" | Yes: printed, one solid colour |
| 17 Dec | 6. Difficulty | "Medium" | Yes. Par 3 (6.3) |
| 17 Dec | 7. New York touch | "Taxi maybe?" | Yes: the taxis are it; road paint (crosswalk, yellow centre line) adds to it |
| 17 Dec | 8. Length | "Using the earlier reasoning find out what is reasonable" | Claude's answer: 61 × 332 (6.1); not confirmed |
| 17 Dec | R2-1. Sizes (loop ≈ 42, lane 61 × 332) | "Sure" | **Yes** |
| 17 Dec | R2-2. Three taxis as drawn | Not committing to taxis yet (print time). The layout doesn't make sense: why are they stuck to the kerbs, and what does T2 add? The idea was taxis **perpendicular** to the player, blocking the path to the cup like hole 2's wheels | **Open.** Claude's answer and options in 6.8 |
| 17 Dec | R2-3. Paint | The team member will test it and report back | Open: waiting for the test |
| 17 Dec | R2-4. Two long modules | "What do you mean?" | Explained in 6.8; open |
| 17 Dec | R2-5. Loop colour and PETG | "Sure, I think we have that" | Yes: PETG in a colour the team already has |
| 17 Dec | R2-6. Printed or foam taxis | Not committing yet; foam or wood blocks are "too low effort" | Open (6.8) |
| 17 Dec | R3. The bounce-back, and plywood taxis | Challenged Claude's claim that a ball hitting a taxi would bounce back into the loop. "The taxis being out of wood is not the worst idea. Let's do that maybe" | Plywood side-profile taxis across the road: yes, "maybe". Claude's correction and layout: 7 |
| 17 Dec | R4. The cup | "Make the hole at the very end, behind the 2 taxis" | Yes. Claude moved T2 to 295 to make it playable (7.5) |
| 17 Dec | Modules, and the whole hole | "Two long pieces is good, then this hole is OK" | **Yes: settled.** Two modules (173.2 and 159.2), the seam under the loop. Cut list and diagram: 7.6 |
| 22 Dec | Claude's correction, the funnel walls | The 48 and 54 blanks could come out short: with the throat at 11 the walls need ≈ 48.2 and 54.2 plus the angled ends | Cut 60 long, square; trimmed at the build. No other piece moved |
| 22 Dec | Cut the wood before the loop test? | "Release holes 3, 4 and 7" | **Yes** (team member). Only the notch in 3·A1 and 3·A2 waits for the printed loop |
| 22 Dec | The loop's print files | "Generate the rest of our 3D models" | Made by `tools/make_hole03_print.py`: two base halves and four quarters (section 8). Not printed or tested yet |

## 6. Round 2: a painted New York street with taxis (17 Dec)

Drawing: `holes/03-loop/plan.png`. Every size and position is Claude's proposal.

### 6.1 Sizing from first principles: the printer, the putt, the room

- **The loop, ≈ 42 across (track floor). Three things set it:**
  - **Printing:**
    - At 42, the loop splits into four quarters of ≈ 23 × 23 × 15 (each carries a quarter of the 13 cm sideways shift), plus an entry and an exit piece.
    - Each piece fits the H2C's 30.5 × 32 cm bed with room to spare.
    - Above about 55, the quarters no longer fit, so it would need 6–8 pieces and more joins inside the track: more ridges for the ball to hit.
  - **The putt:**
    - A 42 loop needs ≈ 3.2 m/s going in: firm, but most adults and older kids can do it. That's "medium".
    - At 30, almost any putt gets round, which is too easy. At 60, it needs ≈ 3.9 m/s, too hard for kids (2.2).
  - **The look:**
    - Its top is ≈ 52 above the floor: knee-high, about 4 times the rails, and visible across the room.
    - The 30 cm taxis read as toy cars next to it, which is the right feel.
- **The lane, 61 × 332 outside (58.6 × 330 inside):**
  - **Width:**
    - 61 is half a plywood sheet, so there's no waste.
    - Nowhere is more than 30 from a rail, so even kids reach every ball.
    - It fits the loop's funnel and taxis two abreast with a clear lane between them.
    - Wider would only add wood and floor.
  - **Length, built up from what has to fit:**

    | Part | cm |
    |---|---|
    | Tee and crosswalk | 30 |
    | Run-up to the funnel: room to line up a firm putt | 75 |
    | Funnel | 45 |
    | Loop | 44 |
    | Taxis and the cup | ≈ 100 |
    | Run-out to the foam | ≈ 36 |

    Shorter squeezes the taxis together, which makes ball traps. Longer adds nothing to the play.
  - **In the room:** ≈ 4.3 × 2.2 m with standing room, ≈ 9.5 m². That's half the ≈ 19–21 m² a hole the venue allows for 8 holes (`venue/README.md`), so it's the compact hole that balances holes 1 and 2.
- **Deck:** 10 high, like holes 1 and 2 (the team chose 10 cm on 16 Dec). The cup needs the depth.

### 6.2 Painting the wood instead of carpet: partly right

- **What's good:**
  - It's cheaper and simpler than carpet.
  - It looks like a real road: grey, with a yellow centre line and a white crosswalk.
  - The loop can start flush with the road, with no carpet edge to trip the ball. That matters more on this hole than any other.
- **What it costs:**
  - **The ball runs much further on smooth paint.** It leaves the loop at about 2.5–3 m/s. Hard surfaces were modelled at ≈ 0.15 m/s² drag, against ≈ 0.6 for carpet (archive model), so it could run 10–20 m.
    - The taxis and the end stop have to take that speed (6.3).
  - **The second putt is touchier on a fast surface.** A ball only drops at about 1.3 m/s or less (Claude's estimate), so it's harder to judge. That's part of "medium".
  - **Joints show.** On paint, every module joint is a ridge the ball feels. Carpet would have covered it.
- **How to make it work:**
  - **Use textured floor paint, or mix fine sand into the grey.** It adds grip and drag, hides scuffs and looks more like asphalt.
  - **Test an offcut before painting the hole:**
    - roll a ball down a fixed slope (a book under a board);
    - measure how far it goes on the painted offcut and on a piece of carpet;
    - if paint runs more than about twice as far, use more texture.
  - **Only one module joint, and it's hidden under the loop** (6.4).
  - **Seal the paint with a clear matt varnish,** so putters don't scuff it on the night.

### 6.3 The taxis and how the hole plays

- **Three taxis, 3D printed in yellow, each ≈ 30 long × 12 wide × 10 tall:**
  - about 1:16 scale;
  - hollow shells with no bottom;
  - each screwed down through the deck into printed bosses inside, so nothing is loose;
  - no real logos: a generic yellow cab with a roof light and a chequer stripe.
- **Where they go** (a: from the inside of the tee-end rail; c: from the centre line, + to the right from the tee):

  | Taxi | Where | Why |
  |---|---|---|
  | T1 | Parked at the left kerb, a 205–235, touching the rail | Fills the left side after the loop |
  | T3 | Parked at the right kerb, a 215–245, touching the rail | Fills the right side; it keeps 11 clear of the loop's exit line |
  | T2 | Pulling out from the left kerb, angled 20°, a 272–304. Its far corner touches the rail | Hides the cup from where the ball usually stops |

- **The cup:** parked at the kerb between T1 and T2, at a 255, 20 left of the centre line.
- **How it plays:**
  1. **Putt 1:** one firm, straight putt through the funnel and round the loop.
     - The ball comes out 6.5 right of centre, running straight.
     - It passes the taxis (14 or more clear of T2) into the foam at the end, and stops somewhere near the end.
     - Too soft: it falls back out of the loop and rolls to the player, who plays it again.
  2. **Putt 2:** the straight line to the cup is blocked by T2, so play round T2's near end. On a fast painted road, that's the skill shot.
  3. **Par 3, medium.**
     - A good player makes 2–3.
     - A hole-in-one is very rare: the exit line and the foam's rebound both miss the cup by ≈ 26.
- **Gaps:** every gap is either closed (a taxi touching a rail) or at least 11 cm.
  - The tightest is 11 between T2 and the cup's edge; the next is 14 between T2 and the exit line.
  - No ≈ 2.4 cm traps (`docs/design-rules.md`). Claude checked this with a small geometry script.
- **The end stop:**
  - **Start with half a pool noodle along the end rail.**
  - **If balls bounce back too far on the paint,** hang a flap of felt or rubber strips in front of it, like a car-wash curtain. A ball that runs into a hanging flap loses almost all its speed.
  - Test it with the loop.

### 6.4 The loop on a painted road

- **Printing:**
  - one solid colour, in PETG (tough when a hard putt hits it);
  - 4 quarters plus entry and exit pieces, bolted through flanges;
  - the joins inside the track sanded smooth.
- **Fixing it flush:** the hole's one module joint is at a 172, under the middle of the loop.
  - Cut a notch ≈ 46 × 27 across the joint, half in each module top.
  - Screw a 12 mm plywood insert to cleats underneath, set ≈ 0.4 cm (the track floor's thickness) below the road.
  - The loop screws to the insert, so its track floor starts exactly level with the road.
  - Shim with washers at the venue until a ball rolls on and off without a bump.
  - The insert also ties the two modules together.
- **Print and test the loop before the wood is cut:**
  - will balls get round at a firm putt;
  - how fast do they come out;
  - do they hop at the entry.

### 6.5 Cut list (12 mm plywood, cm; no diagram yet)

- **2 × 12 mm, S$47.48** at Sing Mah Hup Kee's prices.
- **Two modules:** module 1, 61 × 173.2 (the tee end to the joint under the loop); module 2, 61 × 159.2.
  - **They're longer than the course's usual ≈ 122 module.** That's so the only joint hides under the loop. Most cars with the rear seats folded take about 160–175 (estimate). **Measure the car first;** if it doesn't fit, use three modules and fill and sand the second joint.

| Part | Size | Qty | From |
|---|---|---|---|
| Module tops | 61 × 173.2 and 61 × 159.2 | 1 each | Sheet A ripped lengthwise into two 61 strips; one top from each strip |
| Ribs (two at the edges and one down the middle of each module) | 173.2 × 8.8 and 159.2 × 8.8 | 3 each | Sheet B: six 8.8 strips |
| End caps (the two ends, and both sides of the joint) | 58.6 × 8.8 | 4 | Rib strips' offcuts |
| Side rails | 173.2 × 10 and 159.2 × 10 | 2 each | Sheet B: four 10 strips |
| End rails | 58.6 × 10 | 2 | Rail strips' offcuts |
| Funnel walls | ≈ 48 × 10 and ≈ 54 × 10, ends cut to the angle at home | 1 each | Rail strips' offcuts |
| Loop insert | ≈ 46 × 27 | 1 | Sheet A's offcut |
| Splice plates | 20 × 8 | 2 | Offcuts: across the joint, outside the rails |
| Cup hole | ⌀ 11.1 | 1 | In module 2's top, at home |

- **Spare:** two 61 × ≈ 70–85 pieces from sheet A and a ≈ 26 strip from sheet B.
- **The drawing of the cuts comes after the OK.**

### 6.6 What it needs

| Item | Quantity | Cost (S$, estimate) |
|---|---|---|
| 12 mm plywood | 2 sheets | 47.48 |
| Textured grey floor paint, yellow and white line paint, clear matt varnish | ≈ 1 L grey, small tins of yellow and white, ≈ 0.5 L varnish | ≈ 40–70 |
| Loop (PETG, one colour) | ≈ 0.6–1 kg; ≈ 20–30 printer-hours | Filament |
| Taxis (yellow PLA) | 3 × ≈ 350 g; 3 × ≈ 6–9 printer-hours | Filament |
| Pool noodle, cup sleeve (10 cm of 110 mm uPVC, 3.6 foam pad), screws, cleats, washers | | Small |

- **Printer time for hole 3:** ≈ 40–55 hours (estimate; slice to check). That's a third of the H2C's ≈ 150–200 hours before 31 Dec.
- **If hours run short,** cut the taxis' bodies from XPS foam or stacked plywood offcuts and paint them yellow.
- **Taxi model:**
  - either a simple one Claude scripts (as with other printed parts);
  - or a free model with a licence that allows it, credited at the hole.

### 6.7 Round 2 questions

1. **Sizes:** the loop ≈ 42 across, and the lane 61 × 332 (6.1)?
2. **Three taxis where 6.3 puts them,** with the cup tucked behind T2? Or two taxis, which makes it easier?
3. **Paint:** textured grey with sand, sealed, tested on an offcut first (6.2)?
4. **Two long modules** (173 and 159) with the joint hidden under the loop? Can someone measure the car first?
5. **The loop's colour,** and is PETG OK?
6. **Taxis:** print them (≈ 20–27 h), or foam or wood bodies painted yellow?

### 6.8 Round 2 answers: the taxis are open again

- **Why 6.3 put the taxis at the kerbs:**
  - they had to keep the loop's exit line clear;
  - every gap had to be closed or at least 11;
  - T2 was there to hide the cup.
- **The team member is right that they don't make an obstacle you play against:** only T2 matters, and only for the second putt.
- **Perpendicular taxis, blocking the path like hole 2's wheels: partly right.**
  - **Good:**
    - a real obstacle on the first putt;
    - from the tee you see each taxi's whole side, which is the most recognisable view of a car.
  - **What it misses:**
    - **It repeats hole 2,** blockers to steer round, on the very next hole.
    - **A taxi across the exit line sends the fast ball back.** The ball leaves the loop at about 2.5–3 m/s, and on a painted road it would roll back into the loop's exit. Its face needs a soft bumper (a felt or foam strip), and how far balls roll back depends on the paint test (6.2).
- **The side view gives a cheaper taxi than printing that isn't low effort:**
  - a 2D taxi side profile cut from 12 mm plywood with a jigsaw (or two layers glued, 24 mm);
  - painted properly: chequer stripe, windows, wheels, roof light;
  - standing across the road, it looks like a full taxi from the tee;
  - no printer time, and about 1–2 hours each to cut and paint (estimate).
- **Modules (question 4), explained:**
  - the hole is 332 long, too long for a car in one piece, so it's built in pieces (modules) and joined at the venue;
  - where two pieces meet there's a seam, and on painted wood the ball feels it;
  - **the proposal:** two pieces (173 and 159), so the one seam sits under the loop, where no ball rolls over it. Each piece then needs a car that takes ≈ 175 cm;
  - **the alternative:** three pieces of ≈ 111, with one seam filled, sanded and painted over.

## 7. Round 3: two plywood taxis across the road (17 Dec)

### 7.1 Correcting the bounce-back claim (6.8)

- **6.8 overstated it.**
  - **What happens:** the loop sends the ball out on a fixed line, going the way it came in. A taxi standing square across that line takes the ball head-on and sends it straight back along the same line, toward the loop's exit.
  - **What doesn't happen:** a hard plywood face returns roughly half the speed, about 1 m/s (estimate), well short of the 2.7 m/s needed to go round. So the ball can't loop back. At most it rolls a few cm up the exit, drops back and stops.
- **So it's a nuisance, not a problem, and felt removes it:**
  - felt (or a rubber strip) on the face the ball hits returns very little speed;
  - the ball stops about 25–35 cm in front of the taxi (estimate; the paint test will tell);
  - that taxi becomes the hole's brake, and the foam at the end is only a backstop.

### 7.2 The layout

- **Two taxis, standing across the road** (the team member's idea), **each touching one rail.** The other end leaves a 28.6 gap, so there are no ball traps.

  | Taxi | Where | Role |
  |---|---|---|
  | T1 | a 260, touching the right rail (c −0.7 to 29.3); moved to 245 in 7.5 | Stands across the loop's exit line, with felt on its tee-side face: every ball out of the loop stops in front of it |
  | T2 | a 300, touching the left rail (c −29.3 to 0.7); moved to 295 in 7.5 | Closes the far side, making a pocket for the cup |

- **The cup:** at a 282, 15 right of centre, in the pocket behind T1.
  - It's ≈ 15 from T1, ≈ 11 from T2 and ≈ 9 from the right rail.
- **How it plays:**
  1. **Putt 1:** firm and straight through the loop. The ball hits T1's felt and stops ≈ 30 short of it.
  2. **Putt 2:** an S-shaped putt round T1's open end into the pocket, or a bank off T2's face.
- **Par 3, medium.** No hole-in-one: the exit line always meets T1.
- **Next to hole 2:** both have blockers across the lane, but here they come after a power shot and guard a pocket, not a zigzag. The team member chose it knowing that.

### 7.3 The taxis

- **What they are:** side profiles 30 long × 10 tall (≈ 1:16, matching the loop), cut with a jigsaw from two layers of 12 mm plywood glued together, 2.4 thick.
- **Painted properly:** yellow, a chequer stripe, windows, wheels, a roof light and bumpers. No real logos.
- **Cut them solid down to the road.**
  - A real car's ground clearance would be ≈ 1 cm at this scale: a gap a ball could wedge in.
  - Paint the wheels and the shadow under the body instead.
- **Fixing:** screw up through the deck into each taxi's 24 mm bottom edge, with a small angle bracket behind it, so a hit can't move it.
- **Felt:** on T1's tee-side face only.
- **Effort and cost:** ≈ 1–2 hours each to cut and paint (estimate). The wood comes from hole 3's offcuts, and there's no printer time.
- **Printer time for hole 3** is now only the loop: ≈ 20–30 h.

### 7.4 Questions

1. **The two-taxi layout and the cup in the pocket:** OK? (Still "maybe" until you confirm.)
2. **Paint test:** report how far a ball runs on a painted offcut against carpet.
3. **Modules:** two long pieces with the seam under the loop (a car that takes ≈ 175 cm), or three shorter pieces? (6.8)

### 7.5 The cup at the very end, behind both taxis (team member, 17 Dec)

- **Partly right as asked.**
  - **Good:** the whole lane gets used, and the cup is the last thing you reach, like the end of the street.
  - **The catch:** with the taxis 35 apart (7.2), getting past both is a zigzag: round T1's open left end, then back right past T2's open end. No straight putt does that in 35, so most players would need three putts after the loop. That's hard, not medium.
- **The fix:**
  - **T1 moves to a 245,** so the ball stops ≈ 30 short of it, about 20 clear of the loop's exit;
  - **T2 moves to a 295,** making the gap between the taxis 50;
  - **the cup goes at a 312, 17 right of centre.**
- **Checked:**
  - **Putt 2:** from where the ball stops (≈ a 213, c 6.5) to a stop in the gap at about (268, −13), the ball's centre clears T1's end by ≈ 1.6–2.5. That's a real window, not a gift.
  - **Putt 3:** from there to the cup, it clears T2's end by ≈ 1.8–3.4.
  - **The cup's edge** is 10.4 from T2, 6.6 from the foam and 6.9 from the rail.
- **Par 3:**
  - the loop, past T1, then past T2 into the cup;
  - **a 2** needs a lucky bank of about 41° or more off the left rail between the taxis;
  - **no hole-in-one.**

### 7.6 Settled (17 Dec): the cut list

- **The cutting diagram:** `for-the-carpenter/hole-03-cutting.png`. The parts list is in `for-the-carpenter/README.md`. Both are made by `tools/make_hole03_sheet.py`.
- **Changes from the draft in 6.5:**
  - **The tops are 60.85 wide:** sheet A is ripped down the middle, so both tops match. The lane is 58.45 inside.
  - **No plywood insert under the loop.**
    - Each top has a 23 × 27 notch at the joint.
    - The loop's base is printed in two halves, 23 × 27 × 1.2, one per module.
    - They rest on cleats under the notch edges and on the middle rib, so their surface is flush with the road. That's simpler than an insert set 4 mm low.
  - **The middle ribs are trimmed 2.4 short** to fit between the end caps.
  - **The taxi blanks:** four 30 × 10, glued in pairs, from sheet A's offcut.
- **Spare:** about a third of sheet A, and a 26 strip of sheet B.

## 8. The loop's print (22 Dec)

- **The files:** `for-the-printer/hole-03-loop/`, made by `tools/make_hole03_print.py` from the sizes in `H3`. How to print, test and assemble it: `for-the-printer/README.md`.
- **The pieces:** two base halves (the same part, turned round) and four quarters (two shapes, two of each). Half a turn maps the loop onto itself, so half the shapes do.
- **The base:** 22.9 × 26.8 × 1.14 each, a little under the 23 × 27 notch and the 12 mm plywood, so it can be shimmed up level but never sticks up. It carries the first and last 30° of the curve.
- **The lips slope out at 40°** (they were drawn upright). Upright lips would need supports on the playing surface. The ball touches a sloping lip only about 0.5 up, so 2 cm is plenty.
- **The sideways shift** of 13 happens only above 45°, where the ball is clear of the other lane, and starts and ends gently.
- **Joints:** cone pegs line them up (unevenly spaced at the foot, so a quarter can't go on backwards); each piece's track dips 0.3 mm over its last 1 cm, so a joint can only be a hair-wide dip, never a step up.
- **Checked by computer, not by a real ball:** a 42.7 mm ball fits all the way round, in the middle and against either lip, and through both lanes. A review simulation of a rolling ball got round from ≈ 2.7–2.8 m/s when putted straight; from ≈ 3.2 m/s it also coped with putts up to 6° or 3 cm off line. That matches the plan's ≈ 3.2 m/s. **It's a simulation: the floor test decides.**
- **Test slice:** ≈ 26 h, 1.4 kg of PETG, 0.6 mm hotend.

## 22 Dec: the simple version (answers log)

**The team member:** carpenters can't take on last-minute work this complicated, so give them only the wooden shape, nailed together. No ribs or extra layers beyond what it needs to stand, no decorations or 3D prints; the cut-outs for them stay, and the team fits them. Hole 6 loses its pipes. One copy for the carpenter, one for the team.

**What Claude did here:** 16 pieces (was 30). Side boards are leg and rail in one. The notch is cut now, and the loop's screws land in two cross pieces, so no cleats. The taxis and funnel boards are the team's. Inside width 60 (was 58.45). Sizes: `tools/make_skeleton_model.py`. How the simplification was done is Claude's proposal.

## 23 Dec: the colours (answers log)

**The team member** (sketches on the team copy, and a list): "red loop (3D), white road markings, yellow taxi, grey borders, dark grey road". The paints are Nippon Paint chips they picked.

**In the model now:** Jumbo Elephant (NP N 3107 P): side and end boards, funnel boards; Puritan Black (NP N 1982 D): the road; White (no chip chosen): road markings; Deep Marigolds (NP AC 2054 A): both taxis; 3D print: the loop, in the nearest red filament. Two white dashes down the middle before the loop, from the team's sketch. **Assumed:** the funnel boards take the border grey, and white is plain white (no chip chosen). Picture: `docs/colours/hole-03.png`; codes and amounts: `docs/colours/README.md`.

## 24 Dec: the taxis (answers log)

**The team member:** "Can you add the taxi and pass it to me such that I can see what you want the woodworker to cut."

**What Claude did:** the two taxis are now four pieces on the carpenter's list (letter G), in the shape settled on 18 Dec, glued in pairs. They fit on the leftover of sheet 2. Places unchanged: 245 by the right rail, 295 by the left.

## 25 Dec: the loop in wood (answers log)

**The team member:** "i want to try making the loop without 3d printing but in a wood version [...] i want a manual showing how to build it in wood."

**The design (Claude's, a trial; sizes in `tools/wood_parts.py`):** two identical skins of 3 mm plywood make one drum, 40.4 across inside, held round by two 12 mm side boards with a round hole each. Thin lips on the outsides keep the ball in. The only curved cuts are four circles, done as two pairs.

**What the check turned up:**
- **A plain drum doesn't work.** A ball rolling round inside a cylinder swings back sideways, so it comes down on the lane it went in on. In the simulation none got through at 2.6 m/s or more. A fence on a slant, 1.2 high, fixes it: 93–98% from 2.8 m/s, for balls already lined up with the way in (`tools/hole03_wood_loop_sim.py`; friction and bounce are guesses).
- **Bending 3 mm plywood to 20 cm is near its limit.** So: grain across, soak it, wrap it round the discs that fall out of the side boards, two spare skins, and try a spare first.
- **A fresh reviewer (25 Dec) found three blockers, all fixed:** the tee has to be 6 left of the middle; tying a skin's ends with string makes a bow, not a circle; and hole 8's hollow stand-in bumpers need their screws in the walls.

**Not decided:** wood or print. Test both if there's time; whichever works goes in.

**Later on 25 Dec, the team member:** "i want a simplified carpenter version [...] i want dimensions and a 3d drawings and woodcutouts. thats all". Done: [`Holes-3-and-8-Carpenter.pdf`](../../for-the-carpenter/wood-version/Holes-3-and-8-Carpenter.pdf), 10 pages in mm for holes 3 and 8 together. The sizes are the manuals', from the same `tools/wood_parts.py`.

## 28 Dec: what's left (answers log)

**The team member** sent eight photos and a list of what isn't done. Here: the boards that lead to the loop, the cup hole, and the printed loop. Then: "the loop is not in wood", so **the 25 Dec wooden loop is dropped.**

**What Claude found in the photo:** the opening is ≈ 23 across the road and ≈ 25 to 26 along in each half (from the road's known 60 width and the box's 158 length; ± 1). It was drawn 27 across and 23 along each half, so it looks cut turned round. No cross piece shows in the middle of the opening either, only at the joint, so the base would have nothing to screw into. Fix: 27 across, two boards closing it from below, a strip at each end.

**The funnel for the printed loop:** it ends 24 before the joint, 1 to 12 left of the middle. Boards 46.6 and 53 long, the rail ends planed thin.

## 28 Dec, night: stools under the loop (answers log)

**The team member** sent a photo from above, the two boxes pushed almost together: "right now the loop isnt able to attach on in a stable way based on the current 3d print model, i want to add a wood support underneath to support the loop so it can rest on top".

**Claude's check: right.** Nothing is under the opening except the boards at the joint. The flat boards planned earlier today would have hung on 4 × 20 screws with 0.8 of bite in the road; stools take the load to the floor.

**Measured off the photo** (camera fitted to the side boards and the 60 wide lane, ± 0.5): each half of the opening is 22.9 across and 26.4 to 26.9 along, centred. The boards at the joint reach 2.3 back on the tee side and 1.2 on the cup side, their tops 1.2 below the road. The boxes stand ≈ 0.9 apart in the photo.

**The stool:** top 33 × 27 (piece 8, was 33 × 29.2), two legs 33 × 14.1 (25), a middle board 24.6 × 14.1 (26). 25 and 26 come off the leftover of hole 8's new sheet.

**Why not rest the loop on top of the road, with no sawing?** Its base is 1.14 thick: a step that high stops a slow ball and makes a fast one hop into the loop.

## 30 Dec: the taxis go to the woodworker (answers log)

**The team member:** "Add taxis", when asked whether the woodworker should make them.

**What Claude did:** piece 7, four boards 30 × 10 glued into two taxis, is in the woodworker's file (page 6). Shape and places as settled: 245 by the right side board, 295 by the left. They stay loose until the test.
