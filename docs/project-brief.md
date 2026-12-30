# Project brief: countdown party mini golf

Compiled on 16 Nov 2026 from a claude.ai conversation with the HOGC team. `CLAUDE.md` holds the short version that every session needs; this file holds the original context, the reasoning, the sources and the decision log. Since 15 Dec it is no longer loaded automatically, and its auditorium and sourcing sections describe the earlier plans (see `archive/README.md`). Prices and supplier details were looked up on 16 Nov 2026 and can change, so re-check them before anyone relies on them.

## What we're trying to do

The team wants a 10-hole mini golf course as one of the activities at the countdown party on 31 December 2026, set up inside the auditorium. It is a one-off event. The brief from the start was "the most value for our buck, but not low quality": something that looks custom and plays properly on the night, without paying for commercial-grade durability that will never be used.

The look comes from `reference/inspiration-backyard-minigolf.jpg`: a classic backyard course with a blue-and-yellow windmill, a red barn with a tunnel, a white water-wheel obstacle, timber edging, stone borders and a curving red path. That photo shows an outdoor build with real grass and brick, so it has to be translated into an indoor, modular version that can be set up on a finished floor and removed afterwards.

## How we got here

The team shared the reference image and four screenshots of their cable-planning tool, each with a measurement taken across the auditorium. Claude decoded the plan, produced the simplified plan in `archive/floorplan/`, and researched where to source a custom course, initially assuming the course would be bought complete from a manufacturer in China. The team then confirmed it is a one-off event, on 31 Dec 2026, with 10 holes. With under seven weeks to go and a single use, the advice changed from "import a full course" to a hybrid build: buy only the turf ready-made and build everything else locally.

## The auditorium

### What the source plan is

The screenshots come from an event cable and power planning tool, not an architectural drawing. Its measuring tool locks to the X or Z axis and automatically suggests a cable length with 10% slack plus a 1 m service loop. The plan shows how power, lighting and network cables are laid out across the room.

| Label on plan | Meaning | Confidence |
|---|---|---|
| Red lines | Power cable runs | High |
| LX# (e.g. LX6, LX4.2) | Lighting circuits | High |
| ND# (e.g. ND18) | Power distribution nodes (distros) | High |
| D# (e.g. D47) | Device or data drops | Medium |
| "TRIP RISK x%" | Circuit load as a share of capacity | High |
| Blue fan icons | Wi-Fi access points | High |
| Dashed blue lines | Network cables to the access points | High |
| "IT-LAN-AP83 route TBD" | That access point's cable is not routed yet | High |
| Yellow marks along cable runs | Probably cable ramps or tape-down points | Low |
| Rivale 5–8 | Ayrton Rivale moving-head lights, which suggests the left end is the stage | Medium |
| "…e Blind 3–6" | Probably blinder lights (text is cut off on the left) | Medium |
| Hamond FL | Unknown | Unknown |
| White central strip | **A raised runway, part of the stage, joined to it in a cross shape (confirmed by the team 18 Nov).** Striped end probably steps or the joint with the stage; a dotted outline may be a proposed extension of about 8.6 m (estimated, unconfirmed) | High (purpose) |
| Boxed structure at the right | **The sound console (confirmed by the team 18 Nov)** | High |

### Measurements v2 (18 Nov 2026, current)

The team measured the room with a tape and wrote the numbers on a hand sketch (`archive/floorplan/source-sketches/2026-11-18-hand-sketch-tape-measurements.jpg`). These replace the cable-plan measurements below, which had the width and the runway length wrong. Geometry: `archive/floorplan/auditorium-dimensions.json`. Plan: `archive/floorplan/auditorium-simplified.png`.

| Measurement | Value | How it's known |
|---|---|---|
| Room width | 25.6 m | Measured, rough |
| Top wall to runway | 11.65 m | Measured |
| Runway width | 2.4 m | Measured |
| Runway to LF platform | 10.25 m | Measured |
| LF platform depth | 1.3 m | Measured |
| Top wall to LF platform | 24.3 m | Measured (= 11.65 + 2.4 + 10.25) |
| Runway length, stage front to tip | 22.54 m | Measured |
| Stage front to golf limit | 27 m | Measured |
| Runway tip to golf limit | 4.46 m | Derived (27 − 22.54). The sketch's 4.9 m is wrong (team) |
| Speaker stands, out from the runway side | 51.5 cm | Measured |
| Room length | 54.7 m | Not re-measured: from the cable plan; the team says it is unchanged |

The team also confirmed what's on the sketch. Each side of the runway has stairs nearest the stage and two speaker stands toward the tip. The two curves at the stage-end corners are part of the stage. The marks either side of the sound console are doors or exits. The 11.65 m side goes at the top when the plan is drawn stage-left. Still not measured: stage depth, golf limit to the sound console, the console's size, the stage curves, the positions and sizes of the stairs and stands, the LF platform's length, and the door positions.

### Measurements v1 (16 Nov 2026, superseded)

All four were taken by the team in the planning tool. Geometry and coordinates for every zone are in `archive/floorplan/auditorium-dimensions-v1-cable-plan.json`.

