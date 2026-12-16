# Hole 5: the wooden ramp (working sheet)

Started 16 Dec. This is a working sheet: the team's idea, the facts that fill its gaps, the questions to settle, and the answers as they come. Nothing here is decided until the answers log says so.

Picture: `reference/team-deck-2026-12-15/08-hole-5-wooden-ramp.jpg`. Deck summary: `docs/24-team-deck.md`.

**Where it stands (16 Dec, round 1):**
- **The ideas:** section 4, drawn side by side at the same scale in `holes/hole-05-ideas.png` (made by `tools/make_hole05_sheets.py`).
- **The physics every version has to follow:** section 3.
- **Claude's lean:** idea A, the Ladder, as Coney Island's boardwalk (section 5). That's a recommendation, not a decision.
- **Round 1 questions:** section 6.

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

## Sources

- The team's deck, slides 1, 3, 6 and 8 (`reference/team-deck-2026-12-15/`).
- Jeu Gruyère, the rope-and-holes board game: [Make:](https://makezine.com/projects/the-game-of-jeu-gruyere) and [Maker Camp](https://makercamp.make.co/projects/the-game-of-jeu-gruyere/).
- Skee-ball: [Wikipedia](https://en.wikipedia.org/wiki/Skee-ball); the brand's own history: [skeeball.com](https://skeeball.com/our-story).
- Plinko pegs, pipe sizes, plywood bending and lips: `docs/working-papers/kulnari-research.md` (backlog).
- Carpet drag and the climb formula: doc 14 and CLAUDE.md (lessons). Skate ramp prices and the hole 1 shopping list: `holes/hole-01-liberty.md` §2.3, §4 and §7.
- The ball model and the drawing: `tools/make_hole05_sheets.py` (Claude's calculation; not measured).
