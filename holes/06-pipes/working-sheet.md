# Hole 6: Pipes (working sheet)

Started 16 Dec. This is a working sheet: the team's idea, how Claude reads it, the questions to settle, and the answers as they come. Nothing here is decided until the answers log says so.

Picture: `reference/team-deck-2026-12-15/09-hole-6-pipes.jpg`. Deck summary: `docs/team-deck.md`.

**Where it stands (16 Dec, round 3):** the team member wants to keep the L shape, and wants the pipes to have clear lucky and unlucky ones. Section 6 is Claude's proposal for that, not decided:
- **The deck:** leg 1, the corner and the first 30 cm of leg 2 are a raised deck, 14 cm high, which replaces round 2's ramp.
- **The box:** 70 cm long, with a lift-off lid, just after the corner. Its three short pipes point at the cup.
- **The pipes:**
  - **Express (lucky):** out on the cup's line.
  - **Local (middle):** out beside the cup.
  - **Wrong way (unlucky):** the middle mouth, the one everyone aims at. Its closed pipe crosses over the Local channel and drops the ball into a tray outside the hole: back to the tee.
- **Correction:** round 2's crossings clash when checked across the pipes' full width, not just their centre lines (5.0). The drawing script now checks every layout that way.

Drawing: `holes/06-pipes/L-box.png`. Round 3 questions: §6.5.

## 1. The idea, as the team described it