| Measurement | Value | Screenshot |
|---|---|---|
| Room size (tool tooltip) | 54.7 × 27.1 m | `01-x-45.95m-stage-edge-to-booth.jpg` |
| Stage edge to booth (X) | 45.95 m | `01-x-45.95m-stage-edge-to-booth.jpg` |
| Central strip to bottom wall (Z) | 11.58 m | `02-z-11.58m-strip-to-bottom-wall.jpg` |
| Top wall features to central strip (Z) | 11.62 m | `03-z-11.62m-top-wall-to-strip.jpg` |
| Strip end to booth (X) | 20.73 m | `04-x-20.73m-strip-end-to-booth.jpg` |

Derived from these: the strip is about 23.7 m long (45.95 − 20.73, minus about 1.5 m from the stage edge) and about 2.4 m wide, and the two open floor halves are about 46 × 11.6 m each (roughly 533 m² each). The depth adds up to about 26.8 m against the 27.1 m room, with the difference sitting in the dark blocks along the top wall and the bottom wall margin.

### From photos (19 Nov 2026)

The team's photos of the room in use put the back wall about 37 m from the stage front (about 10 m past the golf limit), not the 48.7 m the old cable plan implied, and show the heights (ceiling structure about 7.5–8.5 m, side trusses about 5.8 m), the wall finishes, the stage set and two exits in the 11.65 m wall. These are estimates, not measurements: method and implications in `20-auditorium-from-photos.md`.

**Revised 20 Nov:** the team says the room is much longer past the golf limit than the photos suggested ("maybe twice as long"). The estimate is now ≈ 20 m past the golf limit, so the back wall ≈ 47 m from the stage front and the room ≈ 53 m with the stage placeholder, which agrees with the old cable plan. The delay screen over the runway is two screens, one over each runway edge, facing outward (team). See the revision at the top of `20-auditorium-from-photos.md`.

### What the space means for golf

There is roughly 1,200 m² of open floor across the two halves. One adventure golf builder recommends 185–240 m² for an indoor 9-hole course, so 10 holes need roughly 200–270 m². That fits comfortably in one half with room for queues, leaving the other half free for the party.

The catch is cabling. Horizontal runs and vertical drops cross both halves every few metres. Either production routes the floor runs along the walls on the night, or the hole bases are raised (for example on battens) so cables pass underneath, with proper cable ramps wherever people walk. With one group of four per hole, about 40 people can play at once, so a big crowd needs a queue or timed slots.

### Safety flags

Two circuits on the plan are loaded past 100%: ND18 (LX4.2) at 101% and ND21 (LX6) at 106%. Above 100%, those breakers can trip in the middle of an event. This needs to go to whoever owns power, whatever happens with the golf. Separately, the course and its queues must not add new trip points over cable runs.

## Sourcing

### Recommended approach for a one-off event

| Option | What it means | When it makes sense |
|---|---|---|
| 1. Hybrid build (recommended) | Buy only the turf; a local carpenter or set builder makes bases, borders and obstacles from plywood or hard-coated foam, painted to the theme | Best value and most custom for a single event |
| 2. Hire a portable course | An event-rental company supplies, sets up and packs down | No build or storage; less custom. Get one quote as a price ceiling |
| 3. Buy a full course from China | Complete modular holes and fibreglass obstacles shipped in | Only if the course will realistically be reused or resold |

Turf is the one part worth buying ready-made, because it is light, cheap and hard to fake. 10 holes need roughly 60–80 m², which is below the 100 m² point where the cheaper bulk price starts on the listing found, so importing saves less than it would on a larger order. Get one local quote and one overseas quote with air freight in the week of 16 Nov, and choose whichever can guarantee delivery by mid-December.

The hero obstacles (windmill, barn tunnel, water wheel) should be built locally from plywood or hard-coated foam. Custom fibreglass from overseas is unlikely to arrive in time and is built for years of use the course doesn't need.

Most Alibaba listings called "mini golf course" are home putting mats. Useful search terms are "commercial portable mini golf", "adventure golf modular" and "putting turf".

### Quality checklist (one-off version)

- Get a turf swatch before ordering the full amount.
- Ask for fire-rating certificates for the turf and any foam, and check what the venue requires; this is about the indoor venue, not durability.
- A mid-range turf density is fine for one night; the top tier isn't needed.
- Skip the third-party pre-shipment inspection for a small turf order.
- Build modules two people can carry, that fit through the doors, and sit on rubber feet so nothing is screwed into the floor.
- If there's a real chance the course gets reused, screw the plywood bases together instead of gluing them so they can be stored.

### Research notes and sources (checked 16 Nov 2026)

