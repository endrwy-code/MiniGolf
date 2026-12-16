# Hole 5: the wooden ramp (working sheet)

Started 16 Dec. This is a working sheet: the team's idea, the facts that fill its gaps, the questions to settle, and the answers as they come. Nothing here is decided until the answers log says so.

Picture: `reference/team-deck-2026-12-15/08-hole-5-wooden-ramp.jpg`. Deck summary: `docs/24-team-deck.md`.

**Where it stands (16 Dec, round 2):** the team member chose **idea B, the Arcade Board** ("Ok lets do B"). The design is in **section 9**, and it wins over sections 4 and 5 where they differ.
- **Drawings:**
  - `holes/hole-05-look.png`: how it looks from behind the tee, and how it plays.
  - `holes/hole-05-plan.png`: from above and from the side, every size in cm.
  - `holes/hole-05-cutting.png`: two 12 mm sheets and one 3.6 mm sheet (S$59.23), and the parts list.
- **Made by:** `tools/make_hole05_build.py`. The odds come from `tools/hole05_board_sim.py`.
- **Round 2 questions:** section 9.10.
- **Round 1 (the four ideas, the physics):** sections 2–6, kept for the reasoning.

## 1. The idea, as the team described it

- **Deck, slide 8:** "Wooden ramp". Surface: a wooden ramp. "Buy ramp, drill holes in."
- **Deck, slide 3:** "Call up carpenters to see if they can drill holes into skateboard ramps; ask a few carpenters, while buying the ramp (factory people)."
- **Two reference photos:**
  - A Pac-Man board: an upright board full of round holes of several sizes, painted as a Pac-Man maze, with two ropes and wooden handles.
  - A "Skee Roll" carnival lane: a long wooden lane with side walls and a foul line, ending in a raised board with three round holes stacked one above the other.
- **The floor plan (slide 1):** hole 5 is at the bottom of the HeartTots Room, an angled lane. Hole 6's long lane starts beside it and runs through the shared wall into the main room.
- **The team member (16 Dec):** "there are two references basically drilling multiple holes into one golf course. How do you envision this course being played out? Give me ideas."

## 2. Claude's check: partly right

### 2.1 What's right

- **A ramp with several scoring holes is a proven game.** The Skee Roll is a carnival take on the arcade classic, and golf versions exist: you putt instead of roll.
- **Every putt ends somewhere that scores, so it's fast.** Hole 1 takes a group about 4 minutes; this hole can take about 1. It's the hole that buys back time for the slow ones (deck Q3, "10 min a team").
- **It's cheap.** A plywood ramp is about S$25–40 of wood at Sing Mah Hup Kee's prices.
- **It's a good show for the queue.** The ball climbs, hesitates and drops, and everyone waiting can see it.

### 2.2 The two photos are two different games