- **Slide 9 (surface: GRASS):** a stock graphic of an L-shaped lane with a 45° corner. The team added:
  - "Start here" at the bottom of the long leg (the graphic's tee);
  - three black circles across the long leg, labelled "3 diff holes";
  - "3 diff pipes" beside the corner;
  - "goal" at the dark square at the end of the short leg;
  - "pvc pipes cut in half (metal wielding)" beside a picture of two grey pipes.
- **The hand sketch** (labelled "3" at the top): an L. A lane runs up on the left and turns right along the top to a "0" at the far end. At the corner a rectangle sits across the lane with three small circles on its lower edge, and lines cross over each other inside it and run toward the top lane. The ring on its right looks like hole 1's "Bicycle wheel liberty" sketch on the same sheet.
- **The photo:** a pallet-wood box on the floor. Its front is a white board with three round holes low down, and three red flexible ducts run from the holes to the back of the box, crossing over each other.
- **The floor plan (slide 1):** green blocks at the bottom left of the main room and the bottom of the HeartTots Room. A long straight bar crosses the wall between the two rooms; it has a cup dot in a turned square at its main-room end, next to the "6". In the HeartTots Room a turned square and a short arm with another dot sit beside the "5". From the plan alone Claude can't tell which blocks are hole 5 and which are hole 6.

## 2. How Claude reads it (round 1, 16 Dec): correct anything that's wrong

Drawing: `holes/06-pipes/reading.png` (made by `tools/make_hole06_sheets.py`). The sizes in it are only there to draw the picture.

**The play:**
1. You tee off at "Start here" at the end of the long leg. Grass all the way.
2. Near the corner, a low board stands right across the lane with three ball-sized holes at floor level, like the white board in the photo. You pick a hole and aim for it.
3. Each hole is the mouth of its own pipe. The three pipes cross over each other inside a box at the corner, like the red ducting, so you can't tell which hole leads where.
4. The pipes carry the ball round the corner and let it out into the short leg at three different places: one far from the cup, one in the middle and one close to it. It's part skill, part luck.
5. You putt out from wherever the ball came out, to the goal.
6. If you miss all three holes, the ball bounces off the board and rolls back toward you, and you play again.

**The materials:** grey PVC pipe. Claude reads "cut in half (metal welding)" as sawn in half along its length by a metal workshop, so the pipes become open channels. That's a guess.

**Where it goes:** the long bar on the floor plan, with its end near the "6" in the main room. From the plan traced onto The Yard (right of the drawing; the deck plan isn't to scale, so the positions are estimates):
- **A:** the bar crosses the wall into the HeartTots Room just where the team's sketch has a door, about 11.6 m from the stage wall.
- **B:** the end with the "6" is about 1.5–2.5 m from the double door to the entrance area.

## 3. Round 1 questions

1. **The play:** is section 2 what you have in mind? Correct any step.
2. **The holes:** are they in an upright board, as in the photo, or in the lane's surface, so the ball drops through? The slide draws them on the lane, and its dotted line carries on past them to the corner. If they're drop holes, what happens to a ball that misses all three: does it go round the corner the long way?
3. **The exits:** where do the three pipes come out? Should one be lucky and one unlucky? Can players see the ball travel?
4. **The pipes:** "cut in half" along their length into open channels, or across into shorter pieces? Why a metal workshop? Is the red flexible ducting in the photo part of the plan, or only the inspiration?
5. **Where it goes:** which green blocks on the floor plan are hole 6, and which are hole 5? The plan shows a straight lane and the slide an L. Does it really run through the doorway into the HeartTots Room?

**What Claude checks once the picture is settled** (not done yet):
- Whether a ball can stop inside a pipe, out of reach. Flexible ducting is ribbed inside, and pipes that cross have to go over each other, so a soft putt may not climb over.
- The pipe size against the ball (42.7 mm across) and the bins at the hardware shop.
- The doorway, and the queue near the double door.

## 4. Answers log

| Date | Question | Answer (team member) | What it changes |
|---|---|---|---|
| 16 Dec | 1, the play | "The pipes are a bit too long and complicated. I want it to twist and have an element of surprise, where they wouldn't know which pipe goes to where, but right now the ball might get stuck in the pipes and it may be too complicated" | The twist and the surprise stay. The pipes get short, all run downhill and sit in one box (section 5). Questions 2–5 are still open; 5.6 asks them again where they still matter |
| 16 Dec | 5.6 Q1 and Q3 | "Maybe keep the L shape, the pipes should have a more lucky and unlucky ones" | The L stays, with the box after the corner on a raised deck. Three clearly different pipes: lucky, middle and unlucky (section 6) |
| 16 Dec | 6.5 Q1 | The raised deck, with the box after the corner | **Decided.** No ramp in leg 1 |
| 16 Dec | 6.5 Q2 | Three pipes | **Decided:** Express (lucky), Local (middle), Wrong Way (unlucky) |
| 16 Dec | 6.5 Q3 | Wrong Way: back to the tee, and the shot counts (no extra +1) | **Decided** |
| 16 Dec | 6.5 Q4 | The Express can now and then give a hole-in-one | **Decided:** keep it aimed on the cup's line |
| 16 Dec | 6.5 Q5 | The New York subway theme: Express, Local and Wrong Way, made-up names, no real line symbols | **Decided.** Next: the cut list (section 7) |
| 17 Dec | 7, the build | "I think so? I'd have to see it first"; asked for the drawings. Test after building: "Sure" | Build OK pending the drawings (`build.png`, `L-box.png`); the test is agreed |
| 17 Dec | 7, the build, after seeing the drawings | "Hole 6 still needs some work" | Not OK'd. Asked what to change |
| 17 Dec | What "needs work" means | Not the look or the size: the gimmick isn't used to its full potential. Put the box **before** the corner, as in the original sketch, with crossing pipes that drop the ball at three places round the corner. Right mouth → the far-left exit (furthest from the cup, behind an obstacle that costs about one extra hit); middle mouth → the rightmost exit (closest to the cup); left mouth → an exit past the obstacle, but the ball rolls left, away from the cup | Round 4 to draw. Claude's reading and questions in chat (17 Dec); waiting for confirmation before drawing |
| 17 Dec | Round 4 questions | Sketch and mapping right (right mouth → exit 1 behind the wall, left → exit 2 past the wall rolling left, middle → exit 3 toward the cup). Players learning the best mouth is fine, "the nature of a hole like this". The wall needn't always add a stroke: "it can organically add a stroke". Drop the tray and back-to-the-tee. Names (Express etc.) later | **Decided.** Claude drew round 4 (`round4.png`, §8 to follow after the review) |
| 17 Dec | Round 4 drawing | "Make the obstacle simpler, maybe an odd shape between tubes 1 and 2"; exit 2 rolls away from the hole and exit 3 toward it, both in front of the obstacle | Partly possible: a straight channel can't send exit 2 left, so something must turn it. Claude proposed one hook-shaped block doing both jobs; waiting for the answer |
| 17 Dec | Round 4 as drawn | "Hole 6 is OK" (after seeing `round4.png` again, with the separate wall and kicker) | **Yes: round 4 as drawn** (wall + kicker + bank; the hook-shaped block not taken up). The build and cut list were drawn by the other session the same day (`build.png`, 3 × 12 mm): waiting for the OK |
| 17 Dec | The round 4 build (`build.png`) and §9.3 | "Let's go ahead with our plan, this is what I generally want"; asked whether the issue is that the holes are too small, and where to buy the pipe | **Build OK'd.** The three tweaks in §9.3 are still to confirm. The pipe: 110 mm ("4-inch") uPVC drainage pipe, 5.8 m lengths (`docs/shopping-list.md`) |
| 17 Dec | §9.3's four fixes, and "show me the final plan visually" | "Sure" | **Agreed.** A second adversarial review then changed fix 4 (no felt: check the drop) and refined the others (§9.3). The picture: `final.png` |

## 5. Round 2: the twist box (16 Dec)

### 5.0 Correction (16 Dec, round 3)

The crossings in 5.3 and in `holes/06-pipes/twist-box.png` were checked only where the pipes' centre lines cross. Checked across each pipe's full width (11 cm), the closed pipe clashes with both channels: by up to 2.9 cm, near the mouths and near the exits. So round 2 as drawn can't be built. `clearance()` in `tools/make_hole06_sheets.py` now checks every layout across the full width, and round 3 passes. The rules in 5.2 still hold.

### 5.1 Claude's check of the worry: right

Long, crossing, flexible pipes would hold balls. A ball that stops inside a box can't be reached. There are four reasons:
- **A crossing makes one pipe climb.** Where one pipe goes over another, it has to go up and then down. A soft ball stops at the bottom of the climb, inside the pipe.
- **Flexible duct sags** between its supports, and a ball settles in the low point.
- **Ribbed duct holds a stopped ball.** Claude's geometry, not tested: if the ribs are 6–8 mm apart, a ball sitting between two of them won't roll on until the pipe tilts more than about 8–11°.
- **Length:** a ball stuck out of reach of an arm or a putter can't be got out during play.

**What's good:** you spotted the main risk before anything was bought. Your "PVC pipes cut in half" is part of the fix, because open channels can be reached and need less height where pipes cross.

**What's easy to miss:**
- **The corner is what makes the pipes long.** Pipes that turn a corner inside the box have to bend, and a ball in an open channel jumps out on a bend. So those pipes must be closed, and closed pipes stacked over each other need about 20 cm of height (a rough estimate).
- **The surprise comes from the lid, not from the length.** If players can't see inside, three short pipes surprise them as much as three long ones.
- **Every crossing costs height.** The ramp has to climb that height, so more twist means a harder putt.

### 5.2 Rules for any pipe on this hole

1. **Downhill all the way:** at least 5° everywhere, and steeper for the first 10–20 cm so a slow ball is taken in. No dips and no climbs. (Earlier work: a 3° crest held a stopped ball, and a pipe end with no fall stalls one.)
2. **Short:** under 80 cm, and all of it inside one box with a lift-off lid.
3. **Smooth and rigid:** uPVC pipe, not ribbed flexible duct. If you like the red-duct look, fix some to the outside of the box as decoration, with no ball going through it.
4. **Room for the ball:** 110 mm pipe is about 104 mm inside, and the ball is 42.7 mm. Don't use 50 mm (2-inch) pipe. Inside it's only about 42–53 mm, depending on the kind, so it's barely bigger than the ball, or even smaller.
5. **Crossings:** one closed pipe rides over the open channels. Where it crosses one, its bottom is at least 6 cm above the channel's bottom: the channel's rim is 5.2 cm high, plus the pipe wall and a gap.

### 5.3 The twist box (drawing: `holes/06-pipes/twist-box.png`)

- **The lane:** straight, 420 cm from the tee to the back rail, 60 cm wide (like hole 1). It matches the straight bar on the floor plan, which is about 5 m long (estimated from the unscaled plan).
- **From the tee:** 100 cm of flat grass, then a ramp that rises 14 cm over 100 cm (about 8°).
- **The mouths:** at the top of the ramp, the front of the box has three holes, 10.4 cm wide. Their sills are level with the ramp's top. A ball that hits between them, or is too soft, rolls back down to you.
- **The box:** 70 cm long, 27 cm tall, with a lift-off lid. Players never see inside. Inside are three pipes:
  - **left in, middle out:** an open channel. It falls 13° for 47 cm, then 6°. It's the lucky pipe: the ball leaves it heading 14° to the right, and the cup sits on that line.
  - **middle in, right out:** an open channel. It falls 21° for 23 cm, then 6°.
  - **right in, left out:** a closed pipe that rides over the other two. It falls 5° for 47 cm, then 19°. Where it crosses the channels, its bottom is 6.6 cm above theirs.
- **The exits:** all three come out at green level at the far end of the box. Each pipe lets the ball out at an angle, because it runs diagonally across the box.
- **The box floor:** one board that falls from 7 cm to green level. The open channels lie on it for their lower half. The far wall stops 6 cm short of the floor, so a ball that jumps a channel still rolls out onto the green, and no ball is ever left in the box.
- **The green:** 150 cm long. The cup is 70 cm past the box and 18 cm right of the centre line, on the lucky pipe's line.
- **Speeds (estimates):** a ball leaves a pipe at about 1.3–2.3 m/s, depending on how hard it was hit. At 1.3 m/s it rolls about 1.4 m on carpet (0.6 m/s² drag). So the lucky pipe can carry it to the cup, and now and then into it. The others send it off the rails.
- **Pipe:** about 1.5 m of 110 mm uPVC. One 72 cm piece cut in half lengthways makes both channels. One 79 cm piece stays whole for the closed pipe. It's the same pipe as hole 1's cup sleeves, so buy one length for both holes.
- **Cutting it lengthways:** with a jigsaw at home, with the pipe screwed to a plank so it can't roll. The ball runs on the bottom of the channel, so the cut edges only need sanding. No metal workshop is needed. Each pipe sits on wedges screwed to the box floor, so nothing moves.

### 5.4 How much twist?

| Twist | Inside the box | Mouths' sills | Least speed at the ramp foot, before drag |
|---|---|---|---|
| None: the routes are hidden but don't cross | three open channels | ≈ 9 cm (hole 1's ramp, copied) | ≈ 1.1 m/s |
| Two swap places | a closed pipe over one channel; one straight | ≈ 13 cm | ≈ 1.35 m/s |
| **All three change (the drawing)** | a closed pipe over two channels | ≈ 14 cm | ≈ 1.4 m/s |
| Keep the L, with the pipes turning the corner in the box | closed pipes with bends, stacked | ≈ 20 cm or more (rough) | ≈ 1.7 m/s, hard for kids |

The speeds come from v ≥ √(10gh/7). Turf on the ramp adds drag, so a painted plywood ramp is easier. "All three change" costs only about 1 cm more than "two swap", because both need one closed pipe over the channels.

### 5.5 What's still to work out (after your answers)

- The box's plywood parts and the cutting list.
- The ramp's surface.
- How the channels' ends meet the green without a step.
- A hard putt at the mouths could make a ball jump an open channel where it starts steeply. The sloped floor catches it, but test it with the real pipes before the lid goes on. If balls jump often, cover the first 25 cm of each channel.
- The divider noses between the mouths.
- The rails.
- Where people stand.
- The doorway and the double door (section 2, A and B).

### 5.6 Round 2 questions

1. **Straight or L?** A straight lane with the box in the middle, as drawn? Or keep the L? With an L, the box goes in one of the straight legs, not in the corner.
2. **How much twist:** none, two swap, or all three change (5.4)?
3. **Lucky and unlucky:** should the lucky pipe line up with the cup, so a hole-in-one is possible? (Hole 1 has no ace.) Should one pipe be unlucky, for example by shooting the ball into a corner?
4. **The lid:** fully covered, or a small clear window over the exits so players see the ball shoot out? Do you want red duct on the outside for the look?
5. **The New York story:** what is the box? Keep away from real logos (no subway line bullets).

## 6. Round 3: the L, with lucky and unlucky pipes (16 Dec)

Drawing: `holes/06-pipes/L-box.png` (from `tools/make_hole06_sheets.py`; the numbers below come from its `LB` table).

### 6.1 Claude's check of the two answers

**Keep the L: right, as long as the box isn't in the corner.**
- Pipes that turn the corner need bends, so they must be closed, and closed pipes stacked need about 20 cm of height (5.4).
- Put the box just after the corner, and its pipes are short, straight and point at the cup.
- The corner keeps its own job: you bank the ball off it toward the mouths. That's a skill shot, not only luck.

**Lucky and unlucky pipes: right.** Without them, the surprise is only which hole the ball comes out of. With them, the surprise changes your score, so it matters.
- **What's easy to miss:** chance holes are seasoning. Earlier work suggests two or three on a 10-hole course (doc 13 §5.6). Hole 5 (plinko, skee-roll) is chance too, so keep the rest skill-based.
- **The unlucky pipe costs strokes**, so a stroke cap matters more here. The cap is still a course-wide question.

### 6.2 The design

- **The lane:** an L, 60 cm wide. Leg 1 is 260 cm. Leg 2 is 330 cm along its outer side: 90 cm of deck, the 70 cm box, then 170 cm of green. With the tray, the footprint is about 3.4 × 3.0 m (estimate). It might fit the main room's bottom-left corner without going through the door into the HeartTots Room. Check that against hole 5.
- **The raised deck:** 14 cm high, under leg 1, the corner (with its 45° bank) and the first 30 cm of leg 2. You tee off on the deck. A soft putt stops on the deck, within reach, so nothing has to climb and the next putt at the mouths is short. A ball that hits between the mouths bounces back onto the deck.
- **The box:** 70 cm long and 27 cm tall, with a lift-off lid. Three mouths 10.4 cm wide are in its front face, level with the deck, 12, 30 and 48 cm from the outer rail. The box floor falls from 7 cm to green level. The far wall stops 6 cm short of the floor, so a ball that bounces out of a channel still rolls out onto the green.
- **The three pipes** (each runs downhill all the way; slopes are measured along the pipe):

| Mouth | Pipe | Route | Where the ball ends up |
|---|---|---|---|
| Inner (48 from the outer rail) | **Express (lucky):** open half-pipe | 70 long; falls 14° for 20 cm, then 10°. Out through the far wall, heading 6.5° toward the outer rail | On the cup's line, 70 cm short of the cup. Now and then it drops in |
| Outer (12) | **Local (middle):** open half-pipe | 70 long. Starts with a 30° drop for 13 cm so the closed pipe can pass over it, then falls 6°. Straight out through the far wall | On the green, about 20 cm to the side of the cup: one or two more putts |
| Middle (30), the one everyone aims at | **Wrong way (unlucky):** closed 110 mm pipe | 70 long, falling 5° all the way. It crosses over the Local channel, with at least 0.8 cm to spare across the full width (0.5 needed), and leaves through the box's outer side wall 7.8 cm above the floor | In a shallow tray outside the hole (rim 6 cm or less, fixed down): "wrong way, back to the start" |

- **The cup:** 70 cm past the box, 2 cm off the centre line, on the Express's line.
- **Pipe:** about 1.4 m of 110 mm uPVC. A 70 cm piece cut in half lengthways makes both open channels. A 71 cm piece stays whole for the Wrong way pipe. The same pipe makes hole 1's cup sleeves.
- **Where people stand:** outside the L, and inside its corner. The tray is on the outer side next to the box. Keep it reachable, not against a wall.

### 6.3 Why a raised deck rather than a ramp

The mouths have to be 14 cm up, so the Wrong way pipe can pass over the Local channel and still fall 5°.
- **A ramp** in leg 1 would need about 1.4 m/s at its foot (before drag), and then the ball still has to bank round the corner.
- **A deck** needs no climb at all.
- **The cost:** a hollow deck like hole 1's island, about 60 × 330 cm of 12 mm top on ribs. That's more plywood, to be listed once the design settles.

### 6.4 Still to work out (after your answers)

- The deck and box cutting list.
- The rails: 10 cm above the deck, so 24 cm above the floor along leg 1.
- How the channels' ends meet the green.
- The tray.
- Testing a hard putt at the mouths, with the real pipes, before the lid goes on.

### 6.5 Round 3 questions

1. **The box after the corner, on a raised deck:** does that work for you? Or would you rather have a ramp in leg 1 (harder to play)?
2. **How many pipes:** three, one each of lucky, middle and unlucky? Or more? A fourth needs a box about 75 cm wide, and crossings get harder to fit.
3. **How unlucky:** back to the tee with that shot counted, or +1 as well? Or something milder, such as coming out behind an obstacle?
4. **The lucky pipe:** should it be able to give a hole-in-one?
5. **The New York story:** subway trains, as in Express, Local and Wrong Way (made-up names, no real line symbols)? Or something else?

## 7. The build (16 Dec, after the round 3 answers)

Drawings: `holes/06-pipes/build.png` and `for-the-carpenter/hole-06-cutting.png`, from `tools/make_hole06_build.py` (sizes in its `H6` table; the lane and pipes come from `LB` in `make_hole06_sheets.py`). Claude's proposal, checked by an adversarial review (7.2); the team hasn't OK'd it yet.

### 7.1 What the build adds to the round 3 design

- **The green is raised 10 cm.** A cup needs about 6.5 cm of depth under the surface (design rules), so the green can't lie on the floor. It's a hollow deck like holes 1 and 2, with the same cup: 10 cm of 110 mm uPVC standing on the floor under a 111 mm hole, a 3.6 cm foam pad inside (6.4 deep). Everything in round 3 is measured from the green, so the raised deck is 24 above the floor, the box top 37, and the rails' tops 34 on the deck and 20 on the green.
- **Six modules, each small enough for a car:** D1 tee deck (60 × 100), D2 leg 1 deck (60 × 100), D3 corner deck (90 × 60, with the 45° bank), BX the pipe box (70 × 60), G1 the green with the cup (85 × 60), G2 the far end (85 × 60).
- **Each deck is a hollow box:** side boards stand on the floor and are the rails; ribs stand on the floor between them; the top sits on the ribs. Neighbouring modules bolt together through their touching ribs (two M6 bolts a joint); the box and G1 join with mending plates. Grass goes on in two pieces, one over D1–D3 and one over G1–G2, so no joint shows.
- **The box:** side walls, a front wall with the three mouths (111 mm hole saw, bottoms 23.7 so each pipe's inside bottom is level with the deck at 24), a far wall that stops 6 above the green, a floor sloping 7 over 70 on cleats, and a lift-off lid painted as the subway sign. The pipes sit on offcut cradles.
- **The Wrong Way** leaves through the outer wall at a slant: mark the slot round the pipe (about 11.2 × 24) and jigsaw it. It drops the ball into a tray on the floor beside the box: 30 × 30 inside, an 8 cm rim, a 20 cm back board, 1 cm foam.
- **Plywood:** 4 sheets of 12 mm, S$94.96. The parts use 3.1 sheets' worth, so about half of sheet 4 is spare. Every part is a rectangle the shop can cut; at home: the corner off the corner top, the bank's bevels, the mouths, the cup hole and the slot.
- **Also:** about 1.6 m of 110 mm uPVC, ≈ 3.1 m² of 8 mm grass, foam, bolts, screws, glue and paint (`for-the-carpenter/README.md`).

### 7.2 The adversarial review (16 Dec) and what changed

A reviewer checked the build against the design rules, the parts and the ball's path. Two blockers, both fixed:
1. **The Wrong Way pipe couldn't pass through the front wall.** It runs at 28° to the lane, so a 110 pipe crossing a 1.2 cm wall needs a 13.1 cm hole, not the hole saw's 11.1. **Now:** every pipe's end is cut to its angle and butts against the inside of the front wall, behind a round 111 mm hole whose bottom is level with the deck (24).
2. **The tray was upstream of where the ball lands.** The ball leaves the Wrong Way at 0.9 m/s or more, heading mostly toward the green, so at 1 m/s it was still above the tray's far rim. **Now:** the tray is 30 × 30 inside at x 149–179, screwed against the box (no gap for a ball to wedge, nothing to slide or trip on), with the 20 cm back board at its far end.

Fixes made:
- The Wrong Way slot in the outer wall is about 19 × 11 (marked round the pipe), with its downstream edge opened 2–3 cm so the ball's side doesn't clip it.
- 3D cut to 28.8 so it doesn't clash with 2A at the inside corner; the box floor 4D is 69.2 (bevelled ends); the lid 4E is 70 × 62.4 (it was 2.4 too long); the tray's parts now fit (two of its boards are 30); the bank 3C is cut 45 and trimmed to fit.
- **No up-steps onto the green:** the open channels now end at 1.1 above the green's plywood, resting on its 8 mm grass, and the box floor ends level with the grass (10.8). Checked again: the closed pipe still clears the Local channel (0.55, 0.5 needed), and every slope is 5° or more.
- **The cup:** with the 8 mm grass, a 3.6 cm pad left it 7.2 deep; a 4.4 cm pad makes it 6.4.
- **The lid:** lift-off for testing, then screwed down for the night (at 37 cm the box is a seat, and children would lift it). Its cleats lie flat so they clear the Wrong Way pipe.
- **Grass:** Garden Group's 1 × 2 m pieces can't cover the 260 cm L in one piece; join pieces mid-module, never over a module joint.

Checked and fine: rib heights (22.8 and 8.8), the module joints, the 6 cm gap under the far wall (clears a ball by 1.7 above the grass), the pipe clearances, every module 101.2 or less (fits a car), reach about 30 everywhere, 4 sheets for 3.1 sheets of parts with straight-through (guillotine) cuts. Not fixed (unlikely, and hidden under the lid): a ball could in theory lodge between the Wrong Way pipe and the outer wall inside the box.

## 8. Round 4: the box before the corner (17 Dec)

Drawing: `holes/06-pipes/round4.png` (from `tools/make_hole06_sheets.py`, table `R4`). **Decided by the team member:** the box sits in leg 1 before the corner, as in the first sketch; right mouth → exit 1 (far left, behind a wall, worst); left mouth → exit 2 (past the wall, rolling left); middle mouth → exit 3 (toward the cup, best); the wall costs a stroke organically, not by rule; no tray, no back-to-the-tee; players learning the best mouth is fine; names later. **Claude's proposal (sizes, the drop, the kicker, the bank):**

- **The lane:** an L, 60 wide, both legs 250 along the outside. Tee deck 120 long, 14 above the green (24 off the floor); box 70 long, 27 tall, lift-off lid; the green (corner and leg 2) 10 off the floor, cup at 190 along leg 2. Footprint ≈ 2.5 × 2.5 m, smaller than round 3.
- **Three open half-pipe channels** (110 mm uPVC cut lengthways, about 1.2 m of pipe, no closed pipe). Left → exit 2 and middle → exit 3 run on top at 5°, then steeper to the green.
- **The drop:** three crossing routes in a 60 box need either a 40° plunge (a hard putt flies out) or one route on a lower level. So the right mouth's ball hits a foam-faced stop board 6 inside the mouth and drops 7.5 through a hole onto a low channel running under the other two (4.1°, supported every 25 cm). Crossings clear by 0.58 and 0.82 (0.5 needed).
- **On the green:** a wall 40 long runs from the box face up leg 1 at 20 from the left rail, between exits 1 and 2. Exit 1's ball sits in the corridor behind it with no line to the cup, and plays out through the 10 cm gap by the chamfer. A 45° kicker turns exit 2's ball left against the wall. A 45° bank block in leg 2's outer corner turns exit 3 down leg 2.

**OK'd (17 Dec):** the team member OK'd round 4 as drawn ("OK round 4"). Next: its build and cut list (section 9).

### 8.1 The adversarial review (17 Dec) and what changed

Notes: `holes/06-pipes/review-round4-notes.md`. Four blockers, all fixed in the drawing:
1. A firm putt flew over the drop → the foam stop board.
2. Exit 1 didn't reach the pocket behind a wall from the outer rail → the wall moved between the exits.
3. The kicker sent exit 2 next to exit 1 → fixed by the same wall.
4. A ball that jumps a channel was lost in the box → a false floor sloping to the exits.

Fixes to carry into the build: the bank for exit 3; cross-battens pinning the channels (split uPVC springs); arches about 14 × 10 over each exit in the far wall, and the left channel's 5°→26° bend rounded; angled channel ends (16°, 17°, 30°). Still to test with tape and a real ball: where each exit's ball stops.

## 9. The round 4 build (17 Dec)

Drawings: `holes/06-pipes/build.png` and `for-the-carpenter/hole-06-cutting.png`, from `tools/make_hole06_build.py` (sizes in `H6`; the lane and routes from `R4`). Round 3's build (section 7) is superseded. Claude's proposal, checked by an adversarial review (9.2); **OK'd by the team member 17 Dec.**

### 9.1 How it's built

- **Four modules:** D1 tee deck (x 0–60, y 130–250; plywood top 24, so the mouths' inside bottoms sit level with it), BX the pipe box (y 60–130; walls 37 tall from the floor; lid 62.4 × 70), G1 the green's corner (125 × 60, the 30 × 30 bevel) and G2 leg 2 with the cup (125 × 60). Green plywood top 10, grass 0.8; rails 34.8 on the deck, 20.8 on the green.
- **Hollow decks as on the other holes:** side boards stand on the floor and are the rails; ribs 22.8 (deck) and 8.8 (green) between them; the top on the ribs.
- **The wall (40), kicker (17) and bank (31.1)** are 12 mm boards 10.8 tall, screwed up through the green's top before it goes on.
- **Cup:** 111 mm hole in G2's top at (190, 30); a 10 cm uPVC sleeve glued into it, on the floor, with a 4.4 cm pad: 6.4 deep below the grass.
- **Plywood:** 3 sheets of 12 mm, S$71.22 (2.47 sheets of parts; cleats, cradles and the bank's back from offcuts).

### 9.2 The adversarial review (17 Dec) and what changed

Notes: `/tmp` scratch, summarised here. Three blockers, all fixed:
1. **The low channel (exit 1) ran into the box floor** (its outside bottom was up to 1.1 below the floor's top). **Now:** the floor sits lower, top 16.6 at the front and 10.8 at the back (about 4.8°), so the low channel lies on it all the way (which also meets the "support every 25" rule); the two upper channels sit on cradles 1.2 taller.
2. **The stop board could wedge a ball** (a 4.8 gap less 1 cm of foam, for a 4.27 ball). **Now:** the board sits 8 inside the mouths' wall with its foam face at 7, 18 long, on a block from the right wall; the low channel runs to the front wall, capped there.
3. **Not enough pipe:** the three half-channels are 80.6, 73.4 and 72.8 long. **Now:** about 1.8 m of 110 mm uPVC.

Fixes made: the far wall is full height (60 × 37) with the arches 14 × 10 from 10.8 up, so balls from the green can't roll into the box and the floor's back cleat has something to fix to (the floor, 4D, is 67.8 between the walls); the bank gets a back board (22, offcut) so its triangle is closed; the foam fill gets a hard 3.6 mm top sloping 5° or more toward an exit, so a stray ball still rolls out; 4 screws hold the lid for the night; one corner rib is 58.8 so it doesn't clash; the cup sleeve is glued into G2's top so it travels with it. **To check:** G1 and G2 are 126.2 × 62.4, over the 122 car rule, so measure the boot first. The gap between the wall's end and the bevel is about 7 (not 10): a ball fits.

### 9.3 Claude's play check of the build (17 Dec): four play fixes, agreed 17 Dec

The review checked that the build works; this checks how it plays. Estimates, not measured.
1. **The mouths are small targets.** They are round ⌀11.1 holes with their bottoms at the plywood (24), and the grass sits 0.8 higher, so a ball goes in cleanly only within about ±2.2 cm of a mouth's centre: 4.4 cm of each 18 cm. About a quarter of the wall catches a ball; the rest bounces back and costs a stroke before the pipes come into play. **Correction (17 Dec): arch-shaped mouths don't help.** A ball on the deck goes through only the bottom 5 cm of a mouth, and there an arch and a circle are the same shape; they differ only higher up. **Proposed instead:** small wedges on the deck in front of the wall (offcuts, or printed), about 5 tall and 10–15 deep: one between each pair of mouths and one against each side rail. The whole 60 cm front then funnels into the three mouths, leaving about 8.5 cm open in front of each. A ball aimed at a mouth goes in; one that hits a wedge's point goes into one of the two mouths beside it, which adds a little luck.
2. **Exit 1's way out is 7 cm, not the 10 the round 4 review asked for.** The review's 10 was measured straight up from the wall's end (20, 20) to the bevel (x + y = 30); square to the bevel it is 7.1. A 4.27 ball through a 7 cm diagonal gap is a hard shot, and a ball rolled straight up the corridor hits the bevel and is turned into the wall. Exit 1 could cost 2–3 strokes, not about 1. **Proposed:** shorten the wall from 40 to 36 (it ends 24 from the outer rail), which makes the gap 9.9. From anywhere in the corridor there is still no line to the cup.
3. **Keep the wall, kicker and bank movable until the 20-ball test.** Where each exit stops is calculated with an assumed grass drag (1.0 m/s²). The build screws them up through G1's top before it goes on; instead clamp or tape them for the test, then screw them down from above.
4. **(Added when asked "will it work?") A felt pad where the right mouth's ball lands.** It falls about 7 cm, free, onto the bare uPVC of the low channel. A golf ball on hard plastic bounces back about half its drop (estimate), so 3–4 cm, and a ball that lands off-centre on the curved channel can hop over its rim (5.2) onto the false floor. Glue 2–3 mm felt or EVA foam into the channel's capped upper end, about 15 cm long.

**Verdict (17 Dec): it should work, but it isn't proven.** The idea is plain gravity: three open half-pipes, all downhill, nothing that needs power or timing, and a review fixed the build's blockers. What isn't proven: where each exit's ball stops (calculated, with an assumed grass speed), the drop, and the under-1 cm clearances where the channels cross. It's also the fiddliest box on the course. **So:** build and test the pipe box first, on blocks at deck height (24), before the decks and green. If the crossings won't behave, the fall-back is three channels that don't cross (each mouth straight to its own exit), which is still a playable choice of mouths, without the surprise.

**Agreed (team member, 17 Dec: "Sure").** Then a second adversarial review of the four fixes (notes kept in the session's scratchpad; summarised here) changed them:
- **Fix 4, the felt, is dropped.** The foam stop board stops the ball's centre at s ≤ 4.9, so it lands on bare uPVC before the felt (s 5–20) and meets the felt's edge at 0.1–0.19 m/s, below the 0.18–0.23 needed to climb 2–3 mm; and a 4.1° channel drives only ≈ 0.5 m/s², about felt's drag, so a ball could stall under the screwed lid. The bounce is 3.6–4.7 against a 5.2 rim (marginal), and the false floor returns a ball that hops out. **Now:** leave the channel bare and check the drop in the pipe test; if balls hop out, raise the channel's sides at s 1–8 with pipe offcuts (no channel crosses before s 7.9).
- **Fix 1, the wedges:** the throat is 8.0, not 8.6 (8.6 left 0.3 mm of margin; 8.0 keeps the ball's centre within ±1.9 of a ±2.2 window). The wedges are screwed to the box's front wall (4B), so they stay lined up with the mouths. A putt within about 2 of an inner wedge's point bounces back 10–100 cm: it does not go into a mouth. A straight putt from the tee now goes into the middle mouth within about ±5° (±1.4° before), so the best mouth is easy to hit; the team accepted "the best route is also the easiest shot" in round 4.
- **The stop board** is 21.5 long (from the right wall to 38.5): balls off the right wedge come in at about 40° and met the 18 board within 0.4–2.8 of its end. It still clears the middle channel.
- **Fix 3:** the blocks stand on the grass, not the plywood (testing on bare plywood gives the wrong drag). Test with them weighted; then mark them, drill 2–3 pilot holes down through the green on each mark, stand G1 on its edge, and screw up through the holes while someone holds the block. Not angle brackets: both sides of the wall and the kicker are in play.
- **The test is two steps:** the box and the tee deck first (pipes: every ball out of its exit, none stuck or hopping out, firm putts off each wedge too, as they come in at 23–43°); then the green with its grass (where balls stop). The box alone can't show where balls stop.
- **Exit 2 and exit 1 cost more than drawn first.** From much of exit 2's stopping area the kicker's end blocks the cup (about one extra stroke). Exit 1's way out (9.5 from the wall board's corner) leads to the bank's square back (x 58, y 0–22), which blocks every line from the corner to the cup, so exit 1 costs about two extra strokes. Best way out: putt straight up the corridor from 12 or more off the rail, off the bevel. To make it about one, the bank's back could be sloped (not decided).
- **Fix 2 holds:** no line to the cup from anywhere in the corridor (best clearance 0.14 against 2.135 needed).
- **Drawn:** `final.png` (the picture for the team), `build.png` and the cutting diagram (4G 21.5 × 12; wedges 7E and 7F from offcuts), all from `tools/make_hole06_build.py`; `round4.png` with the wall at 36.

## Sources

- Team deck, slides 1 and 9 (15 Dec): `reference/team-deck-2026-12-15/01-floor-plan.jpg`, `09-hole-6-pipes.jpg`.
- The Yard plan and the door positions (from the team's sketch, approximate): `venue/yard-plan.png`, `tools/make_yard_sheets.py`.
- Golf ball diameter, at least 42.67 mm: R&A and USGA, Equipment Rules, Part 4.

## 22 Dec: the simple version (answers log)

**The team member:** carpenters can't take on last-minute work this complicated, so give them only the wooden shape, nailed together. No ribs or extra layers beyond what it needs to stand, no decorations or 3D prints; the cut-outs for them stay, and the team fits them. Hole 6 loses its pipes. One copy for the carpenter, one for the team.

**What Claude did here:** 29 pieces (was 60). **No pipes (team, 22 Dec).** Three mouths, one covered ramp, and an angled board in the corner. The kicker, wall, bank and wedges are gone too. The play is new and untested, and it needs a new name. Overall 252.4 × 242.4. Sizes: `tools/make_skeleton_model.py`. How the simplification was done is Claude's proposal.

## 23 Dec: the colours (answers log)

**The team member** (sketches on the team copy, and a list): "brown borders, grass, red blue yellow colour for the holes". The paints are Nippon Paint chips they picked.

**In the model now:** Wooden Door (NP N 3136 A): side and end boards, angled board; Grass: tee, ramp and green; Tremont Blue (NP PB 1519 A): left tunnel; Talk Of The Town (NP AC 2070 A): middle tunnel; Deep Marigolds (NP AC 2054 A): right tunnel. The three tunnels are blue, red and yellow from the left as you play: round each mouth and along the lid. This replaces the lid sign. Picture: `docs/colours/hole-06.png`; codes and amounts: `docs/colours/README.md`.

## 24 Dec: pipes again, and hiding the exits (answers log)

**The team member:** what shapes do the pipes need to be, they're not all straight, right? How would they overlap to come out in different places? There's no backboard, so players can see which mouth leads where; not seeing the pipes is best.

**What Claude did:** checked first: the current box has one open ramp and no pipes, and its low end was open. **Hiding:** a plain board across the top and a felt curtain in strips under it. (First drawn with three openings; a fresh reviewer showed the 5 wide posts between them could hold a ball.) **Shapes:** partly right. One pipe can be straight; two that swap sides must pass one over the other, and with only 13 of fall that needs one gentle bend each, not elbows. Both bending at the crossing itself would touch, so the low one bends 24 after the mouths and the high one 24 before the exits, and the low one loses its top half after its first 12. Gap 1.1 on paper (`pipe_gap` in `tools/make_bridge_taxi_plans.py`). Left mouth → middle exit, middle mouth → left exit, right mouth → right exit. This is simpler than round 4: no drop, no stop board, one crossing. **Not decided:** pipes or ramp. Not tested.

## 24 Dec: the pipes come back (answers log)

**The team member:** "Bring the pipes back."

**What Claude did:** made the idea buildable by the team. The middle pipe's bend rests on a 60 × 19 board, 24 behind the mouths; the left pipe hangs by two cable ties from a 60 × 4 board under the lid, 44 behind the mouths. Both boards come from hole 7's leftover sheet. The half pipes overlap 3 like roof tiles, so no step faces the ball. `pipe_gap` in `tools/make_bridge_taxi_plans.py` fails if a pipe touches another pipe, a board, the lid or the exit board. A half pipe holds a ball entering at up to about 2.6 m/s (worked out, not measured), so the test includes hard putts. The 17 Dec funnel wedges are offered again in the team copy, if putts keep bouncing off the front.

## 24 Dec: the full version comes back (answers log)

**The team member:** "bring back the more complicated hole with the pipes. This doesnt make sense at all like why isit so easy. This was the whole gimmick."

**What went wrong:** Claude had brought back a simplified version (one crossing, one straight pipe) instead of the hole the team approved on 17 Dec.

**What Claude did:** round 4 (sections 8 and 9) again, in the simple frame. Every height moved up by 6.5 together, so its routes fit unchanged. What's different from 17 Dec:
- **The false floor** is one board (T, 68.5 × 59.6, 2 mm short at each side so it lifts out) under all three pipes. The right mouth's pipe lies on it, and a ball that hops out rolls down it to the exits. No foam filling.
- **Printed stands** hold the two upper pipes at the exact height and slope, in place of cradles cut by hand. The wedges are printed too.
- **The middle pipe bends 34 in,** not 28, so its stand clears the low pipe. Measured as solids: left over right 0.9 apart, middle over right 1.1 (0.6 before).
- **The stop board is 21,** not 21.5: at 21.5 it grazed the middle pipe.
- **The far wall with three openings** is now a plain board across the top, with a felt curtain and offcuts between the exits.

## 27 Dec: the pipes measure 10 × 98 (answers log)

**The team member:** "The pipes are 10x98. How would we cut them so that there is no interference and enough clearance for the ball?" Taken as half pipes, 10 across and 98 long; inside or outside wasn't said.

**What Claude did:** kept the routes and drew the saw marks (`pipe-cuts.png`, from `cut_marks` and `cuts_sheet` in `tools/make_bridge_taxi_plans.py`). A 98 half is long enough for each route on its own (the longest needs 84.7), so three halves do it. Rebuilt as solids from the printed marks: they sit flat on the front board and touch nothing.

| On paper, cm | 10 is the outside | 10 is the inside (≈ 11 outside) |
|---|---|---|
| Left pipe over the low pipe | 1.5 | 1.0 |
| Middle pipe over the low pipe | 1.7 | 1.2 |
| Above the ball in the low pipe | 2.2 | 2.2 |

- **Straight pipes can't work:** without the bends the upper pipes would hit the low one, so the left keeps its bend 54 in and the middle 34 in.
- **The printed stands fit a 10 pipe as they are:** same height, about 0.5 loose at each side.
- **A fresh reviewer checked it (27 Dec):** every saw mark is right. Two of Claude's tips were wrong and are fixed. (1) The **raised right edge at the drop is a must**, not a "maybe": a ball 0.2 right of the mouth's middle already lands on the low pipe's edge (0.7 with an 11 pipe), and one that goes over gets stuck by the exit, where the gap is 2.8. (2) If the crossings are tight, trim the low pipe's **right edge only, 24–35 and 49–60** behind its front, not both edges from 8 to 65: elsewhere nothing above keeps the ball in.

## 28 Dec: the back panel (answers log)

**The team member** sent eight photos and a list of what isn't done. Here: "the back panel for the pipes to come out of", and cutting the pipes. The panel is the 24 Dec exit board, 60 × 13, unchanged. The stop board (21 × 12) doesn't show in the photo either, so both are in the new wood pack.