| Source | Finding | Link |
|---|---|---|
| Alibaba listing, custom mini golf putting turf | $40/m² for 10–99 m², $20.60/m² from 100 m²; density tiers of 8,000, 12,000 and 15,000 tufts per m² | https://www.alibaba.com/product-introduction/Custom-Mini-Golf-Course-Indoor-Practice_1600560053544.html |
| Foshan Qingzhou Artificial Grass (PGM brand) | Verified custom manufacturer on Alibaba, about 490 staff, 100% on-time delivery record, 10 m² minimum order, about 20 days lead time for up to 1,000 m², ships from Guangzhou | https://pgmgolf.en.alibaba.com/product/1600249903020-817214813/PGM_custom_mini_golf_gazon_synthet_putting_green_grass_outdoor_yards_large_golf_training_aids_flag_poles_hole_cup_set_golf_green.html |
| Milco MFG (US) | Portable mini golf systems with powder-coated aluminium obstacles for daily commercial use; useful benchmark for "commercial grade" | https://portableminigolf.mediaroom.app/media-room/364747- |
| Natureworks (Australia) | Custom fibreglass mini golf props and themed courses; buy or hire | https://natureworks.com.au/products/minigolf-theming/custom-mini-golf-packages/custom-designed-mini-golf-course |
| Adventure Golf & Sports (AGS) | Custom modular mini golf system for courses in varied spaces | https://www.intergameonline.com/coin-op/news/modular-mini-golf-from-ags |
| Greenspan Projects brochure | Indoor 9-hole course needs about 185–240 m² | https://cdn.asp.events/CLIENT_DMG_Even_3A648F5C_9502_5004_99E8F7AED794D022/sites/SEA-2023-Arabic/media/libraries/brochures/12749-Greenspan-Projects-Adventure-Golf-Brochure-2023.pdf |
| ROLLER blog | Indoor 18-hole course about 5,000–10,000 sq ft; indoor 9-hole about 1,500–7,000 sq ft | https://www.roller.software/blog/cost-to-build-a-miniature-golf-course |

## Later research (16 Nov 2026, Claude Code)

Huadong Play evaluation, Singapore suppliers, other factories and cost benchmarks: see `04-sourcing.md` and `08-budget-model.md`. Planning logic: `01-how-to-think-about-this.md`.

## Ideas

Number the holes 10 down to 1, so finishing the course mirrors the midnight countdown, with hole 1 nearest the stage. The reference image's set pieces map well onto ten holes: windmill, barn tunnel, water wheel, curved path, plus simpler bank shots and ramps to keep build costs down.

## Decision log

Add a dated row whenever something is decided, and update the "Decided" section in `CLAUDE.md` to match. Recommendations from Claude are not decisions until the team confirms them.

