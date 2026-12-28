# Hole 5: the wooden ramp (working sheet)

Started 16 Dec. This is a working sheet: the team's idea, the facts that fill its gaps, the questions to settle, and the answers as they come. Nothing here is decided until the answers log says so.

Picture: `reference/team-deck-2026-12-15/08-hole-5-wooden-ramp.jpg`. Deck summary: `docs/team-deck.md`.

**Update (16 Dec, round 2 answers):** strokes like the rest of the course, with six holes worth 1 to 6 (9.13, which replaces 9.12's points), scattered and numbered by difficulty (9.14, which replaces the pyramid); the name BOARDWALK ROLL; transport, space, hole 4 and hole 6 settled or parked. See the answers log (section 8) and Claude's check of the points rule (9.12). Four questions are left (README).

**Where it stands (16 Dec, round 2):** the team member chose **idea B, the Arcade Board** ("Ok lets do B"). The design is in **section 9**, and it wins over sections 4 and 5 where they differ.
- **Drawings:**
  - `holes/05-arcade-board/look.png`: how it looks from behind the tee, and how it plays.
  - `holes/05-arcade-board/plan.png`: from above and from the side, every size in cm.
  - `for-the-carpenter/hole-05-cutting.png`: two 12 mm sheets and one 3.6 mm sheet (S$59.23), and the parts list.
- **Made by:** `tools/make_hole05_build.py`. The odds come from `tools/hole05_board_sim.py`.
- **Round 2 questions:** section 9.10. An adversarial review found no blockers; its nine fixes are in (9.11).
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
- **Trademarks:** Pac-Man and its ghosts belong to the game's publisher, and "Skee-Ball" is a registered brand. Use the ideas, not the characters or names (`docs/design-rules.md`: no real logos or trademarks). "Skee Roll" is someone's product name, so our hole needs its own.

### 2.3 "Buy a ramp, drill holes in": the hard way

- **Where does the ball go after it drops?** Plastic skate ramps, like the modular ones on slide 14, are moulded and usually hollow or ribbed underneath (not checked for a particular model). A ball that drops through a drilled hole falls inside the ramp, out of reach, unless there's a cup under each hole. The ribs may also sit exactly where a hole needs to go.
- **The shape:** a kicker curves up at the top to launch a wheel. A golf ball that reaches the lip takes off (`docs/design-rules.md`).
- **Not walk-in:** hole 1's search found skate ramps only online, at S$64–174 (Desertcart, Shein), or second-hand on Carousell (`holes/01-statue-of-liberty/working-sheet.md` §4).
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
8. **The floor plan runs hole 6 through a doorway.** On the deck's plan, hole 6's lane leaves hole 5 and crosses the HeartTots wall at about the lower door on the team's sketch (≈ 11.6 m from the stage-end wall in `venue/yard-plan.png`, position approximate). A lane on the floor of a doorway blocks the door path and is a trip point (`docs/design-rules.md`). What does "joined" mean (section 6, Q6)?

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
7. **Curve the joint between flat and ramp.** A sharp kink makes a fast ball hop. A 3.6 mm plywood skin bends easily round a curve of about 60 cm radius (6 mm already bends to about 0.6 m across the grain: backlog research, `archive/docs/working-papers/kulnari-research.md`).
8. **No lips.** Any lip over 2–3 mm stops slow balls (same research). Printed rims must sit flush.
9. **No ball traps by accident.** Gaps of about 24 mm between parts trap balls (`docs/design-rules.md`). The 10 cm gaps in idea A are on purpose; check every other join.

## 4. Ways to play it

Drawn side by side, at the same scale: `holes/05-arcade-board/ideas.png`. All sizes are in cm and are first guesses.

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

1. Prop a plywood offcut about 120 cm long at 15° (30 cm up at one end). Hole 1 leaves about 40% of a 12 mm sheet spare (`holes/01-statue-of-liberty/working-sheet.md` §7.3).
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
| 12 mm plywood (sides, treads, base) | All | Sing Mah Hup Kee, 1078 Eunos Ave 6, or Chip Seng Timber nearby, which is listed as cutting (`holes/01-statue-of-liberty/working-sheet.md` §7.3) | S$23.74 a sheet (the team member's price list, 15 Dec); hole 1's spare may cover part of it |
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
| 16 Dec | 9.10 Q1, rules | "Hole 5 uses a point system instead of strokes, unlike the rest of the course." Claude's check in 9.12: right for an arcade hole, but points can't be added to stroke totals, and "putt once more, +1" no longer fits | **Yes: points** (team member). The values (100/50/10), the 2-ball rule and how it goes on the scorecard are Claude's proposal (9.12) |
| 16 Dec | 9.10 Q1 again | "Overall our score counts in strokes... make it a 6 point system: top 1, second 2, ... sixth 6. Each hole is worth different points." Claude's check in 9.13 | **Yes: strokes, six holes worth 1–6** (team member). Replaces the points answer above. Which hole gets which number and the miss rule are Claude's proposal |
| 16 Dec | 9.13, the layout | Sent a reference photo (six numbered cups scattered on a board). "Top 1, then make the holes not as uniform; the harder to score, the lower the number; easier, the higher." Claude's check and layout in 9.14 | **Yes: scattered holes, top 1, numbered by difficulty** (team member). Where each hole goes is Claude's proposal |
| 16 Dec | 9.14, spacing | "Make it all more spread out a bit, it's too close; the 6 could be more central. That's all." Claude moved the holes (9.14, update) | **Yes** (team member) |
| 16 Dec | 9.14, layout again | Sent the reference photo again: "How about just replicate this." Claude copied it (9.15) | **Yes: the photo's layout** (team member). Replaces 9.14's layouts |
| 16 Dec | 9.15, the 2 | "Shift the 2 away from the 3 and the 1, toward the right. That's all." Moved from −6.5 to −15 across (9.15, update) | **Yes** (team member) |
| 16 Dec | 9.10 Q2, the look | "Boardwalk roll is fine" | **Yes: the name BOARDWALK ROLL.** Bulbs not answered |
| 16 Dec | 9.10 Q3, hole 4 | "Ignore for now" | Parked |
| 16 Dec | 9.10 Q4, transport | "Don't worry about transportation" | **Yes:** the team handles it |
| 16 Dec | 9.10 Q7, space | "Yes, enough space" | **Yes:** both sides open, about 1 m, sign end to a wall |
| 16 Dec | 9.10 Q8, holes 5 and 6 | "Do hole 5 first" | Parked until hole 6 |
| 17 Dec | The miss rule | "Ya makes sense": the score after two misses takes the course-wide stroke cap, so there's one rule | **Yes** (team member). The cap itself is still open (course-wide) |
| 17 Dec | Bulbs on the sign | "No" | **Yes: no bulbs.** The glow strip under the deck still applies |
| 17 Dec | Layout OK, and who builds | Asked what these meant; Claude explained and sent the drawings | — |
| 17 Dec | Size and layout | "I think hole 5 is ok" | **Yes: hole 5 settled.** Cut the wood. Who builds is still open |
| 22 Dec | Claude's correction, the cutter's list | The 18 Dec list gave the side boards as one slope, 11.6 → 37.5 over 151.2: that's 2.3 too low where the gutter starts. It also left out the base's two corner notches | Both fixed on the cutter's list; the design is unchanged |

## 9. Round 2: the Arcade Board (idea B), designed (16 Dec)

Drawings:
- `holes/05-arcade-board/look.png`: how it looks and plays.
- `holes/05-arcade-board/plan.png`: the sizes, the build order, the formers' heights.
- `for-the-carpenter/hole-05-cutting.png`: the cut list.

All sizes are in cm and come from `H5` in `tools/make_hole05_build.py`. The odds come from `tools/hole05_board_sim.py`: they're model estimates, not measurements. An adversarial review on 16 Dec found no blockers and nine fixes, all made (9.11).

### 9.1 Claude's check of the choice: right, with two things to watch

- **Right:**
  - It's the team's own reference, the Skee Roll photo, turned into a putt.
  - It asks for two skills, aim and pace, so it plays more like golf than the Ladder would.
  - It's still a plywood box you can build in about two days.
  - The arcade look suits it.
- **Watch 1: hole 4 is next door and plays the same game.** Hole 4's marquee is also "aim at holes for a score", in the same room. One of the two needs a different twist (Q3).
- **Watch 2: misses.** In the model, round 1's six equal holes left about a third of the lines up the board with no hole on them, and 30–65% of putts missed every hole.
  - The layout in 9.3 puts a hole on 79% of the lines.
  - An average player going for the ace still misses about 1 putt in 2 in the best case, mostly by hitting too hard into the gutter. That's why rule 3 gives a second try: with it, about 1 player in 5 ends on a 4.

### 9.2 How it plays

**The rules (proposal):**
1. Each player putts once from the tee, up the ramp.
2. The hole it drops into is the score: the top hole 1, the middle two 2, the bottom three 3. Lift the ball out of its cup.
3. If it rolls back to you or goes into the gutter, putt once more, +1. Two misses: write 4 and move on.
4. Next player. A group of four takes about 2 minutes (estimate).

With points instead of strokes, the holes are worth 100, 50 and 10, and a miss scores 0.

**What players see:** the ball runs up the painted planks, slows on the slope, and either drops into a hole or stops and rolls back, crossing the holes again on the way down. Everyone in the queue can see where it ends.
- The ace is straight up the middle.
- The big 3s on the sides catch near misses.
- The middle 3 is small (⌀8.9), so only a weak putt drops into it and ace putts roll over it.
- Going for the ace is always the best plan, which is how an arcade game should feel.

**Odds from the model, going for the ace with one putt.** This is the **best case**: it assumes every player's pace is right on average.

| Player | Ace (1) | 2 | 3 | Rolls back | Gutter |
|---|---|---|---|---|---|
| Good putter | 59% | 12% | 0% | 13% | 15% |
| Average | 26% | 25% | 2% | 17% | 30% |
| Beginner | 14% | 29% | 4% | 17% | 36% |

**Less ideal cases.** Two things can make it worse than the best case:
- players hit 10% too hard or too soft on average, as they will on a new, fast wooden surface;
- holes catch faster balls than the model's simple rule. A published putting study gives about 1.6 m/s for a centred ball in a real cup, against the rule's 1.3 m/s.

Across those cases the model gives:

| Player | Ace | Misses |
|---|---|---|
| Good | 22–67% | 17–60% |
| Average | 17–33% | 30–70% |
| Beginner | 10–16% | 33–68% |

So the test in 9.9 matters, and so does the second putt.

**With rule 3 (one more putt after a miss), best case:**

| Player | Average score | Ace | Scores 4 | Putts each |
|---|---|---|---|---|
| Good putter | 1.58 | 60% | 8% | 1.3 |
| Average | 2.27 | 28% | 21% | 1.4 |
| Beginner | 2.66 | 13% | 29% | 1.5 |

**Putt strength:**
- The ace needs a medium putt, the same hit that would roll about 3.4 m on a carpet green.
- The 2s need a 2.6 m hit and the big 3s a 1.8 m hit.
- The surface is varnished wood, so hitting too hard is the most common miss.

**Where players stand:** beside the run-up, outside the rail, as on hole 1. Nobody stands on the hole.

**Backswing:** the tee is 40 from the outside of the back rail, so there's about 35 cm of clear room behind the ball for the backswing.

**What the model assumes:** a player's direction varies by 1° (good), 1.75° (average) or 3° (beginner), and their strength by 6%, 10% or 15%. That's a guess, so test it (9.9).

### 9.3 What changed from the round 1 sketch, and why

| | Round 1 sketch of B | Now | Why |
|---|---|---|---|
| Ramp angle | 15° | **12°** | A gentler putt, so less force is needed |
| Inside width | 90 | **80** | Less board with no hole on it |
| Holes (finished size) | six ⌀10.8 | **3s: ⌀14, ⌀8.9, ⌀14 · 2s: ⌀13, ⌀13 · 1: ⌀11.1** | Big holes on the sides catch near misses. The ace is a 111 mm hole saw's size. The middle 3 is small so it doesn't swallow ace putts (section 3, rule 2; review finding 1) |
| Rows, up the slope from the foot | 30, 60, 90 | **45, 75, 105** | The cup boxes need about 7 cm under the bottom row. At 45 the lowest box corner clears the floor by 1.3 cm |
| Tee to the foot of the ramp | 130 | **78** | Shorter putts stay straighter, and the tee needs 40 cm behind it for a backswing (review finding 2) |
| Surface | carpet run-up | **varnished plywood everywhere** | The deck says "wooden ramp". Cheaper, no carpet joins, a gentler putt, and slightly better odds in the model |
| Top of the ramp | gutter | **gutter (kept)** | Too hard must cost something, or the hardest hit wins. Fallback in 9.9 |

**Together**, for an average player going for the ace with one putt (best case), the changes take the model's ace from 19% to 26%, and its misses from 63% to 47%.

### 9.4 How it looks (Claude's proposal)

- **Coney Island boardwalk arcade.** Natural varnished wood with painted planks running up the lane (they double as aiming lines, with a dashed centre line). Red rails, red rings painted round each hole, and the score painted under each hole.
- **The sign:** an arched board 98 cm tall at the top of the ramp, in red and white stripes like the Skee Roll photo.
  - A cream panel carries the name and "top 1 · middle 2 · bottom 3".
  - Marquee bulbs round the arch: a warm-white LED string, for the glow-lighting brief.
  - The arch's corners are rounded, because they're at a small child's face height.
  - The name is a placeholder, **"BOARDWALK ROLL"**. Avoid real brand and ride names ("Skee-Ball", "Wonder Wheel", "Cyclone", any food brand).
- **Optional:** a bicycle-wheel Ferris wheel on top of the sign (buy it with hole 2's wheels). It must be screwed down, not loose.
- **Placement:** the sign end goes against a wall of the HeartTots Room, with the tee facing into the room. Keep **both sides open** (about 1 m), and 1 m behind the tee, clear of the door paths. From either side, every hole and the whole gutter are within about 40 cm reach over the rail; from one side only, the far holes would be 68–80 cm in and players would climb on (review finding 6).

### 9.5 How it's built

**Two modules**, so each one fits a car:
- **Module 1, the run-up** (106.2 × 82.4 × 11.6):
  - a 12 mm base on the floor, with rails glued and screwed on its edges (10.4 tall, so their tops are level with module 2's);
  - a 3.6 mm skin glued between the rails;
  - the base runs 4 cm past the rails as a **tongue**, notched to 80 wide, which slides under module 2's skin. Both skins then meet on one board and there's no step where the ball is fastest (review finding 5).
- **Module 2, the ramp box** (151.2 × 82.4 × 37.5, plus the sign):
  - **Frame:** two side boards, which are both the frame and the rails, with four cross ribs standing on the floor between them. The ribs' top edges are cut square, to the height at their downhill face, so there's no bevel to sand.
  - **Curve:** six formers about 15 cm apart make the curve into the slope (radius 150), so a foot can't crack the skin there (review finding 4). Mark each former's top from the heights on the plan sheet (0, 5, 10, 15, 20, 25 and 27.2 cm along it: 1.25, 1.47, 1.85, 2.41, 3.13, 4.03 and 4.48 above the floor) and join the marks with a bent batten. No 150 cm string compass is needed.
  - **Deck:** a 12 mm deck on the ribs.
  - **Skin:** one 3.6 mm sheet glued over the formers and the deck in a single piece, pinned along every former and rib.

**The holes and cups:** done in this order so every screw is reachable (review finding 3):
1. **Deck, on the bench:** cut six deck holes 1 cm wider than the finished holes (jigsaw). Screw each cup box's four 6 cm sides down through the deck from above (pilot holes, countersunk 30 mm screws). Then fix the deck on the ribs.
2. **Skin, on the bench:** cut five finished holes at the positions in the plan sheet's table, measured along the skin from its front edge: 60.7, 90.7 and 120.7. Use the 111 mm hole saw for the ace and a jigsaw with a string compass for the ⌀13 and ⌀14 holes; sand the edges smooth and slightly rounded. Leave the middle 3 uncut. Glue the skin on. The deck holes are 1 cm wider, so the skin can sit 5 mm off without a ledge showing.
3. **Test, then the middle 3:** putt 20 balls at the ace. If they roll over the middle 3's taped spot without slowing much, cut it: drill its centre from below, through the open box, then use an 89 mm hole saw from above.
4. **Box bottoms:** glue and pin a 3.6 mm bottom on each box, with 1 cm of foam inside. That's 6.6 cm deep to the foam, which meets the 60–68 mm rule.

Why boxes, not pipe: 160 mm drain pipe for the big holes is sold in long lengths at high prices (one overseas listing: NZ$565 for 6 m), and offcut boxes cost nothing. Hole 1 is buying a 160 mm offcut for its statue bumper; if the piece is long, its spare could line the four big boxes instead.

**The gutter:** 12 wide and 8 deep at the top of the ramp, with felt on its floor.

**The sign:**
- It stands on the floor between the side boards, with felt on its face behind the gutter.
- It's held by four 50 mm steel angle brackets with M6 × 30 bolts through the side boards and the sign (not wood screws, which would poke through 12 mm), and by the gutter floor.
- It unbolts for transport.
- If it can't go against a wall, add two offcut triangles behind it as braces.

**On site:**
- A non-slip rug underlay under the whole hole, not spot pads, so the two modules sit on the same surface.
- Slide the tongue under module 2's skin.
- Screw two flat mending plates across the joint on the outside faces, with 12 mm screws.

**The build order** is on the plan sheet: shop cuts, module 1, the ramp frame, deck and boxes, skin, test and the middle 3, box bottoms, gutter, sign, paint and varnish.

### 9.6 Materials and cost

| Item | Amount | S$ |
|---|---|---|
| 12 mm plywood (L.T, E0) | 2 sheets | 47.48 (found: the team member's price list) |
| 3.6 mm plywood | 1 sheet | 11.75 (found) |
| Wood screws 30 mm and 12 mm, panel pins, PVA glue, sandpaper | shared | ≈ 20–30 |
| 4 angle brackets, 8 M6 bolts with nuts and washers, 2 mending plates | | ≈ 15–25 |
| Felt (gutter, sign), 1 cm EVA foam (6 box bottoms) | | ≈ 5–10 |
| Non-slip rug underlay, about 260 × 85 | 1 | ≈ 10–20 |
| Red and white paint, clear water-based varnish (satin, about 1 L) | | ≈ 30–50 |
| 89 mm hole saw (the middle 3) | 1 | ≈ 15–30 |
| Warm-white LED string (optional) | 1 | ≈ 5–15 |
| 111 mm hole saw | hole 1's | 0 |
| **Hole 5 in all** | | **≈ S$160–240** (only the plywood is a found price) |

That's within the hole's share of S$3–4k (about S$300–450). The plywood happens to cost the same as hole 1's, so one shop trip covers both holes: four 12 mm and two 3.6 mm sheets.

### 9.7 Where to buy, walk-in

| Item | Where | Checked? |
|---|---|---|
| Plywood, cut to the cutting sheet | Sing Mah Hup Kee, 1078 Eunos Ave 6 (the team member's price list); if they won't cut, Chip Seng Timber, 1049 Eunos Ave 6, is listed as cutting (`holes/01-statue-of-liberty/working-sheet.md` §7.3) | Prices yes; cutting not confirmed: phone first |
| Screws, brackets, bolts, plates, glue, paint, varnish, sandpaper, 89 mm hole saw | Any neighbourhood hardware shop | Not checked |
| Felt, EVA foam, rug underlay, LED string | A craft or home shop, or Daiso | Not checked |

**What to ask the shop to cut:**
- the deck (109.2 × 80);
- the run-up base (106.2 × 82.4);
- the rails (two at 102.2 × 10.4) and the back rail (80 × 10.4);
- the gutter floor (80 × 12);
- the four ribs as rectangles (80 long);
- two 6 cm strips for the box sides;
- a 4.5 cm strip for the formers and a 3 cm strip for the cleats;
- the side-board blank (151.6 × 52);
- the sign blank (80 × 98);
- the two skins (101 × 80 and 141.7 × 80);
- the box bottoms as squares.

Narrow strips are easier for the shop than small pieces, so cut the strips to length at home.

**Cut at home:**
- the side boards' long diagonal, with a jigsaw or circular saw along a straightedge;
- the formers' tops;
- the sign's arch;
- the tongue's notch;
- the holes.

**Measure the car first:** the longest pieces are the side boards (151 cm), and the built ramp box is about 151 × 82 × 38.

### 9.8 Time to build (estimate)

About 1.5–2 days of work for two people, spread over 3 days for glue and varnish to dry:

| Step | Time |
|---|---|
| Cuts at home | 2–3 h |
| Module 1 | 1 h |
| Ramp frame | 2–3 h |
| Deck, holes and box sides | 2–3 h |
| Skin | 1 h, plus overnight |
| Test, middle 3, box bottoms | 1–2 h |
| Gutter and sign | 2 h |
| Paint and two coats of varnish | 2 h, plus drying |

**Tools:** a jigsaw with a fine blade, a drill-driver with a countersink bit, the 111 mm and 89 mm hole saws, a sander, clamps, weights for the skin, a long thin batten, and a spanner for the M6 bolts.

### 9.9 Robustness, safety and the test

- **Nowhere for a ball to get lost.** The only openings are the six holes, into closed boxes, and the closed gutter. Nowhere on the surface can a slow ball come to rest: it drops in, goes into the gutter, or rolls back. The skin meets the rails within 3 mm: about 24 mm traps balls, 3 mm doesn't.
- **Nothing loose:**
  - Everything is screwed, glued or bolted.
  - The underlay stops it sliding.
  - The sign is bolted and stands against a wall.
- **Edges:** rail tops and the sign's corners sanded round.
- **Trip points:** it's a low, bright-red box. Keep it out of door paths, with 1 m clear round it.
- **Reach:** both sides open (9.4). Optional suction-cup ball pick-ups on the putters save bending.
- **Fire:** plywood, paint, a little felt and six small foam pads. No blue foam on this hole.
- **The test:**
  1. Once the skin is on, putt 20 balls up the centre line: check there's no hop at the curve or at the joint, and that the strength feels right.
  2. Then decide the middle 3 (9.5).
  3. Finally have two or three people **who haven't played it** take putts at the ace, and count **first putts only**. That's the real crowd: one putt, a new surface.
- **If too many balls go into the gutter:** lay a felt-covered strip in the gutter at deck level (an offcut on two 8 cm spacers). The sign then becomes a padded back wall and every ball comes back down the board. That's quick to do and to undo.

### 9.10 Round 2 questions

1. **Rules:** one putt only (fastest, about 1 minute a group), or "putt once more, +1" (Claude's pick, about 2 minutes)? And strokes or points for the whole course (deck Q4)?
2. **The look:** Coney Island boardwalk arcade? Is "BOARDWALK ROLL" fine, or what would you call it? Bulbs on the sign: yes or no?
3. **Hole 4 next door:** its marquee also has players aim at holes for a score. What makes hole 4 different? For example, a target you knock over rather than drop into, or a bank shot off the curtain.
4. **Transport:** is there a van or an MPV? The ramp box is about 151 × 82 × 38.
5. **Who builds, where and when?** Which of the tools in 9.8 does the team own?
6. **The shop:** will you phone Sing Mah Hup Kee (or Chip Seng) to cut both holes' pieces in one trip?
7. **Space:** can both sides of hole 5 stay open (about 1 m each), with the sign end against a wall?
8. **Still open from round 1:** what does joining holes 5 and 6 across the wall mean, and is there a door at that spot (Q6)?

### 9.12 Points, not strokes (team member, 16 Dec): Claude's check

**Verdict: right for this hole, with two things to settle.**
- **Right:** an arcade board scored 100/50/10 feels like the Skee Roll it copies, and a miss scores 0, so no penalty strokes or "write 4" to explain.
- **Missed 1: points and strokes don't add.** The rest of the course counts strokes (lowest wins). Adding 100s to a stroke total breaks it. Options:
  - **a separate score (Claude's pick):** a "Boardwalk Roll high score" box on the card, and a whiteboard beside the hole for the night's best. The stroke total ignores it. Simple, and it gives a second thing to win;
  - convert: 100 = 1 stroke, 50 = 2, 10 = 3, a miss = 4. That's the old rule under another name, so it loses what the team wanted;
  - a bonus off the stroke total (e.g. −1 per 100). Fiddly to add up at a party.
- **Missed 2: the second putt.** "Putt once more, +1" was a stroke penalty, so it no longer fits. With one putt only, the model gives an average player a 0 about half the time, which feels bad. **Proposal: 2 balls each, added (most 200),** as on an arcade lane. Each player putts their own ball, lifts it out, and putts again. A group of four still takes about 2 minutes (8 putts, against about 5.6 before).
- **Model, best case, going for the ace with both balls** (`tools/hole05_board_sim.py`, not measured): good putter about 131 points, 8% score 0; average about 77, 22% score 0; beginner about 57, 29% score 0.
- **Values:** 100/50/10 match the deck's hole 4 marquee. If hole 4 keeps points too, the same scorecard rule covers both (hole 4's overlap is parked).
- **Wood:** no change. The painted numbers, the sign's key and the look sheet now say 100 · 50 · 10 (`tools/make_hole05_build.py`, `POINTS`).

**Superseded the same day by 9.13** (strokes, six holes worth 1 to 6).

### 9.13 Six holes worth 1 to 6, counted as strokes (team member, 16 Dec): Claude's check

**Verdict: right. It fixes 9.12's problem,** because hole 5's score now adds straight onto the stroke total. 9.12's points (100/50/10, 2 balls) are dropped.

- **Which hole is which (proposal), facing the sign:** ace (top, ⌀11.1) 1; middle row ⌀13, left 2 and right 3; bottom row, the small middle ⌀8.9 4, the big outer ⌀14 left 5 and right 6. Lower numbers sit higher up the slope (a harder putt) and the smallest hole beats its big neighbours, so the score follows the difficulty, except within a row.
- **What's easy to miss 1: left against right is luck.** The 2 and the 3 are mirror images (both ⌀13), and so are the 5 and the 6. It's arcade luck, which is fine at a party. To make the 2 earned, cut it at ⌀11.1 with the ace's hole saw (no change to the wood; the model would need re-running).
- **What's easy to miss 2: the miss.** Under the old rule two misses scored 4; that's now better than half the holes. Proposal: putt once more, +1, and two misses score 7, one worse than the worst hole.
- **Is going for the ace still best? Yes** (model, best case, `tools/hole05_board_sim.py`, not measured):

| Player | Going for the ace: average | Ace | Scores 7 | Putts each |
|---|---|---|---|---|
| Good | 1.9 | 60% | 8% | 1.3 |
| Average | 3.1 | 28% | 20% | 1.45 |
| Beginner | 3.8 | 13% | 27% | 1.5 |

  Aiming at the big 5 (average player) lands it 83% of the time but scores about 5.2 with the retry, so playing safe doesn't pay. Aiming at the 2 scores about 3.3, close to the ace.
- **Hole 5 becomes about a par 3** for an average player, against about 2.3 before. That matters for the course-wide stroke cap.
- **Wood:** no change. The painted numbers, the sign ("lowest score wins · 1 to 6") and the plan's hole table are redrawn (`tools/make_hole05_build.py`).

### 9.14 Scattered holes, numbered by difficulty (team member, 16 Dec): Claude's check and layout

The team member sent a photo of a home-made board with six numbered cups scattered over a carpet, books stacked at the top as a backstop, and asked for the same idea: the top hole 1, the rest not uniform, and lower numbers for harder holes. **This replaces the pyramid and 9.13's number order.**

**Verdict: right,** and better than 9.13. Every number now means something, which removes 9.13's left-against-right luck.

**What the photo's layout misses, from the model** (`tools/hole05_board_sim.py`; scratch runs, average player):
- **A ball that stops short rolls straight back down the slope.** Any hole directly below another catches its near misses. In the photo the 6 sits right below the 1, so most failed aces drop into the 6. In the model the 1 then sank only 6% of putts aimed at it, and aiming at the 1 averaged 5.8 strokes, worse than aiming at the 2 or 3. Nobody would go for the top.
- **Distance up the slope isn't the only thing that makes a hole hard.** A high corner hole with an easy hole below it played easier than one in the middle. So the numbers come from the model, not from the height alone.

**The layout (H5 in `tools/make_hole05_build.py`)**, in cm up the slope from the foot, across (+ is left, facing the sign), and finished ⌀:

| Scores | Up | Across | ⌀ | Sinks it, aiming at it, one putt: good / average / beginner | Average strokes aiming at it, with the miss rule (average player) |
|---|---|---|---|---|---|
| 1 | 108 | 0 | 11.1 | 58 / 28 / 12% | 3.7 |
| 2 | 100 | −24 | 12 | 41 / 32 / 22% | 4.1 |
| 3 | 78 | +20 | 12 | 56 / 40 / 26% | 4.7 |
| 4 | 72 | −8 | 13 | 86 / 56 / 31% | 4.2 |
| 5 | 50 | −25 | 13 | 91 / 75 / 55% | 5.3 |
| 6 | 46 | +24 | 14 | 95 / 83 / 64% | 6.1 |

- The order runs hardest to easiest for average players and beginners. Good putters find the straight-up 1 easier than the corner 2; that's fine.
- **Going for the 1 stays the best plan** for every level, so the top is the prize, not a trap.
- The 6 sits under the 3 on purpose: a short putt at the 3 can drop into the 6 instead of rolling all the way back. Nothing sits under the 1, 2 or 4.
- **Build checks:** every box clears the ribs (20, 60, 90, 124.4) and the floor (the 6's box by 1.5 cm, the lowest). The 89 mm hole saw and the "test, then cut the middle 3" step are gone. The wood is the same three sheets; only the box side lengths change (`for-the-carpenter/README.md`).
- **The cost:** hole 5 gets harder. Average player about 3.7 strokes, beginner about 4.5 (9.13's pyramid: 3.1 and 3.8). With a course stroke cap, keep 7 for two misses or lower it.
- **Test once built:** putt 20 balls at each hole. If the order is off, swap the painted numbers; the wood doesn't change.
- **Fixed on the way:** the plan sheet's top view had left and right mirrored against the 3D view. It didn't show while the holes were symmetric.

**Update, same day: spread out, the 6 more central** (team member: "too close"). The table above is replaced by:

| Scores | Up | Across | ⌀ | Sinks it, aiming at it: good / average / beginner | Average strokes aiming at it (average player) |
|---|---|---|---|---|---|
| 1 | 112 | 0 | 11.1 | 56 / 28 / 13% | 4.0 |
| 2 | 106 | −28 | 11.1 | 55 / 36 / 24% | 4.0 |
| 3 | 80 | +27 | 12 | 73 / 51 / 34% | 4.3 |
| 4 | 70 | −9 | 13 | 87 / 60 / 33% | 4.4 |
| 5 | 48 | −29 | 13 | 93 / 77 / 61% | 5.3 |
| 6 | 46 | +12 | 14 | 98 / 79 / 55% | 6.1 |

- Across, the holes now reach close to the rails (box edges 1–3 cm inside the side boards). Up the slope they can't spread further without moving the ribs (the boxes must sit between them) or putting the lowest boxes on the floor.
- The 2 is now ⌀11.1, so it uses the same 111 mm hole saw as the 1. Moving it higher made it harder, so the order still holds.
- The order holds for average players. For beginners the 5 and the 6 come out about even, so check them in the putting test.
- The 6 no longer sits under the 3, so that consolation is gone. Nothing sits directly below another hole.
- Going for the 1 ties with going for the 2 for an average player (about 4.0 each) and is best for good putters. Going for the 1, the average is about 4.1 strokes; a beginner's is about 4.9.
- Every box clears the ribs. The lowest, the 6's, clears the floor by 1.5 cm.

### 9.15 The photo, copied (team member, 16 Dec)

"How about just replicate this." **Done; it replaces 9.14's layouts.**

- **How it was copied:** cup centres measured off the photo against the rug's width (about 11.5 px per cm). Across, scaled 1:1 to the 80 cm lane. Along, the photo's 85 cm spread is squeezed to 70 cm (s 46 to 116) to fit between the floor (the lowest box) and the gutter. The photo's cups look equal, so all six are ⌀11.1: one hole saw for everything.
- **What wasn't copied:** the photo's carpet surface and the books as a backstop. The ramp stays varnished plywood with a gutter (9.3); say if you want either changed.
- **Ribs moved:** 60 → 55.5 and 90 → 80.5, so every cup box sits between ribs. The longest deck span is now 44 cm (80.5 to 124.4), against 40 before. That's fine for 12 mm ply on two side boards, with the skin on top.

| Scores | Up | Across | Sinks it, aiming at it: good / average / beginner | Average strokes aiming at it (average player) |
|---|---|---|---|---|
| 1 | 116 | +2 | 52 / 27 / 12% | 3.4 |
| 2 | 101 | −6.5 | 58 / 28 / 12% | 3.9 |
| 3 | 89 | +16 | 48 / 33 / 21% | 4.7 |
| 4 | 72 | −22 | 47 / 43 / 30% | 5.3 |
| 5 | 65 | +29.5 | 74 / 57 / 44% | 5.4 |
| 6 | 46 | +5 | 91 / 63 / 37% | 6.3 |

- **A correction to 9.14:** there, the photo's 6 under the 1 swallowed most failed aces. That test used a big ⌀14 6 right on the centre line. With the photo's equal small cups and the 6 a little off-centre, it doesn't: the order runs hardest to easiest for an average player, and going for the 1 is the best plan at every level.
- **Watch in the putting test:** good putters find the 3 and the 4 about as hard as the 1, and for beginners the 5 is easier than the 6. Swap painted numbers if the real board disagrees.
- Going for the 1: good putter about 2.2 strokes, average 3.6, beginner 4.5.

**Update, same day: the 2 moved right,** from −6.5 to −15 across (team member: away from the 1 and the 3). Not further: at −19 it would sit right above the 4, and about 30% of putts at the 2 would roll back into the 4. At −15 about 16% still do.
- Average player, aiming at each hole: the 1 sinks 27%, the 2 27%, then 34, 43, 57 and 62%. The order holds, and going for the 1 is still best.
- **The cost:** the 2 no longer sits under the 1, so it stops catching short putts at the 1. Going for the 1, an average player now scores about 4.1 (a 7 38% of the time), against 3.6 before; a beginner about 4.8. Hole 5 plays like a par 4.

### 9.11 The adversarial review (16 Dec) and what changed

A separate reviewer checked the physics, the parts, the cutting sheets, safety and consistency. It found no blockers.

**What checks out:**
- The rails stay at least 10 above the surface everywhere, curve included.
- No part overlaps or leaves its sheet, and the side boards cut as a nested pair.
- The boxes clear the ribs by at least 4, the side boards by 4.3 and the floor by 1.3.
- No row shadows another, apart from the centre column (fixed below).
- The putt speeds and the climb formula are consistent.
- The R 150 curve is concave, so the ball doesn't hop, and 3.6 mm ply bends to it comfortably.
- The drag guess barely matters.
- The costs add up.
- There are no trademarks or personal details.

| # | Finding | Fix |
|---|---|---|
| 1 | The odds were a best case. The ⌀10.8 middle 3 could swallow slightly soft ace putts if real holes catch faster balls than the model assumes | Odds labelled best case, with ranges (9.2). Middle 3 now ⌀8.9, cut last after a test |
| 2 | No room for a backswing: the tee was 19 cm from the back rail | Tee moved to 40 (78 from the foot); the odds held or improved |
| 3 | Cup boxes couldn't be screwed on from below once the skin was on | Deck holes 1 cm wider; boxes screwed down through the deck before the skin; skin holes cut on the bench |
| 4 | The skin over the curve spanned 38 cm between three formers, and the formers clashed with the front strip | Six formers, about 15 apart; a height table instead of a string compass; front strip dropped |
| 5 | The module joint could step at the ball's fastest point | Module 1's base runs 4 under module 2's skin (the tongue); continuous underlay; plates outside |
| 6 | Balls out of reach from one side, so players would climb | Both sides open; optional ball pick-ups |
| 7 | Sign fixing unclear: wood screws would poke through 12 mm | M6 through-bolts; rounded corners; felt; braces if there's no wall |
| 8 | Run-up rails 9.6 above the surface and only screwed | 10.4 tall, glued and screwed every 15 cm |
| 9 | Hole saw size, shop list gaps, "largest piece" error, box strips, rib bevel, skin squaring | 11.1 used throughout; shop list completed; side boards named as the longest; two strips; square-topped ribs cut to the downhill height; ramp skin cut 1 long and trimmed |

## Sources

- The team's deck, slides 1, 3, 6 and 8 (`reference/team-deck-2026-12-15/`).
- Jeu Gruyère, the rope-and-holes board game: [Make:](https://makezine.com/projects/the-game-of-jeu-gruyere) and [Maker Camp](https://makercamp.make.co/projects/the-game-of-jeu-gruyere/).
- Skee-ball: [Wikipedia](https://en.wikipedia.org/wiki/Skee-ball); the brand's own history: [skeeball.com](https://skeeball.com/our-story).
- Plinko pegs, pipe sizes, plywood bending and lips: `archive/docs/working-papers/kulnari-research.md` (backlog).
- Capture speed of a real cup (about 1.6 m/s for a centred ball): B. Holmes, "Putting: how a golf ball and hole interact", American Journal of Physics, 1991, as cited by the reviewer; not checked here. Used only for the sensitivity range.
- Carpet drag and the climb formula: doc 14 and `docs/design-rules.md`. Skate ramp prices and the hole 1 shopping list: `holes/01-statue-of-liberty/working-sheet.md` §2.3, §4 and §7.
- The ball models and the drawings: `tools/make_hole05_sheets.py` (round 1), `tools/hole05_board_sim.py` and `tools/make_hole05_build.py` (round 2). Claude's calculation; not measured.
- The price of 150 mm drain pipe (overseas listing, for scale only): [Mitre 10, Marley DWV 150 mm × 6 m](https://www.mitre10.co.nz/shop/marley-dwv-pipe-150mm-x-6m-grey/p/300420).

## 22 Dec: the simple version (answers log)

**The team member:** carpenters can't take on last-minute work this complicated, so give them only the wooden shape, nailed together. No ribs or extra layers beyond what it needs to stand, no decorations or 3D prints; the cut-outs for them stay, and the team fits them. Hole 6 loses its pipes. One copy for the carpenter, one for the team.

**What Claude did here:** 11 pieces (was 52). One 12 mm ramp with six round holes: no skin, formers or cup boxes. A plastic tub under each hole catches the ball. The same 12° slope and hole positions. Sizes: `tools/make_skeleton_model.py`. How the simplification was done is Claude's proposal.

## 23 Dec: the colours (answers log)

**The team member** (sketches on the team copy, and a list): "red borders, light grey base". The paints are Nippon Paint chips they picked.

**In the model now:** Talk Of The Town (NP AC 2070 A): side boards and back board; Jumbo Elephant (NP N 3107 P): lane and ramp. Picture: `docs/colours/hole-05.png`; codes and amounts: `docs/colours/README.md`.

## 23 Dec: the wood stays wood (answers log)

**The team member:** "Boardwalk roll number 5, change the grey to the original wood color".

**What changed:** the lane and ramp are bare plywood with clear varnish again, as first designed (9.3). The side boards and back board stay red. It suits the boardwalk name, and it plays the same: the odds were always worked out for varnished wood. Because the wood is on show, the better face goes up, with no pencil marks or filler. Screw heads will show on the ramp.

## 28 Dec: scoring (answers log)

**The team member:** your strokes = the strokes you need to sink the ball + the number of the hole. The higher the hole, the lower the number. This replaces the number alone. Ball off the course: restart, +1.
