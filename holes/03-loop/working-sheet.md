# Hole 3: Loop (working sheet)

Started 16 Dec. This is a working sheet: the team's idea, Claude's reading of it, the facts that fill its gaps, the questions to settle, and the answers as they come. Nothing here is decided until the answers log says so.

Picture: `reference/team-deck-2026-12-15/06-hole-3-loop.jpg`. Deck summary: `docs/team-deck.md` §4. Drawing: `holes/03-loop/plan.png` (made by `tools/make_hole03_sheet.py`; change a number there and re-run).

**Where it stands (16 Dec): round 1.**
- Claude's reading of the slide, with proposed sizes, is in section 2.
- Eight questions are waiting for the team (section 4).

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
- **Printer:** `docs/printer-h2c.md`.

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
| | | Waiting for round 1 answers | |
