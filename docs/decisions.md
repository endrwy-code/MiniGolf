# Decisions, and why

Dated and short. Only the team decides; Claude's ideas are marked as proposals. Each hole's own decisions are in its `README.md`. Add a row when something is decided.

## The event and the course

| Date | Decided by the team | Why, or what it replaced |
|---|---|---|
| 16–17 Nov | A one-off for one night, 31 Dec 2026: movable, no permanent install, no reuse planned | "The most value for our buck, but not low quality": looks custom and plays properly, without paying for years of use. The first look was a backyard course with a windmill and barn (`reference/inspiration-backyard-minigolf.jpg`) |
| 18 Nov | New York on countdown night, Times Square feel. Holes that read as one city; oversized and found objects; glow, but light enough to see; every hole interesting and robust | Style photos: `reference/user-refs/` 06, 07 and 08 |
| 26 Nov | After playing Kulnari Mystery Golf: keep New York, borrow its gimmicks (curves, trick tubes, changes of direction) | Kulnari's top complaint was congestion, so keep holes short |
| 15 Dec | **Build it ourselves,** for about S$3–4k at most: plywood and found objects, 3D prints for detail, a contractor for big or precise cuts; buy in person | A factory seller quoted about S$12k, about S$3k of it shipping. Practical over perfect, but it mustn't look low quality |
| 15 Dec | The Yard (TLR 1): the main room and the HeartTots Room | Replaced the auditorium. Measurements: `venue/README.md` |
| 15 Dec | Players stand outside the holes, never on them. "Life-sized" means in proportion to the hole | Sets the widest lane: about 120 |
| 16 Dec | Strokes on every hole; everyone plays at once, shot by shot ("I like the multiple players at once"). Farthest ball first is Claude's suggestion | Points on some holes couldn't be added to strokes |
| 17 Dec | No "move the ball one putter-head off a wall" rule: play it as it lies | |
| 18 Dec | No curves in the wood: straight lines and drilled holes | The cutter works by hand, no CNC |
| 22 Dec | Carpenters get only a simple wooden shape; the team adds the rest. Prints are plain and smooth | Last-minute carpenters couldn't take on 360 pieces; the first statue file was too detailed and bumpy |
| 23 Dec | Decks 16.5 high (were 10), hole 5 keeps its own heights | More exciting; changed with the carpenter |
| 23 Dec | Six Nippon colours and white (`docs/colours/`). Grass only on holes 1, 2 and 6 | Green paint dropped: those floors are grass |
| 24 Dec | Hole 7 is a red San Francisco bridge in plywood, with ropes | The plain bridge looked basic. It replaced the Brooklyn Bridge (17 Dec), so it's the one hole that isn't New York |
| 27 Dec | Ball holes 12 across (were 10.8). Cups go under the deck, not hung by the rim. No glass | A rim leaves a hump round the hole. Older drawings still say 10.8 |
| 28 Dec | Ball off the course: +1, restart, on every hole. Hole 5 scores strokes + the hole's number. Teams of 5, 25 + 5 minutes, 5:30–11:30 pm | |
| 28 Dec | The loop and hole 8's cylinders are 3D printed | A trial of making them in wood (25 Dec) was dropped |
| 29 Dec | Papers for the woodworker show only new wood as work to do, and mark what already stands | They had read an older list as building the whole course again |
| 30 Dec | **Holes 9 (Hoops, or a pool table) and 10 (Quarter pipe) dropped** | Eight holes. Hoops repeated hole 5's idea; a grass-covered curve is hard to make look good |
| 30 Dec | **The two routes (A: 1, 3, 7, 8; B: 2, 4, 5, 6) dropped** | |
| 30 Dec | Hole 1: no blue mat. Hole 8: no sign | |
| 30 Dec | Hole 1: a 3D printed base under the statue | Replaces the PVC pipe |
| 30 Dec | **No screws in the 3D printed parts.** The loop clicks together, the statue twists together, and prints are superglued down | Claude: superglue holds PLA, hardly PETG, and not on grass |
| 30 Dec | This repo cut down to what's needed | Last full copy: commit `e01d16a` |

## Earlier plans, and why they were dropped

- **A bought or factory course (China, Nov):** too dear once shipped, and slow. The team's only marketplace account is Taobao, which also signs in to Tmall and 1688. The one product that fitted was a modular putting green (PGM GL025), and its lip can't take bank shots.
- **A set builder or one paid carpenter for everything:** ≈ S$10–90k in the estimates.
- **Renting:** nobody found in Singapore or Malaysia rents a full themed course, only single putting lanes (about S$100–550 a day each).
- **Ten New York holes and a Hot Dog Cart pilot (Nov to 11 Dec):** replaced by the team's own deck on 15 Dec (`docs/team-deck.md`).
- **Broadway (hole 4):** replaced by the subway car. **Sand and Ball Drop (hole 8):** replaced by Midnight Pinball.
- **The auditorium's power (raise it if the room is used again):** the cable plan showed two circuits over their limit, ND18 (LX4.2) at 101% and ND21 (LX6) at 106%.

## Asked, and never settled

- **"I think we need 1 per person"** (team, 15 Dec, about pace): one putter and ball each, or a minute each? Never cleared up. The deck said "10 min/team (4pax)"; 28 Dec replaced it with teams of 5 and 25 minutes.
- **The New York touch on hole 2,** and names for hole 6's tunnels ("later", 17 Dec).
- **The deck joined holes 5 and 6 across the HeartTots wall.** What that meant was parked.
- **Glow:** the team agreed in principle (16 Dec) to an LED strip under each deck's edge and painted or printed sides, as the "wow" when the decks were 10 high. Decks went to 16.5 instead, and strips are planned again (29 Dec) but not designed.
- **Who builds, where and with whose tools** was never recorded.

## Lessons worth keeping

- **Test before fixing.** Every tricky part gets 20 balls while it's still loose. Physics worked out on paper has been wrong before.
- **Drawings are planned sizes.** What stands in the hall differs in places (hole 3's opening, hole 7's cross pieces). Measure the real thing before making a part that has to fit.
- **Give the woodworker one file,** new pieces only, in mm. Old versions cause wrong cuts.
- **Glued prints and wood need drying time:** plan backwards from doors at 5:30 pm.
- **Found objects are built for other jobs.** A skateboard kicker launches a wheel; it doesn't roll a golf ball up.
- **Free models often forbid this use.** The event charges entry, so check the licence and credit the maker at the hole.
- **Running the evening:** [`running-the-night.md`](running-the-night.md).
