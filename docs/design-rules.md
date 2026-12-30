# Design rules every hole follows

Read this before designing or changing a hole. These were checked in earlier work; "doc 13" and "doc 14" were removed on 30 Dec and are in commit `e01d16a` under `archive/docs/`.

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
  - **Why no raised rim:** a rolling ball needs 0.18 m/s to climb 2 mm, 0.32 for 5 mm, 0.56 for 1 cm. The gentle putts that should drop are the ones a rim stops; a ball that does climb it hops.
  - **Fast balls lip out whatever the depth:** on a 10.8 hole a dead-centre ball drops only below about 1.3 m/s. The cure is a deep, soft-bottomed cup with a board or a slight uphill behind it, not a rim. Keep about 30 flat round the cup.
- **Climbing:** to climb a height h, a rolling ball needs v ≥ √(10gh/7) before drag (15 cm needs 1.45 m/s). Carpet drag ≈ 0.6 m/s² (doc 14); short grass is assumed to be ≈ 1.0 m/s² (measure it).
- **Slopes:** in the 3D model a 3° crest held a stopped ball, so slopes need to be at least 5°, or hard-faced.
- **Reaching over a wall:** the ball must be at least the wall's height ÷ 2.75 from it to be putted (worked out).
- **Rails:** a rolling ball rebounds off a rail at a steeper angle than a mirror would.
- **Gaps:** a gap of about 24 mm between parts traps balls. Make gaps either closed or comfortably wider than a ball.
  Also no slots between 3 and 9 where a ball can jam.
- **Tubes:** smooth, never ribbed (a ribbed duct sags and holds a ball); gentle bends only; a fall of at least 5°, or fully supported if less; a lid that lifts off, and straight runs short enough to push a ball through with a putter.
- **Joints and steps:** a lip over 0.2–0.3 stops a slow ball; a step of 12 mm stops a ball like a kerb. Joints the ball rolls over must be flush, or covered by one piece of grass or skin.
- **Painted floors must stand level:** a ball barely slows on paint (drag about 0.15 m/s² against 0.6 on carpet, modelled), and may roll by itself at about 1.2° (estimate).
- **Loops** only run on a hard, smooth surface.

## What makes a hole good (from Kulnari, 24 Nov)

- Medium difficulty is what the team asks for, hole after hole.
- One clear trick a hole, a change of direction inside a short footprint, and a miss that comes back by itself.
- Luck is seasoning: it evens out children and adults, but most holes should reward skill.
- One bold painted shape beats many small props. Painting, lights and testing take as many hours as the wood.
- The holes look like one city through shared colours, rails and light, not by touching each other.
- Loose props drift and edges get hit all night: fix everything down after testing, and protect tunnel mouths and free ends.

## Building

- **Found objects need adapting.** Skate kickers are steep and curve up to launch; a golf ramp wants a flat 5–10° slope, smooth joints and side rails.
- **Plywood:**
  - 12 mm for structure (it holds screws in its edge if you pre-drill);
  - 3.6 mm for bends and skins.
  - Rails are 10 cm above the playing surface.
  - Decks are 16.5 cm above the floor (team, 23 Dec; were 10). Hole 5 keeps its own heights.
- **Modules:** 122 × 244 cm sheets don't fit in a car. Build in pieces of about 122 cm or less, joined at the venue, and measure the car boot first.
- **Shared boxes and rails, not eight building methods:** each new method brings its own problems.
- **Robustness:** no loose props; props fixed down; nothing to trip on; holes and queues mustn't block doors.
- **Detail is printed, not painted** (team, 17 Dec): windows, signs and patterns. Hole 4's are full-colour prints on foamboard (29 Dec). Big flat colours are painted. The first idea was vinyl; the team dropped it on 23 Dec for hole 4 (shops closing for Christmas). Stick a print on in one piece over sealed wood. Not A4 sheets pasted together (seams, wrinkles, peeling). Wall posters can be paper.
- **3D printed parts use no screws** (team, 30 Dec). No thin upright rods: they snap. Detail under about 0.5 is lost from standing height.
- **No real logos or trademarks** (the subway "bullet", I ♥ NY, ride or brand names such as "Skee-Ball").

## Buying

- **Sing Mah Hup Kee,** 1078 Eunos Ave 6. These prices are from the team member's price list (15 Dec), incl. GST, for 122 × 244 cm sheets:

  | Thickness | 3 mm | 3.6 mm | 5 mm | 9 mm | 12 mm | 18 mm |
  |---|---|---|---|---|---|---|
  | S$ | 10.79 | 11.75 | 14.99 | 18.58 | 23.74 | 31.17 |

  Cutting: the team has its own contact to cut the wood (17 Dec).
- **Give every size in cm** (the team member asked, 15 Dec).
- **Phone plywood merchants first** (Sungei Kadut, Defu): they mostly serve the trade, and many close Saturday afternoon and Sunday. They cut straight lines on a panel saw.
- **Shops found so far:** `docs/shopping-list.md`.