| Date | Decision | Decided by |
|---|---|---|
| 2026-12-17 | Hole 6's four play fixes agreed (team member, "Sure"): funnel wedges in front of the mouths; the wall 36, not 40, so exit 1's way out is 10; the wall, kicker and bank fixed only after the test; felt where the right mouth's ball lands. A second adversarial review then dropped the felt (it could stall the ball; check the drop instead), narrowed the funnel to 8 and lengthened the stop board to 21.5 (`holes/06-pipes/working-sheet.md` §9.3). Build the box and the tee deck first and test the pipes. Final picture: `holes/06-pipes/final.png` | Team member |
| 2026-12-17 | Hole 6's round 4 build OK'd (team member): "Let's go ahead with our plan, this is what I generally want". 3 × 12 mm, S$71.22 (`holes/06-pipes/build.png`). Claude's play tweaks (wedges funnelling into the mouths, wall 36, obstacles movable until the test, felt where the dropped ball lands) still to confirm | Team member |
| 2026-11-16 | Course is for a one-off event | Team |
| 2026-11-16 | Event is the countdown party on 31 Dec 2026 | Team |
| 2026-11-16 | 10 holes | Team |
| 2026-11-17 | One night only: temporary, movable set-up; no permanent install; no reuse planned | Team |
| 2026-11-18 | Fact confirmed: the central strip is a raised runway, part of the stage, joined in a cross shape. Players can't cross it. No extra cross-arm: stage plus runway form the cross. Runway height still to confirm | Team |
| 2026-11-18 | Design brief: holes read together as one coherent "city", not a straight line; each hole interesting to play; a story that works in any order. Look like the Pixar Putt references (method, not characters). Neon optional. Claude's response, not yet decided: `archive/docs/09-city-concept.md` | Team |
| 2026-11-18 | Fact: the team's tape measurements replace the cable-plan geometry. Width 25.6 m (rough) = 11.65 + 2.4 runway + 10.25 + 1.3 LF platform; runway 22.54 m from the stage front to its tip. The box at the back is the sound console; each side of the runway has stairs nearest the stage, then two speaker stands (51.5 cm out); the stage corners curve to the side walls; doors or exits either side of the console. Plan v2: `archive/floorplan/auditorium-simplified.png` | Team |
| 2026-11-18 | Golf zone: the mini golf stays on the stage side of a line 27 m from the stage front (4.46 m past the runway tip); the floor beyond it is for other activities. The plaza layout v2 sits mostly beyond this line, so it needs redoing | Team |
| 2026-11-18 | Design direction: New York on countdown night, with a Times Square feel. Holes in the style of the hot dog and bicycle-wheel photos (`reference/user-refs/07`, `08`); lighting like the Electric Greens photo (`06`): it glows, but you can still see. Every hole interesting to play and to look at, well thought out and robust. Claude's response, not yet decided: `archive/docs/10-new-york-concept.md` (ten holes, layout v3, lighting spec) | Team |
| 2026-11-20 | Fact: the delay screen over the runway is two screens hung parallel to the runway, one over each edge (≈ 2.4 m apart), back to back: one faces the 11.65 m-side half of the room, the other the LF-platform half | Team |
| 2026-11-20 | Team's view (not measured): the room is much longer past the golf limit than the 19 Nov photo estimate, "maybe twice as long". Claude's estimate from that and the old cable plan: back wall ≈ 47 m from the stage front (44–50 m), ≈ 20 m past the golf limit; plan, layout v3 and the 3D model updated. Tape it to confirm | Team (estimate by Claude) |
| 2026-11-20 | Idea to explore, not decided: find the factories behind simple portable mini golf products (Taobao, Pinduoduo, 1688) and have one make custom lanes. Claude's response: `archive/docs/21-china-factory-contacts.md` (contact list, message in English and Chinese, how to trace a shop to its factory) | Team |
| 2026-11-23 | Fact: the team's only marketplace account is Taobao (it also signs in to Tmall and 1688); no Pinduoduo or Alibaba.com account. The round-2 sourcing brief skips Pinduoduo and browses Alibaba.com without signing in; PGM's export contact is reached by WhatsApp or email | Team |
| 2026-11-28 | Design input, not a decision: a team member asked how to build the course themselves on about S$3k, with limited experience, looking clean, robust and sturdy and on the challenging side to play, and asked for ChatGPT's materials list to be fact-checked. Whether S$3k is the budget ceiling is not confirmed. Claude's response, not decided: `archive/docs/22-diy-3k-build.md` | Team member |
| 2026-11-26 | Design input after the team played Kulnari Mystery Golf (24 Nov): keep New York (Statue of Liberty, pizza); take Kulnari's gimmicks as inspiration (curves, cups built into props, curling, plinko, changes of direction, a rally hill, terraces, trick tubes); holes should blend visually. The team's observations were logic-checked, and some corrected: `archive/docs/13-kulnari-benchmark.md` section 5. Claude's response, not yet decided: `archive/docs/14-new-york-iteration-1.md` | Team |
| 2026-12-11 | Plan from a team member, not a team decision: go deep on one hole first, then do the rest; the pilot should be easy enough for a first build but have a little of everything (3D printing, glue, power tools), and Times Square looked too hard. Claude's response, not decided: `archive/docs/23-pilot-hole.md` (hole 8 Hot Dog Cart, 4 sessions from Fri 11 Dec, build pack in `archive/pilot/`) | Team member |
| 2026-12-11 | Decided by a team member: the pilot hole is hole 8, Hot Dog Cart (doc 23's recommendation); source the materials locally (Singapore industrial areas) to get them quickly; wants unambiguous step-by-step instructions. Claude's response: `archive/pilot/hole8-step-by-step.md`. Route (doc 22 DIY) and budget still not confirmed by the team | Team member |
| 2026-12-15 | The factory route (Taobao / 1688) is dropped: a seller quoted about S$12k, about S$3k of it shipping from China. Budget about S$3–4k at most. The team builds it themselves from off-the-shelf and found objects (skate ramps, kids' slides, inflatables, bike wheels, PVC pipe, sand), with 3D printing for detail and a contractor for big or precise cuts; practical over perfect; buy in person in Singapore. The team's deck is the working plan (`docs/team-deck.md`); earlier plans move to the backlog (`archive/README.md`). Still to confirm: the venue (the deck's floor plan isn't the auditorium), 8 or 10 holes, "10 min a team of 4", and the scoring. Claude now works hole by hole with questions, starting with hole 1 (`holes/01-statue-of-liberty/working-sheet.md`) | Team (reported by a team member) |
| 2026-12-15 | Venue: The Yard (TLR 1), not the auditorium. Golf goes in the main room (with the stage) and the HeartTots Room; the entrance isn't used. Measured: main room 15 m across, HeartTots Room 4.5 m wide, Media Control Area 6.45 × 3 m, 6.7 m of the side; the rest of the side not measured (Claude's estimate ≈ 14 m). 10 holes for now, probably pruned to 8. Hole 1 is the team member's Liberty Island design: ramp up onto an island with the statue, water at floor level around it; the statue in proportion to the hole, not person-sized; players play from outside the holes. Claude's measurements for it (3.47 × 1.44 m) are a proposal | Team member |
| 2026-12-15 | Hole 1, version 2 (team member's design): the statue in the middle of the island, the cup behind her, played round her with the water in play on every shot; the island a hollow platform rather than solid; no tall pedestal. Claude's response: a low solid bumper under the statue instead of the pedestal, a 3.6 mm band instead of curtains (balls can't get under), island ⌀ 120 cm, 359 × 164 cm overall; plywood two 12 mm and one 3.6 mm sheet, S$59.23 at Sing Mah Hup Kee's prices (`holes/01-statue-of-liberty/working-sheet.md` §7). Not built or bought yet | Team member |
| 2026-12-15 | Hole 1, round 4 (team member's answers): no hole-in-one (the cup stays 35 cm straight behind the statue); a ball in the water costs 1 stroke and is replayed from where it was played; the statue's bumper is a 160 mm PVC pipe offcut; the island stays low (10 cm), no curtains; the ramp is made from plywood; the water is blue felt or carpet; no bicycle wheel or blue foam on this hole; Claude's ramp fix accepted (the ramp stands on the floor, so no step at the lane); the team member phones Sing Mah Hup Kee. The team's 3D printer is a Bambu Lab H2C (`docs/printer-h2c.md`). Still open: statue 45 or 60 cm, the model, the stroke cap; the team works out hole 1's budget and who builds. `holes/01-statue-of-liberty/working-sheet.md` §8 | Team member |
| 2026-12-15 | Hole 1's statue: "the cleaner one at 60 cm", which Claude reads as The Kracken's model (Printables 31771, CC BY 4.0, commercial use allowed) rather than the bronze scan. Printed on the H2C in three pieces plus pins, ≈ 1 kg and ≈ 15–25 h (Claude's estimate; slicing gives the real figure); torch ≈ 80 cm above the floor. Files and a printing handoff: `holes/01-statue-of-liberty/statue/`. Credit at the hole required | Team member |
| 2026-12-16 | Hole 1 is settled: version 2 as in `holes/01-statue-of-liberty/working-sheet.md` §7–8 (statue in the middle on a PVC bumper, cup behind her, hollow 10 cm island, ramp on the floor, 359 × 164 cm; The Kracken's statue at 60 cm). Left to do: plywood, printing, building. The stroke cap becomes a course-wide question. Next: hole 2 (Bike wheels) | Team member |
| 2026-12-16 | Hole 2 (Bike wheels), round 1 answers: four half wheels, standing across the lane and facing the player; the ball always goes round them, never through; medium difficulty; the wheels are bought, not found; the New York touch comes later. The lane should be in proportion to the room and the wheels, played from outside and "not miniature", like Kulnari's first hole. Claude's proposal, not yet confirmed: 122 × 488 cm (two plywood sheets long) with 16-inch wheels. Turn order (whole course) still open. `holes/02-bike-wheels/working-sheet.md` §5–6 | Team member |
| 2026-12-16 | Hole 2 (Bike wheels), round 2 answers: 16-inch wheels; the wheels aren't cut: each whole wheel drops through a slot in the deck with about a quarter below the grass, and the deck not too tall; bought on Shopee. Whole course: everyone plays at once, shot by shot. Claude's proposal, not yet confirmed: keep 122 × 487 cm, a 10 cm deck (4 sheets of 12 mm); a coloured ball each and knocked balls go back. `holes/02-bike-wheels/working-sheet.md` §8 | Team member |
| 2026-12-16 | Hole 2 (Bike wheels) settled: "Hole 2 is OK". Version 3 as drawn: 122 × 487 cm, a 10 cm deck, four whole 16-inch wheels through slots, 4 sheets of 12 mm (S$94.96). Cut it. `holes/02-bike-wheels/README.md` | Team member |
| 2026-12-16 | Deck height for holes 1 and 2 stays at 10 cm (the team member asked whether it was too low; Claude gave pros and cons). The excitement comes instead from an LED glow strip under each deck's edge and painted or printed sides (agreed in principle; details later). Hole 2 keeps 4 × 12 mm; both holes can be cut | Team member |
| 2026-12-17 | Hole 3 (Loop), round 1 answers: the slide's numbers are only visual; size it from what prints, the room and players outside. A New York street, painted wood instead of carpet, a solid-colour printed loop, 2–3 taxis after the loop as the New York touch, medium. Claude's proposal, not yet confirmed: loop ≈ 42 cm, lane 61 × 332, three taxis with the cup behind one, 2 × 12 mm. `holes/03-loop/working-sheet.md` §5–6 | Team member |
| 2026-12-17 | Hole 3 (Loop), rounds 2–3: loop ≈ 42 cm in PETG and lane 61 × 332 confirmed. Taxis: not printed; plywood side profiles standing across the road ("maybe"). Paint test and modules still open. `holes/03-loop/working-sheet.md` §6–7 | Team member |
| 2026-12-17 | Hole 3 (Loop) settled: "this hole is OK". Cup at the very end behind both taxis (T1 at 245 with a felt face, T2 at 295); two long modules (173.2 and 159.2) with the seam under the loop; 2 × 12 mm, S$47.48. Paint test and loop test before building. `holes/03-loop/README.md` | Team member |
| 2026-12-16 | Hole 5 (the deck's wooden ramp): from Claude's four ideas (the Ladder, the Arcade Board, Manhole Dash, Putt and Drop), the team member chose **B, the Arcade Board**: putt up a ramp into one of several holes, scored by which hole. Claude's design, a proposal not yet confirmed: 12° plywood ramp, six holes in a 3-2-1 pyramid, gutter, one extra putt after a miss, Coney Island arcade look, 253.5 × 82.4 cm, plywood S$59.23, ≈ S$160–240 in all (`holes/05-arcade-board/working-sheet.md` §9). Not built or bought yet | Team member |
| 2026-12-16 | Hole 5, round 2 answers: hole 5 scores **points, not strokes**, unlike the rest of the course; the name **BOARDWALK ROLL** stays; transport is the team's to handle; there's room for both sides open; hole 4's overlap is parked and the join with hole 6 waits until hole 5 is done. Claude's proposals, not decided: 100/50/10, a miss 0, 2 balls each added, and a separate high-score box on the card (`holes/05-arcade-board/working-sheet.md` §9.12) | Team member |
| 2026-12-16 | Hole 5 scoring, revised: the whole course counts strokes, and hole 5 does too. Its six holes are each worth a different number, 1 (top) to 6, added straight onto the card. This replaces the points answer above. Claude's proposals, not decided: ace 1, middle row 2 and 3, bottom row 4 (small middle), 5 and 6; a miss means putt once more, +1, and two misses score 7 (`holes/05-arcade-board/working-sheet.md` §9.13) | Team member |
| 2026-12-16 | Hole 5 layout (team member, from a reference photo): the six holes are scattered and not uniform; the top hole scores 1, and the harder a hole is to sink, the lower its number, up to 6. This replaces the pyramid. Claude's layout from the ball model, not decided: positions and sizes in `holes/05-arcade-board/working-sheet.md` §9.14, with no hole directly below the 1, 2 or 4 | Team member |
| 2026-12-16 | Hole 5 layout, final from the team member: copy the reference photo ("just replicate this"). Six equal ⌀11.1 cups placed as in the photo and scaled to the ramp; two ribs moved to fit them. Replaces the earlier scattered layouts (`holes/05-arcade-board/working-sheet.md` §9.15) | Team member |
| 2026-12-16 | Hole 6, Pipes (team member): keep the twist and the surprise (players don't know which pipe goes where), but the pipes looked too long and complicated and a ball might get stuck. Claude's response, not decided: the twist box, a straight lane with a 14 cm ramp up to three mouths and a 70 cm lidded box of three short downhill pipes (`holes/06-pipes/working-sheet.md` §5) | Team member |
| 2026-12-16 | Hole 6 (team member): keep the L shape; the pipes should have clear lucky and unlucky ones. Claude's response, not decided: a raised deck under leg 1 and the corner, and a lidded box just after the corner with three short pipes: Express (lucky), Local, and Wrong way (unlucky, into a tray, back to the tee) (`holes/06-pipes/working-sheet.md` §6). Round 2's twist box was found to clash across the pipes' full width and is superseded | Team member |
| 2026-12-16 | Hole 6, round 3 answers (team member): the raised deck with the pipe box just after the corner; three pipes, Express (lucky, can give a hole-in-one), Local and Wrong Way; Wrong Way sends the ball back to the tee with the shot counted, no extra stroke; New York subway theme with made-up names. Next: the cut list (`holes/06-pipes/working-sheet.md` §4) | Team member |
| 2026-12-17 | Hole 7, Bridge, round 1 questions 1–4 (team member): a level bridge with no walls, where falling off into the river is the miss; the Brooklyn Bridge, not the Golden Gate; painted plywood, no metal sheet; 25 cm wide, checked by the tape test at 20, 25 and 30 before cutting (`holes/07-bridge/working-sheet.md` §5) | Team member |
| 2026-12-17 | Hole 7, round 1 questions 5–8 (team member): 3D-printed Brooklyn Bridge towers with the arches above the deck; hole 1's water rule, and a ball stopped on the bridge is played where it lies; rectangular platforms; placed below hole 1 as on the deck's plan. Design settled; build and cut list next | Team member |
| 2026-12-17 | Hole 7: a ball stopped on the bridge stays played where it lies, after the review warned it can be 65 cm in; players may step onto the taped-down felt to reach it | Team member |
| 2026-12-17 | Hole 7's build OK'd (team member): 2 × 12 mm, S$47.48, cut after the tape test sets the bridge's width (`holes/07-bridge/build.png`) | Team member |
| 2026-12-17 | Cutting: the team has its own contact to cut the wood, so no shop cutting service is needed. To confirm with them: who supplies the plywood, and whether they cut curves and holes too | Team member |
| 2026-12-17 | Hole 6 round 4 OK'd by the team member as drawn (`holes/06-pipes/round4.png`): the box before the corner, three crossing routes to three exits, a wall between exits 1 and 2. Next: its build and cut list | Team member |
| 2026-12-17 | Hole 7's bridge narrowed to 20 cm (team member), from 25: harder, about 50–60% of putts stay on (estimate). Towers 36 wide with 7.5 arches; cut list redrawn, still 2 × 12 mm | Team member |
| 2026-12-16 | Repository restructured at the team member's request, for one source of truth that a new session can read: `STATUS.md` (what's done and not), `for-the-carpenter/` (the order and every cut list), `holes/NN-name/` (a short README plus the working sheet and drawings per hole), `venue/`, lean `CLAUDE.md` with `docs/design-rules.md`, and everything from before 15 Dec in `archive/`. The second team member's hole 5, 6 and 7 branches (`friendly-maxwell`, `bold-noether`, `funny-feynman`) were merged in first | Team member |
| 2026-12-16 | `main` is the shared source of truth. Every Claude session, on either team member's account, merges the latest `main` before working and pushes every output to `main` straight away, so both team members always see each other's work (rule in `CLAUDE.md`, Git). The work so far (holes 1, 2, 5, 6, 7 and the restructure) goes to `main` now | Team member |
| 2026-12-17 | Hole 5 (Arcade Board) settled: "I think hole 5 is ok". Size 253.5 × 82.4 cm and the photo's cup layout as drawn; a miss: putt once more, +1, two misses score the course's stroke cap; no bulbs on the sign. Cut it: 2 × 12 mm + 1 × 3.6 mm, S$59.23. Hole 6's build is not OK'd yet ("still needs some work") | Team member |
| 2026-12-17 | Hole 6, round 4 (team member): the gimmick wasn't used to its full potential. The box moves before the corner, as in the first sketch; right mouth → exit 1 behind a wall (worst), left → exit 2 past the wall rolling left, middle → exit 3 toward the cup (best); the wall costs a stroke organically; the tray and back-to-the-tee are dropped; players learning the best mouth is fine; names later. Claude's drawing (`holes/06-pipes/round4.png`, reviewed, 4 blockers fixed) is a proposal: sizes, a drop route under the others, a kicker and a bank. Round 3's build and cut list are superseded | Team member |
| 2026-12-17 | Hole 4: a subway car (open top, seats along the sides, poles down the middle, played from outside) replaces Broadway. Both walls low, cup at the far end, no "Mind the gap" doors, sharing the subway theme with hole 6 is fine. Course-wide: print, don't paint, anything with detail (`docs/design-rules.md`) | Team member |
| 2026-12-17 | Hole 4 (Subway Car) settled: Claude's round 3 drawing after review, 60 × 360 inside, three modules, six 20 mm poles, door boards, printed floor and walls; seat covers 3D-printed; the team makes the artwork with ChatGPT from Claude's prompts. Cut it: 3 × 12 mm, S$71.22 | Team member |
| 2026-12-17 | No "move one putter-head off a wall or pole" rule (team member: "nah", asked about hole 4): a ball is played as it lies | Team member |
| 2026-12-18 | Hole 8 is Midnight Pinball (replaces the Sand and Ball Drop ideas): a 240 × 80 lane in two 120 halves, eight fixed 110 mm PVC bumpers, four rail wedges, a removable centre ramp or flat side routes; count every stroke, no bonus scoring. Rev 08 cutter package adds B7 + B8 (2 × 12 mm, S$47.48) to the 1–7 order; positions held until a full-size mock-up passes | Team member |
| 2026-12-18 | Hole 7: the bridge stays 20 wide; no river: the hole is one width (82.4) with two 12 mm side boards (180 × 20.8) that catch a fall (+1, replay); goal platform 80 wide. Hole 4: 3D-printed passengers (7 figures, positions set in the play test) make the slalom harder. The ball is 42.7 mm (Decathlon). Cut list redrawn: still 17 + 2 sheets, Rev 09 PDF | Team member |
| 2026-12-18 | The cutter is manual (no CNC): 3 mm saw cut, cuts everything by Thu 24 Dec, may build. The wood order is settled. The team wants no curves, only straight lines and drilled holes (Claude to redraw holes 1 and 5, and the small curves elsewhere). Grass: 7 rolls bought, S$140 | Team member |
| 2026-12-18 | No curves anywhere, and the cutter cuts every hole and shape (no home cutting): hole 1's island is an octagon with flat 3.6 mm skirt faces (from the spare 3.6 sheet); hole 5 has straight formers, a gable sign and square deck holes; hole 3 has straight-line taxis; hole 6's far wall has square openings. Rev 10 cutter PDF; the wood order is unchanged (17 × 12 mm + 2 × 3.6 mm) | Team member |
| 2026-12-20 | Claude's setup: the Git rule and the redraw step are now enforced by hooks in `.claude/settings.json` (bring in `main` at the start and with each message; before finishing, redraw stale drawings and require everything committed and on `main`), deny rules (no reading `.env` or SSH keys, no force-push, branch deletion or discarding uncommitted work) and a GitHub check on every push (`tools/check.py`: links, tools compile, no secrets). `CLAUDE.md` trimmed to what Claude can't see in the repo | Team member (asked for it) |
| 2026-12-22 | Holes 3, 4 and 7 are released to the cutter before hole 3's loop test, because the cutter finishes on Thu 24 Dec. Only the loop's notch (3·A1, 3·A2) and hole 7's D2 and D3 wait. Risk taken: about one sheet (S$23.74) if hole 3 is dropped | Team member |
| 2026-12-22 | The statue's model was too detailed and bumpy to print well, so prints are to be smooth. Claude smoothed the statue and modelled every other printed part (hole 2's fillers, hole 3's loop, hole 4's passengers, seat covers, caps and flanges, hole 7's towers) as plain, smooth, support-free shapes: `for-the-printer/README.md`. The printing order and the seat covers being the first to drop are Claude's proposal | Team member |
| 2026-12-22 | Carpenters can't take on last-minute work this complicated, so they get only the wooden shape: no extra ribs or layers beyond what it needs to stand, no decorations, no 3D prints. Cut-outs stay; the team fits the rest. Hole 6 loses its pipes. Two copies, one for the carpenter and one for the team; the manual is to be made with GPT-6.3 Astra. The sizes (163 pieces, 20 sheets, `for-the-carpenter/skeleton/`) are Claude's proposal | Team member |
| 2026-12-23 | Ball holes are 10.8 cm across (were 11.1), and hole 1 is 16.5 cm high (was 10), both changed with the carpenter. The team member wants the other holes at 16.5 too: more exciting. Claude redrew holes 1–4 and 6–8 that way (hole 5 keeps its heights): still 163 pieces and 20 sheets. To confirm: that 16.5 is the height of the deck itself | Team member |
| 2026-12-23 | The colours, in six Nippon Paint chips and white (codes in `docs/colours/README.md`; the green chip, Green Tuft, was dropped the same day: those floors are grass, not paint): 1 and 2 brown borders and grass (1 with a blue mat); 3 light grey borders, dark grey road, white markings, yellow taxis, red loop; 4 light grey with blue seats; 5 red borders, light grey base; 6 brown borders, grass, and blue, red and yellow tunnels; 7 blue borders, grey floor and bridge (so no grass); 8 blue borders and ramp, yellow wedges, grass, 3D-printed cylinders. Still to confirm: paint instead of vinyl on hole 4; print or pipe for hole 8's cylinders | Team member |
| 2026-12-23 | Hole 8's lane is painted light grey (Jumbo Elephant), not grass. Holes 1, 2 and 6 are the only grass ones now | Team member |
| 2026-12-23 | Hole 5 (Boardwalk Roll): the lane and ramp stay the original wood colour (bare plywood, clear varnish), not light grey. The red borders stay | Team member |
| 2026-12-23 | Hole 7 becomes a San Francisco bridge in plywood, not 3D printed, with ropes, and nothing sticking out beside it. Claude's design: towers 60 above the deck, two ribs under the bridge's edges, three flat floor strips, two main ropes and 30 hangers (`for-the-carpenter/skeleton/MiniGolf-Bridge-and-Taxi-Plans.pdf`). One more sheet: 21, S$498.54 | Team member |
| 2026-12-23 | Hole 8 stays Midnight Pinball; the pool table isn't swapped in | Team member |
| 2026-12-23 | Hole 4's plain walls get windows, doors and a stripe, "either painting or printing". Claude picked paint: no print shop over Christmas, and the colours are already on the list | Team member |
| 2026-12-23 | Hole 3's taxis go to the carpenter: four shaped boards, glued in pairs | Team member |
| 2026-12-23 | Hole 6: players shouldn't be able to see which mouth leads where. Claude added one plain board and a felt curtain at the back. Whether the crossing pipes come back (dropped 22 Dec) is still open | Team member |
| 2026-12-24 | Hole 6: the crossing pipes come back ("Bring the pipes back"). Claude's design: one straight, two that cross with one bend each, no elbows; the covered ramp is still cut as the spare. The carpenter's files don't change | Team member |
| 2026-12-24 | Hole 6: the full version of 17 Dec, not the one-crossing one ("bring back the more complicated hole with the pipes … This was the whole gimmick"): three crossing half pipes, the drop, the stop board, the wall, kicker, bank and wedges. Claude fitted it to the simple frame: seven more boards on the same 21 sheets, printed stands and wedges | Team member |
| 2026-12-24 | Hole 7: no ribs, just supports exactly as wide as the bridge; and no side boards beside it: "platform, bridge, platform". Claude's details: seven supports, one every 30; the bridge is screwed to both platforms at the venue, because alone it tips over. 35 pieces, 2 sheets, so the course is back to 20 sheets, S$474.80 | Team member |
| 2026-12-25 | Try holes 3 and 8 with no 3D printing: a plywood loop, and hole 8's bumpers, ramp, wedges and sign in wood. Two manuals in `docs/wood-version/`. A trial: the printed loop stays as the spare | Team member |
| 2026-12-25 | Hole 2 gets humps, like the grooves on a backyard putting course ("Humps on hole 2"). Claude's proposal for them: two long-grass ridges and one low hump, foam on the wood (`holes/02-bike-wheels/humps.png`). The wood doesn't change | Team member |
| 2026-12-27 | Ball holes are 12 cm across (were 10.8). Claude checked holes 1–8 in the model: same centres, clear of every cross piece. The drawings aren't redrawn yet | Team member |
| 2026-12-28 | Rules and running: fewest strokes wins; off the course on any hole: restart, +1; hole 5 scores strokes + the hole's number (was the number alone); teams of 5, 25 min + 5 buffer, 5:30–11:30 pm; Route A holes 1, 3, 7, 8, Route B holes 2, 4, 5, 6 | Team member |
| 2026-12-28 | The loop (hole 3) and the cylinders (hole 8) are 3D printed, not wood: the 25 Dec wooden trial is dropped. Hole 8's ramp is wood. The woodworker gets only the pieces of the final plan that aren't built yet (`for-the-carpenter/new-wood/`) | Team member |
| 2026-12-28 | Hole 1's island gets boards from its edge down to the floor. Claude's design: seven faces, 12 mm, 16 high, brown | Team member |
| 2026-12-28 | Hole 8 is too short: a third box, the same size as the other two, goes in the middle, so it's 362 long (was 242). Claude moved the ramp to the middle of the new box and hole 8 to below the Bridge on the floor plan (proposals) | Team member |
| 2026-12-28 | Hole 3: a wooden support under the loop, because it isn't stable on the boxes as built. Claude's design: two stools on the floor, and the opening widened to 27 (`holes/03-loop/how-the-loop-is-held.png`) | Team member |
| 2026-12-29 | Hole 1: no skirt round the island after all (undoes 28 Dec). The last wood to cut is hole 3's loop support and funnel boards, hole 6's back panel, hole 7's bridge pieces, and hole 8's middle box, ramp and four triangles | Team member |
| 2026-12-29 | Hole 4's windows and doors are printed in full colour on A1 foamboard, not painted: the team asked for the print files. Claude's art and layout: five sheets, 73 pieces (`holes/04-subway-car/foamboard-print/`) | Team member |
| 2026-12-29 | The woodworker's papers show only the new wood as work to do, and mark everything that's standing as already built: they had read the older cut list as building the whole course again (`for-the-carpenter/new-wood/MiniGolf-Build-Only-These.pdf`) | Team member |
| 2026-12-30 | Hole 3's two taxis are made by the woodworker, with the last wood (piece 7, four boards) | Team member |