- **The Skee Roll transfers to golf almost directly.** You roll a ball up a lane and it drops into one of three holes on a steep board; the higher the hole, the more it's worth. Putt instead of roll and it's a golf hole (ideas A and B).
- **The Pac-Man board isn't putted.** As far as the photo shows, it's a rope-steering game of the "Jeu Gruyère" kind: players pull two ropes to carry the ball up the board, the holes are traps, and the target is at the top ([Make: Jeu Gruyère](https://makezine.com/projects/the-game-of-jeu-gruyere)). You can't putt up an upright board. Two things carry over:
  - **Holes as traps,** with one real target at the top (idea C).
  - **The look** of a board full of holes.
- **The steering game itself** could be one of the event's life-sized games, outside the golf (section 4, idea F).
- **Trademarks:** Pac-Man and its ghosts belong to the game's publisher, and "Skee-Ball" is a registered brand. Use the ideas, not the characters or names (CLAUDE.md: no real logos or trademarks). "Skee Roll" is someone's product name, so our hole needs its own.

### 2.3 "Buy a ramp, drill holes in": the hard way

- **Where does the ball go after it drops?** Plastic skate ramps, like the modular ones on slide 14, are moulded and usually hollow or ribbed underneath (not checked for a particular model). A ball that drops through a drilled hole falls inside the ramp, out of reach, unless there's a cup under each hole. The ribs may also sit exactly where a hole needs to go.
- **The shape:** a kicker curves up at the top to launch a wheel. A golf ball that reaches the lip takes off (CLAUDE.md, lessons).
- **Not walk-in:** hole 1's search found skate ramps only online, at S$64–174 (Desertcart, Shein), or second-hand on Carousell (`holes/hole-01-liberty.md` §4).
- **No carpenter is needed for the holes.** A 111 mm hole saw (already on hole 1's list) or a jigsaw cuts a hole in plywood in a minute. The shop's panel saw can cut the long straight pieces.
- **So build the ramp from plywood.** It costs less than a bought ramp, the holes go exactly where you want them, and a cup or a tray can go under each one.
- **A bought ramp still works** only if someone already owns one with a flat top and an open underside. Then the holes go in the flat top.

### 2.4 What's missing

1. **What decides which hole the ball ends in?** This is the main design question, and the photos answer it differently: pace (the Skee Roll), dodging (the Pac-Man board) or luck (a board full of holes). Section 4 gives four answers.
2. **Physics on a slope:** a hole only catches a slow ball, and a low hole can "shadow" the one above it (section 3).
3. **Where the ball goes after it drops:** a cup you reach into, or a tray that rolls it out to the side.
4. **What an overhit does:** without a gutter or a back wall, it flies off the top.
5. **Scoring:** points (10, 50, 100) or strokes (deck Q4). Hole 5 forces the choice, so section 4 shows both.
6. **New York:** the hole has no New York theme yet. A wooden ramp and a carnival lane point straight at Coney Island's boardwalk and arcades.
7. **Holes 4 and 9 play the same game.** Hole 4 is three target holes in a marquee (10, 100, 50), and hole 9 is hoops and buckets for points. If hole 5 is also "aim at a target for points", three of eight holes feel the same. Hole 5 can be the hole about pace instead.
8. **The floor plan runs hole 6 through a doorway.** On the deck's plan, hole 6's lane leaves hole 5 and crosses the HeartTots wall at about the lower door on the team's sketch (≈ 11.6 m from the stage-end wall in `floorplan/yard/yard-plan.png`, position approximate). A lane on the floor of a doorway blocks the door path and is a trip point (CLAUDE.md). What does "joined" mean (section 6, Q6)?

## 3. The physics of holes on a ramp

These rules apply to every idea. The figures are Claude's estimates from a simple model: carpet drag 0.6 m/s² (doc 14), painted plywood 0.15 m/s² (the 3D model's notes), and a ball that falls freely once it's over the hole. The model is in `tools/make_hole05_sheets.py`. Test on a real plank before cutting (5.2).

1. **A hole only catches a slow ball.** A centred ball drops into a 10.8 cm hole only below about 1.3 m/s; a 10 cm gap across the ramp catches below about 1.2 m/s. Anything faster hops across.
2. **So a low hole shadows the one above it.** A hole swallows every ball that would have stopped within a "catch zone" beyond it. For a 10.8 cm hole that zone is:

   | Ramp angle | 10° | 15° | 20° | 30° |
   |---|---|---|---|---|
   | Catch zone | 62 cm | 42 cm | 32 cm | 20 cm |

   A second hole straight above the first, and closer than that, never gets a ball. That's why the Skee Roll's target board is steep and its three holes are close together. On a gentler ramp, spread the holes out or stagger them sideways.
3. **Every ball that stops on a ramp of 5° or more rolls back.** A ball that stops between two holes drops back into the lower one, if it's on line and the holes are close enough (about 40 cm at 15°). So nearly every putt ends in a hole, which is why this hole is fast.
4. **The line matters more than you'd think.** A ball drops only if its centre passes within about 4–5 cm of a round hole's centre. Over 2.5–3 m, that's a precise putt, so a single column of round holes means most balls miss sideways and roll back. There are three fixes:
   - gaps across the full width of the ramp, so the line doesn't matter (idea A);
   - several holes in each row (idea B);
   - a funnel that steers the ball to the middle, which costs it speed unpredictably.
5. **Too hard flies off the top.** A gutter behind the top hole makes an overhit a miss, so pace matters both ways. A padded back wall bounces fast balls back down into the top hole, which rewards the hardest hit. If the hole is about pace, use the gutter.
6. **The climb.** To roll up a height h, a ball needs at least √(10gh/7) at the ramp's foot, before drag. A 30 cm climb (ideas A and B at 15°) needs 2.05 m/s, and with the 150 cm flat approach the top band is the same as a 4.4–5.5 m putt on carpet. That's firm for small children, so give them a forward tee 50–75 cm closer.
7. **Curve the joint between flat and ramp.** A sharp kink makes a fast ball hop. A 3.6 mm plywood skin bends easily round a curve of about 60 cm radius (6 mm already bends to about 0.6 m across the grain: backlog research, `docs/working-papers/kulnari-research.md`).
8. **No lips.** Any lip over 2–3 mm stops slow balls (same research). Printed rims must sit flush.
9. **No ball traps by accident.** Gaps of about 24 mm between parts trap balls (CLAUDE.md, lessons). The 10 cm gaps in idea A are on purpose; check every other join.

## 4. Ways to play it

Drawn side by side, at the same scale: `holes/hole-05-ideas.png`. All sizes are in cm and are first guesses.

### A. The Ladder: how hard you hit (Coney Island boardwalk)

**How a group plays it:** each player putts once from the tee, along a 150 cm flat boardwalk and up a 15° ramp crossed by three 10 cm gaps. The ball climbs, slows, stops and drops back into the gap just below where it stopped. It rattles onto a tray underneath and rolls out of a little window at the side, next to its number. The lowest gap scores 3, the middle 2 and the top 1. A ball too soft to reach the first gap rolls back to you, and one hit too hard flies over the top into the gutter. Either way it scores 4. Read from the bottom, the gaps count down **3, 2, 1**: a midnight countdown built into the score.

- **Why it works:** only the strength of the putt matters, so a child has the same chance as an adult. In the model, each band is about 1 m wide in flat-carpet terms (below), so a typical player lands in the band they aim for about half the time.

  | Putt strength, as the distance it would roll on flat carpet | Result |
  |---|---|
  | under 2.3 m | rolls back to you: 4 |
  | 2.3–3.5 m | lowest gap: 3 |
  | 3.5–4.4 m | middle gap: 2 |
  | 4.4–5.5 m | top gap: 1 |
  | over 5.5 m | over the top into the gutter: 4 |

- **Size:** about 280 × 65 cm, 30 cm high at the top, plus a sign.
- **Build:** the easiest of the four. Two plywood side boards (they're the supports and the rails at once), four plywood treads screwed across with 10 cm gaps between them, a sloping tray underneath and a gutter at the top (a 110 mm uPVC pipe cut in half, like hole 6's). No hole saw is needed.
- **Points instead of strokes:** label the gaps 10, 50 and 100.

### B. The Arcade Board: where you aim, and how hard

**How a group plays it:** the same lane, but the ramp is 90 cm wide, with six round holes in a 3-2-1 pyramid: three low (3), two in the middle (2) and one at the top (1). The line picks the column and the strength picks the row. A ball off line slips between the holes and rolls back to you: 4.

- **The rule:** rows 30 cm apart work at 15° only because no hole sits straight above another closer than 42 cm (section 3, rule 2). Keep the stagger.
- **Build:** easy. Use the hole saw and six cups made from offcuts of 110 mm uPVC pipe with soft bottoms (hole 1's cup sleeve). The ball sits in its cup, so everyone sees the score.
- **Watch for:** it plays a lot like hole 4's marquee. Keep "aim at a target" for one of the two.

### C. Manhole Dash: dodge the holes (the Pac-Man idea, as golf)

**How a group plays it:** a 7° street, 170 cm long and 90 cm wide, with a cup and flag near the top and six open manholes in the way. Get the ball past them into the cup. Fall into a manhole and "the sewer spits you back": +1 stroke and play again from the tee. A ball that stops on the street rolls back off it toward you. Cap it at 4 strokes.

- **Why it's different:** it's real golf, with several shots and a cup. Line and pace both matter, with some luck when a ball clips a trap.
- **Watch for:**
  - The ball is slowest near the cup, so the traps near the cup catch most balls. Place them there on purpose, or keep them away.
  - Printed manhole rims must sit flush (section 3, rule 8).
  - It takes 2–3 minutes a group, against about 1 for A.

### D. Putt and Drop: skill up, luck down (both photos at once)

**How a group plays it:** putt up a 10° ramp to a crest 16 cm high. Too soft rolls back to you (+1, try again). Over the crest, the ball rattles down a 12° board of pegs into one of five slots, marked 3, 2, 1, 2, 3.

- **Why:** chance evens out children and adults, and a peg board is the best show for the queue.
- **Build:** the hardest of the four. About 90 pegs, 7.1 cm apart centre to centre and standing at least 3.5 cm proud, drilled through a jig. Slots at least 5.5 cm wide, and a crest that can't hold a slow ball. The numbers come from the earlier plinko research (doc 14, in the backlog).
- **Watch for:** luck holes are seasoning, so one or two on a course is plenty (doc 13 §5).

### E. Ambitious: hole 5 decides where hole 6 starts

The deck's plan joins hole 5 to hole 6, and hole 6 has "3 different pipes, 3 different holes". Under idea A or B, each gap or row of holes could feed its own pipe, which carries the ball out to one of three tees on hole 6: an easy tee for a 1, a hard one for a 3. Your hole 5 shot then sets up your hole 6. It's great fun, but it ties two holes' build and timing together, and the pipes mustn't cross a door path. Only worth it if that's what "joined" meant (Q6).

### F. The rope-steering game itself

If what you loved in the Pac-Man photo was the steering, build it as one of the event's life-sized games: an upright board, two ropes, a ball, and holes as traps. It's a separate build from the golf, so it doesn't count against hole 5. The Make article has a build.

### How they compare

| | A Ladder | B Arcade Board | C Manhole Dash | D Putt and Drop |
|---|---|---|---|---|
| What decides it | how hard | where and how hard | dodging, then the cup | mostly luck |
| Putts | 1 each | 1 each | until it's in, cap 4 | 1 each (+1 if it rolls back) |
| Group of 4 (estimate) | ≈ 1 min | ≈ 1.5 min | 2–3 min | ≈ 1.5 min |
| Size (cm) | ≈ 280 × 65 | ≈ 280 × 95 | ≈ 285 × 95 | ≈ 300 × 65 |
| Build | easiest | easy | medium | hardest |
| Rough cost (estimate) | S$60–120 | S$80–150 | S$100–170 | S$100–200, and the most labour |
| Overlaps | none | hole 4 | none | fine if holes 4 and 9 aren't luck-based |

The costs are estimates: only the plywood prices come from the price list. Each fits in the lower half of the HeartTots Room (4.5 m wide, measured) with room to spare. Keep it clear of the two doors on the shared wall.

## 5. Claude's lean (not a decision)

### 5.1 Idea A, the Ladder, as Coney Island's boardwalk

- **It's the only one that's about pace.** Hole 4 is about aim and hole 9 about targets, so it gives the course a different skill.
- **The quickest hole:** one putt each, and every ball comes back by itself.
- **The easiest build:** planks with gaps, no hole saw, and no cups to fish balls out of.
- **Fair to children.**
- **The theme comes free:** the wooden ramp is the boardwalk.
  - Dress it with the red-and-white stripes from the Skee Roll photo.
  - Put a Ferris wheel on the sign, made from a bicycle wheel (buy it with hole 2's wheels).
  - Call it something like "Boardwalk Roll".
  - "Coney Island" is a place name, so it's fine. Avoid the names of real rides, stands and brands.
- **Upgrade once it works:** make the top step a round "jackpot" cup instead of a gap, which adds a touch of aim to the ace.

### 5.2 Test before cutting (15 minutes)

1. Prop a plywood offcut about 120 cm long at 15° (30 cm up at one end). Hole 1 leaves about 40% of a 12 mm sheet spare (`holes/hole-01-liberty.md` §7.3).
2. Putt 20 balls from 150 cm back on carpet, at different strengths.
3. Mark where each ball stops on the ramp with masking tape.
4. Put the gaps where the marks split into three groups.

The model's 25, 55 and 85 cm up the ramp are only a starting point.

## 6. Questions for you

Answer in your own words; short is fine. **1, 2 and 6 decide most of the rest.**

1. **Picture a group of four at hole 5.** Does each player putt once and see where it lands (A, B, D), or keep putting until it's in the cup (C)?
2. **What should decide the score:** how hard you hit (A), where and how hard (B), dodging the traps (C), or luck (D)? Or a mix: say which.
3. **The Pac-Man board:** what drew you to it? The look of a board full of holes, the rope-steering game, or the holes as traps?
4. **The theme:** Coney Island boardwalk, the 3-2-1 countdown to midnight, a street with manholes, or your own?
5. **Scoring for the whole course:** strokes or points (deck Q4)? Hole 5 can be labelled either way: 3, 2, 1 with 4 for a miss, or 10, 50, 100.
6. **The plan joins hole 5 to hole 6 across the wall.** What did you have in mind: does the ball travel from 5 into 6 (idea E)? And is there a door at that spot?
7. **The ramp:** has anyone already bought or been offered a skate ramp, or shall we go with plywood?
8. **Children:** a forward tee for small kids, 50–75 cm closer?

## 7. Shopping: a first pass

Things every idea needs. The full list comes once the idea is chosen.

| Item | For | Where | Found |
|---|---|---|---|
| 12 mm plywood (sides, treads, base) | All | Sing Mah Hup Kee, 1078 Eunos Ave 6, or Chip Seng Timber nearby, which is listed as cutting (`holes/hole-01-liberty.md` §7.3) | S$23.74 a sheet (the team member's price list, 15 Dec); hole 1's spare may cover part of it |
| 3.6 mm plywood (curved joint, tray) | All | Same | S$11.75 a sheet; hole 1 leaves about 85% of one spare |
| 110 mm uPVC drain pipe | A (gutter cut in half), B and C (cups) | Hardware or plumbing shop | Not checked; hole 1 estimates S$10–30 for an offcut |
| 111 mm hole saw | B, C | Hardware shop; already on hole 1's list | Hole 1 estimates S$35–60 |
| Paint, varnish, masking tape | All | Hardware shop | Not checked |
| EVA or rubber pads (so it doesn't slide) | All | Hardware shop | Not checked |
| A bicycle wheel (the Ferris wheel on the sign) | A, themed | Buy with hole 2's wheels | Not checked |

## 8. Answers log

| Date | Question | Answer | Decided? |
|---|---|---|---|
| 16 Dec | How could hole 5 play? | The team member asked for ideas: "two references basically drilling multiple holes into one golf course". Claude's ideas A–F (section 4) and its lean, A (section 5) | No: round 1 questions in section 6 |
| 16 Dec | Which idea? | "Ok lets do B": the Arcade Board. Asked how it will look, how it plays and how it's built | **Yes: idea B** (team member). Claude's design in section 9 is a proposal |

## 9. Round 2: the Arcade Board (idea B), designed (16 Dec)

Drawings: `holes/hole-05-look.png` (how it looks and plays), `holes/hole-05-plan.png` (sizes), `holes/hole-05-cutting.png` (cut list). All sizes are in cm and come from `H5` in `tools/make_hole05_build.py`. The odds come from `tools/hole05_board_sim.py`: they're model estimates, not measurements.

### 9.1 Claude's check of the choice: right, with two things to watch

- **Right:**
  - It's the team's own reference, the Skee Roll photo, turned into a putt.
  - It asks for two skills, aim and pace, so it plays more like golf than the Ladder would.
  - It's still a plywood box you can build in about two days.
  - The arcade look suits it.
- **Watch 1: hole 4 is next door and plays the same game.** Hole 4's marquee is also "aim at holes for a score", in the same room. One of the two needs a different twist (Q3).
- **Watch 2: the first-guess layout missed too often.** In the model, round 1's six equal holes left about a third of the lines up the board with no hole on them, and 30–65% of putts missed every hole. Section 9.3 changes the layout:
  - 79% of lines now have a hole on them.
  - An average player going for the ace still misses about 4 putts in 10, mostly by hitting too hard into the gutter. That's why rule 3 gives a second try: with it, about 1 player in 5 ends on a 4.

### 9.2 How it plays

**The rules (proposal):**
1. Each player putts once from the tee, up the ramp.
2. The hole it drops into is the score: the top hole 1, the middle two 2, the bottom three 3. Lift the ball out of its cup.
3. If it rolls back to you or goes into the gutter, putt once more, +1. Two misses: write 4 and move on.
4. Next player. A group of four takes about 2 minutes (estimate).

With points instead of strokes, the holes are worth 100, 50 and 10, and a miss scores 0.

**What players see:** the ball runs up the painted planks, slows on the slope, and either drops into a hole or stops and rolls back, crossing the holes again on the way down. Everyone in the queue can see where it ends.
- The ace is small and straight up the middle.
- The bigger 3s on the sides catch the near misses.
- Going for the ace is always the best plan, which is how an arcade game should feel.

**Odds from the model, going for the ace with one putt:**

| Player | Ace (1) | 2 | 3 | Rolls back | Gutter |
|---|---|---|---|---|---|
| Good putter | 53% | 14% | 4% | 12% | 18% |
| Average | 23% | 27% | 7% | 13% | 31% |
| Beginner | 12% | 30% | 8% | 13% | 37% |

**With rule 3 (one more putt after a miss):**

| Player | Average score | Ace | Scores 4 | Putts each |
|---|---|---|---|---|
| Good putter | 1.75 | 53% | 10% | 1.3 |
| Average | 2.36 | 24% | 21% | 1.4 |
| Beginner | 2.72 | 11% | 29% | 1.5 |

**Putt strength:**
- The ace needs a medium putt, the same hit that would roll about 3.4 m on a carpet green.
- The 2s need a 2.6 m hit and the 3s a 1.9 m hit.
- The surface is varnished wood, so hitting too hard is the most common miss (the gutter column).

**Where players stand:** beside the run-up, outside the rail, as on hole 1. Nobody stands on the hole.

**What the model assumes:** a player's direction varies by 1° (good), 1.75° (average) or 3° (beginner), and their strength by 6%, 10% or 15%. That's a guess, so test it (9.9).

### 9.3 What changed from the round 1 sketch, and why

| | Round 1 sketch of B | Now | Why |
|---|---|---|---|
| Ramp angle | 15° | **12°** | A gentler putt, so less force is needed |
| Inside width | 90 | **80** | Less board with no hole on it |
| Holes | six ⌀10.8 | **3s: ⌀14, ⌀10.8, ⌀14 · 2s: ⌀13, ⌀13 · 1: ⌀10.8** | Bigger holes on the sides catch near misses. The ace stays small. The middle 3 stays small, so it doesn't swallow balls heading for the ace (section 3, rule 2) |
| Rows, up the slope from the foot | 30, 60, 90 | **45, 75, 105** | The cup boxes need about 7 cm under the bottom row. At 45 the lowest box corner clears the floor by 1.3 cm |
| Tee to the foot of the ramp | 130 | **98** | Shorter putts stay straighter |
| Surface | carpet run-up | **varnished plywood everywhere** | The deck says "wooden ramp". Cheaper, no carpet joins, a gentler putt, and slightly better odds in the model |
| Top of the ramp | gutter | **gutter (kept)** | Too hard must cost something, or the hardest hit wins. Fallback in 9.9 |

**Together**, for an average player going for the ace with one putt, the changes take the model's ace from 19% to 23%, and its misses (rolled back or into the gutter) from 63% to 44%.

### 9.4 How it looks (Claude's proposal)

- **Coney Island boardwalk arcade.** Natural varnished wood with painted planks running up the lane (they double as aiming lines, with a dashed centre line). Red rails, red rings painted round each hole, and the score painted under each hole.
- **The sign:** an arched board 98 cm tall at the top of the ramp, in red and white stripes like the Skee Roll photo.
  - A cream panel carries the name and "top 1 · middle 2 · bottom 3".
  - Marquee bulbs round the arch: a warm-white LED string, for the glow-lighting brief.
  - The name is a placeholder, **"BOARDWALK ROLL"**. Avoid real brand and ride names ("Skee-Ball", "Wonder Wheel", "Cyclone", any food brand).
- **Optional:** a bicycle-wheel Ferris wheel on top of the sign (buy it with hole 2's wheels). It must be screwed down, not loose.
- **Placement:** the sign end goes against a wall of the HeartTots Room, with the tee facing into the room. It needs about 1 m of standing room behind the tee and along one side, clear of the door paths.

### 9.5 How it's built

**Two modules that bolt together on the flat**, so each one fits a car:
- **Module 1, the run-up** (102.2 × 82.4 × 11.2): a 12 mm base on the floor with rails screwed on its edges, and a 3.6 mm skin glued between them.
- **Module 2, the ramp box** (151.2 × 82.4 × 37.5, plus the sign):
  - **Frame:** two side boards, which are both the frame and the rails, with four cross ribs standing on the floor between them.
  - **Curve:** three curved formers make the joint into the slope (radius 150).
  - **Deck:** a 12 mm deck on the ribs.
  - **Skin:** one 3.6 mm sheet glued over the formers and the deck in a single piece. The ball never crosses a joint except the hairline where the modules meet, on the flat.

**Layers:** 12 mm for the structure, plus a 3.6 mm skin over the whole playing surface. The skin is what makes the curve smooth and hides every joint.

**The holes:** cut through skin and deck together after gluing.
- The two ⌀10.8 holes: hole 1's 111 mm hole saw.
- The ⌀13 and ⌀14 holes: a jigsaw and a string compass.
- Sand every edge smooth and very slightly rounded. Tape the line first, so the skin doesn't splinter.

**The cups are plywood boxes, not pipe.**
- Under each hole hangs a box of 12 mm offcut sides (6 cm), square to the deck, with a 3.6 mm bottom and 1 cm of foam inside.
- That's 6.6 cm deep to the foam, which meets the 60–68 mm rule. The inside is the hole + 1 cm, so fingers can lift the ball out.
- Why not pipe: 160 mm drain pipe for the big holes is sold in long lengths at high prices (one listing: NZ$565 for 6 m), and offcut boxes cost nothing.

**The gutter:** 12 wide and 8 deep at the top of the ramp, with felt on its floor. The sign is its back wall. Balls sit there until a player picks them out from the side.

**The sign:** stands on the floor between the side boards, held by four steel angle brackets and the gutter floor. It unscrews for transport.

**The build order** is on the plan sheet: shop cuts, then module 1, the ramp frame, the deck and skin, holes and boxes, gutter and sign, paint and varnish, and a test.

### 9.6 Materials and cost

| Item | Amount | S$ |
|---|---|---|
| 12 mm plywood (L.T, E0) | 2 sheets | 47.48 (found: the team member's price list) |
| 3.6 mm plywood | 1 sheet | 11.75 (found) |
| Screws 30–40 mm, panel pins, PVA glue, sandpaper | shared | ≈ 20–30 |
| 4 steel angle brackets, 2 flat connector plates, 4 short bolts | | ≈ 10–20 |
| Felt (gutter), 1 cm EVA foam (6 box bottoms), rubber or EVA pads | | ≈ 10–20 |
| Red and white paint, clear water-based varnish (satin, about 1 L) | | ≈ 30–50 |
| Warm-white LED string (optional) | 1 | ≈ 5–15 |
| 111 mm hole saw | hole 1's | 0 |
| **Hole 5 in all** | | **≈ S$135–195** (only the plywood is a found price) |

That's within the hole's share of S$3–4k (about S$300–450). The plywood happens to cost the same as hole 1's, so one shop trip covers both holes: four 12 mm and two 3.6 mm sheets.

### 9.7 Where to buy, walk-in

| Item | Where | Checked? |
|---|---|---|
| Plywood, cut to the cutting sheet | Sing Mah Hup Kee, 1078 Eunos Ave 6 (the team member's price list); if they won't cut, Chip Seng Timber, 1049 Eunos Ave 6, is listed as cutting (`holes/hole-01-liberty.md` §7.3) | Prices yes; cutting not confirmed: phone first |
| Screws, brackets, plates, bolts, glue, paint, varnish, sandpaper | Any neighbourhood hardware shop | Not checked |
| Felt, EVA foam, LED string | A craft shop or Daiso | Not checked |

**What to ask the shop to cut:** all the rectangles and strips on the cutting sheet:
- the deck;
- the base, the rails and the back rail;
- the gutter floor;
- the ribs (as rectangles);
- the 6 cm strip;
- the front strip;
- the two skins;
- the box bottoms (as squares).

**Cut at home:**
- the side boards' long diagonal, with a jigsaw or circular saw along a straightedge;
- the formers' curve and the sign's arch, with a jigsaw;
- the holes.

**Measure the car first:** the built ramp box is about 151 × 82 × 38, and the largest flat piece is the 141 × 80 ramp skin.

### 9.8 Time to build (estimate)

About 1.5–2 days of work for two people, spread over 3 days for glue and varnish to dry:

| Step | Time |
|---|---|
| Cuts at home | 2–3 h |
| Module 1 | 1 h |
| Ramp frame and deck | 3–4 h |
| Skin | 1 h, plus overnight |
| Holes and boxes | 2–3 h |
| Gutter and sign | 2 h |
| Paint and two coats of varnish | 2 h, plus drying |
| Test | 1 h |

**Tools:** a jigsaw with a fine blade, a drill-driver with a countersink bit, the 111 mm hole saw, a sander, clamps, weights for the skin, and a string compass.

### 9.9 Robustness, safety and the test

- **Nowhere for a ball to get lost.** The only openings are the six holes, into closed boxes, and the closed gutter. The skin meets the rails within 3 mm: about 24 mm traps balls, 3 mm doesn't.
- **Nothing loose:**
  - Everything is screwed and the modules are bolted.
  - Pads underneath stop it sliding.
  - The sign is held by brackets and stands against a wall.
- **Edges:** rail tops sanded round, for shins and hands.
- **Trip points:** it's a low, bright-red box. Keep it out of door paths, with 1 m clear round the tee.
- **Fire:** plywood, paint, a little felt and six small foam pads. No blue foam on this hole.
- **The test:**
  1. Before cutting the holes, putt 20 balls up the centre line. Check there's no hop at the curve and that the strength feels right.
  2. After cutting, have two or three people of different skill take 20 putts at each target, and count the results.
- **If too many balls go into the gutter:** lay a felt-covered strip in the gutter at deck level (an offcut on two 8 cm spacers). The sign then becomes a padded back wall and every ball comes back down the board. That's quick to do and to undo.

### 9.10 Round 2 questions

1. **Rules:** one putt only (fastest, about 1 minute a group), or "putt once more, +1" (Claude's pick, about 2 minutes)? And strokes or points for the whole course (deck Q4)?
2. **The look:** Coney Island boardwalk arcade? Is "BOARDWALK ROLL" fine, or what would you call it? Bulbs on the sign: yes or no?
3. **Hole 4 next door:** its marquee also has players aim at holes for a score. What makes hole 4 different? For example, a target you knock over rather than drop into, or a bank shot off the curtain.
4. **Transport:** is there a van or an MPV? The ramp box is about 151 × 82 × 38.
5. **Who builds, where and when?** Which of the tools in 9.8 does the team own?
6. **The shop:** will you phone Sing Mah Hup Kee (or Chip Seng) to cut both holes' pieces in one trip?
7. **Still open from round 1:** what does joining holes 5 and 6 across the wall mean, and is there a door at that spot (Q6)?

## Sources

- The team's deck, slides 1, 3, 6 and 8 (`reference/team-deck-2026-12-15/`).
- Jeu Gruyère, the rope-and-holes board game: [Make:](https://makezine.com/projects/the-game-of-jeu-gruyere) and [Maker Camp](https://makercamp.make.co/projects/the-game-of-jeu-gruyere/).
- Skee-ball: [Wikipedia](https://en.wikipedia.org/wiki/Skee-ball); the brand's own history: [skeeball.com](https://skeeball.com/our-story).
- Plinko pegs, pipe sizes, plywood bending and lips: `docs/working-papers/kulnari-research.md` (backlog).
- Carpet drag and the climb formula: doc 14 and CLAUDE.md (lessons). Skate ramp prices and the hole 1 shopping list: `holes/hole-01-liberty.md` §2.3, §4 and §7.
- The ball models and the drawings: `tools/make_hole05_sheets.py` (round 1), `tools/hole05_board_sim.py` and `tools/make_hole05_build.py` (round 2). Claude's calculation; not measured.
- The price of 150 mm drain pipe (overseas listing, for scale only): [Mitre 10, Marley DWV 150 mm × 6 m](https://www.mitre10.co.nz/shop/marley-dwv-pipe-150mm-x-6m-grey/p/300420).
