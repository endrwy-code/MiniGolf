# Design rules every hole follows

Read this before designing or changing a hole. These were checked in earlier work; the sources are in `archive/README.md` §2 and `archive/docs/13-kulnari-benchmark.md` ("doc 13").

## Play

- **Players stand outside the hole,** never on it (team decision, 15 Dec). From outside the rail a player reaches about 60 cm in comfortably (hole 1's furthest ball is about 70). That makes about 120 cm the widest lane playable from both sides.
- **Pace:** congestion was Kulnari's top complaint. Keep every hole short, aim for about 2–4 minutes a group of four, and plan on a stroke cap (not yet chosen).
- **Every hole has a fallback for a miss,** and nowhere can a ball stop out of reach.
- **"Life-sized" means in proportion to the hole** (playable, printable, visible), not person-sized (team, 15 Dec).

## Ball physics

- A golf ball is 4.27 cm across.
- **Cups:** flush with the surface, sleeved, 60–68 mm deep, with a soft bottom, or the ball bounces out (doc 13 §5.3).
  - Holes are 12 cm across (team, 27 Dec; were 10.8, and the drawings still say so). The cup goes under the deck, wider than the hole, with foam inside to leave 6–6.5 deep. Don't hang it by its rim: that leaves a hump the ball has to climb (team, 27 Dec).
  - **A cup needs depth under the surface:** a deck lying flat on the floor (12 mm) can't take one, so raise it (hole 1: a 10 cm island; hole 2: a 7.2 cm deck on ribs).
- **Climbing:** to climb a height h, a rolling ball needs v ≥ √(10gh/7) before drag (15 cm needs 1.45 m/s). Carpet drag ≈ 0.6 m/s² (doc 14); short grass is assumed to be ≈ 1.0 m/s² (measure it).
- **Slopes:** in the 3D model a 3° crest held a stopped ball, so slopes need to be at least 5°, or hard-faced.
- **Rails:** a rolling ball rebounds off a rail at a steeper angle than a mirror would.
- **Gaps:** a gap of about 24 mm between parts traps balls. Make gaps either closed or comfortably wider than a ball.
- **Joints and steps:** a step of 12 mm stops a ball like a kerb. Joints the ball rolls over must be flush, or covered by one piece of grass or skin.
- **Loops** only run on a hard, smooth surface.

## Building

- **Found objects need adapting.** Skate kickers are steep and curve up to launch; a golf ramp wants a flat 5–10° slope, smooth joints and side rails.
- **Plywood:**
  - 12 mm for structure (it holds screws in its edge if you pre-drill);
  - 3.6 mm for bends and skins.
  - Rails are 10 cm above the playing surface.
  - Decks are 16.5 cm above the floor (team, 23 Dec; were 10). Hole 5 keeps its own heights.
- **Modules:** 122 × 244 cm sheets don't fit in a car. Build in pieces of about 122 cm or less, joined at the venue, and measure the car boot first.
- **Robustness:** no loose props; props fixed down; nothing to trip on; holes and queues mustn't block doors.
- **Print, don't paint, anything with detail** (team, 17 Dec): windows, ads, signs and patterns go on large-format adhesive vinyl with a matte laminate, stuck on in one piece over sanded and sealed plywood, with the edges painted or wrapped. Paint big flat colours. Not A4 sheets pasted together (seams, wrinkles, peeling). Wall posters can be paper.
- **No real logos or trademarks** (the subway "bullet", I ♥ NY, ride or brand names such as "Skee-Ball").

## Buying

- **Sing Mah Hup Kee,** 1078 Eunos Ave 6. These prices are from the team member's price list (15 Dec), incl. GST, for 122 × 244 cm sheets:

  | Thickness | 3 mm | 3.6 mm | 5 mm | 9 mm | 12 mm | 18 mm |
  |---|---|---|---|---|---|---|
  | S$ | 10.79 | 11.75 | 14.99 | 18.58 | 23.74 | 31.17 |

  Cutting: the team has its own contact to cut the wood (17 Dec).
- **Give every size in cm** (the team member asked, 15 Dec).
- **Phone plywood merchants first** (Sungei Kadut, Defu): they mostly serve the trade, and many close Saturday afternoon and Sunday. They cut straight lines on a panel saw.
- **Walk-in sources found so far:**
  - grass and lawn edging at Garden Group, Kallang Pudding (`holes/01-statue-of-liberty/working-sheet.md` §4);
  - bike wheels (`holes/02-bike-wheels/working-sheet.md` §6.5);
  - hole 5's list (`holes/05-arcade-board/working-sheet.md` §9.7).
