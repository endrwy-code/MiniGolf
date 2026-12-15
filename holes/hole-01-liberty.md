# Hole 1: Statue of Liberty (working sheet)

Started 15 Dec. This is a working sheet: the team's idea, the facts that fill its gaps, the questions to settle, and the answers as they come. Nothing here is decided until the answers log says so.

Picture: `reference/team-deck-2026-12-15/04-hole-1-liberty.jpg`. Deck summary: `docs/24-team-deck.md`.

**Where it stands (15 Dec, round 2):** the team member answered round 1 (section 5). The hole is now **Liberty Island**: putt up a ramp onto a raised island with the statue on it. Water at floor level surrounds the island; too soft rolls back to you, too hard drops into the water and you restart. Players stand outside the hole. Claude's check and measurements: section 6. The drawing is `holes/hole-01-plan.png`, made by `tools/make_yard_sheets.py`. **Round 2 questions: section 6.6.** Sections 2–4 are round 1 and still hold except where section 6 says otherwise.

## 1. The idea, as the team described it

- **Slide 4:** a keyhole green: a straight lane rising on a ramp to a round green. The Statue of Liberty on her pedestal stands at the back of the circle, with the cup in front of her and a rail all round. Notes: statue "life sized", "3D print"; ramp "3D printed" or "buy skateboard ramp?"; "blue foam", "grass patch"; surface GRASS.
- **The sketch** is titled "Bicycle wheel liberty". It shows a lane running into a ringed circle, with tick marks round the ring and along both sides of the lane.
- **In the chat (15 Dec):** "a ramp, a skateboard ramp, a platform, a 3D-printed Statue of Liberty". Combine several printed parts to get a bigger statue, allowing for print time, and find a model. Use cheap parts, cut holes in them, and make them fit together well. A contractor does the precise or heavy cuts; wood or planks fill the gaps and join it all.

**How Claude reads it (check this, it may be wrong):** you putt up the ramp onto a raised round green and try to stop near the cup at the statue's feet. A putt that's too soft rolls back down to you. A putt that's too hard hits the pedestal.

**What's good about it:** it's simple to explain and instantly New York; the statue doubles as a photo spot next to a photo booth; and an uphill green sends a missed putt back to the player, so nobody climbs in after the ball. A hole that brings misses back to you is a good hole for a 10-minute round.

## 2. Gaps, with the facts to fill them

### 2.1 "Life-sized" and "3D print" don't fit together in 16 days

The real statue is 46 m from heel to torch and stands on a pedestal and foundation of about the same height again (93 m from the ground to the torch tip; [NPS](https://home.nps.gov/stli/learn/historyculture/statue-statistics.htm)). So "life-sized" here must mean something like "as tall as a person", and printing it is a time problem, not a skill problem.

A rough estimate for a hollow print (3 walls, 0.4 mm nozzle, about 30% extra for supports and joints). Treat these as order-of-magnitude figures, and check them by slicing the real model:

| Statue height (figure only) | Filament | A fast printer (Bambu-class, 30–40 g/h) | An older printer (Ender-class, 10–15 g/h) | Pieces on a 25 cm bed |
|---|---|---|---|---|
| 30 cm | ≈ 0.25 kg | ≈ 6–8 h | ≈ 15–23 h | 1–3 |
| 60 cm | ≈ 0.9 kg | ≈ 23–30 h | ≈ 60–90 h | ≈ 3–6 |
| 1.0 m | ≈ 2.5 kg | ≈ 63–84 h | ≈ 170–250 h | ≈ 12–20 |
| 1.8 m (a tall person) | ≈ 8 kg | ≈ 200–270 h | ≈ 540–800 h | ≈ 40–60 |

From 15 to 31 Dec one printer has at most about 380 hours, and holes 3 (loop parts) and 7 (bridge) also want it. So:
- **Up to about 60 cm:** a weekend on a fast printer. Realistic.
- **About 1 m:** a week of non-stop printing, and 12–20 parts to glue, fill, sand and paint. Possible only if hole 1 gets the printer to itself.
- **Person-sized:** doesn't fit on one printer before 31 Dec.

Filament is about S$14–16 a kg as Bambu refills on Carousell (11 Dec; `pilot/hole8-step-by-step.md` B.1), so cost isn't the problem; time is.

Ways to make her look big without printing her big. These are options to weigh, not Claude's pick:
- **Put a smaller print up high.** On the real monument the pedestal is about half the height, so a 60 cm statue on a 60 cm painted pedestal (a box of plywood or blue foam) stands 1.2 m tall, and the pedestal costs almost no printer time.
- **A life-size flat cut-out** (a printed standee on foam board or corrugated plastic from a large-format print shop) behind the cup, with one 3D-printed piece that stands proud: the torch, with an LED inside it.
- **Carve her from blue foam**, stylised rather than detailed.
- **"Rounded inflatables"** (slide 3): an inflatable statue, if one can be bought locally in time.

Free scanned models of the statue are on the usual 3D model sites (search "Statue of Liberty scan"). Check that the licence allows this use.

### 2.2 Does the ball ever touch her?

On the slide she stands on the green, just behind the cup, so every firm putt hits the pedestal. A hollow print hit 300 times in a night gets knocked over or cracked. There are two ways to do it:
- **Backdrop:** she stands outside the rail and is never touched. She can be light and fragile.
- **Obstacle:** the pedestal is a solid block, fixed down, and becomes a backstop the ball bounces off, perhaps back toward the cup. The statue sits on top, out of the ball's reach.

### 2.3 The ramp: a skateboard ramp is the wrong shape

The physics, using doc 14's carpet drag (0.6 m/s²) and an assumed 1.0 m/s² for short artificial grass (not measured):

| Climb | Ramp length at 8° | Slowest putt that just gets up (carpet / grass) | The same hit on a flat carpet would roll |
|---|---|---|---|
| 10 cm | 0.7 m | 1.5 / 1.7 m/s | ≈ 2–2.5 m |
| 15 cm | 1.1 m | 1.8 / 2.1 m/s | ≈ 3–3.5 m |
| 20 cm | 1.4 m | 2.1 / 2.4 m/s | ≈ 4–5 m |
| 30 cm | 2.2 m | 2.6 / 2.9 m/s | ≈ 6–7 m |

The ball still has to roll across the circle to the cup, so add a little. **10–15 cm is a firm, normal putt; 30 cm is a hard hit that most children won't make.**

Why a skate ramp doesn't suit this:
- **Kickers are steep and curve upward at the top to launch a wheel.** A golf ball going fast at that lip takes off. A golf ramp wants a flat, gentle slope of 5–10°, smooth joints at both ends, and side rails.
- **Below about 5°, a slow ball can stop on the slope.** In our 3D model a 3° carpet crest held a stopped ball (CLAUDE.md, lessons). The hole's main feature, a miss rolling back to you, only works if the slope is steep enough.
- **A ramp needs walls.** Without them the ball rolls off the side, and the ramp's open edge is a trip hazard.
- **"Drill holes into skateboard ramps"** (slide 3) is about holes 4 and 5, not this one.

What could make the ramp instead:
- **A plywood wedge:** two long triangles and a top sheet. A plywood merchant cuts it straight on a panel saw.
- **A blue foam wedge** cut with a hot wire, with a thin plywood or hardboard top so it doesn't dent.
- **Rubber kerb or threshold ramps** from a hardware shop: already the right shape, heavy, and they don't slide. Not checked yet.
- **A skate ramp** only if it has a flat top and is no steeper than about 10°.

### 2.4 Where do people stand?

Your hole 8 slide already asks this, and it applies here too. If the circle is 10–20 cm up, players step onto it for their second putt or to pick the ball out of the cup.
- **Blue foam alone dents under a heel, and its edges crush.** Put a plywood top on it, or keep the circle low enough to reach into from outside.
- A raised edge with no rail is a trip and a fall. The rail round the circle keeps balls on the green and keeps feet off the edge.

### 2.5 The rail round the circle

Curved rails are the hardest part of any DIY hole. Options:
- **Plastic lawn edging.** L-shaped edging 10 cm high × 10 m costs S$39.90; a 1.2 m circle uses about 3.8 m of it. It bends easily, but soft plastic absorbs the ball's energy, so rebounds are dead. Back it with blocks, and drop a ball against it in the shop.
- **A bicycle tyre laid flat as the border.** Is that what the sketch means? A road-bike tyre is about 0.67–0.70 m across, which is tight for a cup and a statue base inside it; a 29-inch mountain-bike tyre is about 0.74 m.
- **A strip of 3 mm hardboard or plywood** bent round blocks screwed to the base.

### 2.6 The grass

- **Long landscape turf (15–20 mm) is slow and bumpy for putting.** Short "event" grass carpet (about 8 mm) rolls truer.
- On the ramp, glue it down or it creeps.
- **Run one piece over the joint from the ramp to the circle**, so there's no edge for the ball to catch.

### 2.7 The cup

Earlier work still applies (doc 13 section 5.3): flush with the surface, sleeved, 60–68 mm deep, with a soft bottom so the ball doesn't bounce out. An offcut of 110 mm uPVC drainage pipe makes the sleeve. In foam, cut the hole with a knife; in plywood, use a 111 mm hole saw. A 10–15 cm raised circle is deep enough to sink the whole cup.

### 2.8 Things to remember

- **Weight:** blue foam (XPS) weighs about 30–35 kg/m³, so a 1.2 m disc 15 cm thick is about 6 kg. Light and easy to move.
- **Fire:** XPS is combustible. Ask the venue whether foam props are allowed indoors (this was an open question for the old venue too).
- **A contractor may not be needed for this hole.** The merchant's panel saw does the straight cuts. A jigsaw and a string compass cut a plywood circle. A hot-wire cutter or a long blade cuts foam. The contractor is more likely needed for holes 2, 3 and 6 (cutting metal wheels and pipe).

## 3. Questions for you

Answer in your own words; short is fine. **1, 4, 5 and 6 decide most of the rest**, so they come first.

**The play**
1. Describe the shot in one or two sentences from the tee: where the ball starts, what the player has to do, and what happens if they hit it too soft, too hard or off line.
2. The ring round the circle and the edges of the lane in your sketch have tick marks. Are they slopes (a bowl that funnels the ball toward the cup), a bicycle tyre as the border, or just drawing? Where does "bicycle wheel" come in on this hole?
3. How high is the circle above the floor, and do players step onto it?

**The statue**

4. What does "life-sized" mean to you: as tall as a person, tall enough to see from across the room, or as big as the hole?
5. Is she a backdrop (never touched) or part of the play (the ball can hit her base)?
6. Which 3D printer is it (model and bed size)? How many hours a day can it run, and who's good at splitting, gluing and finishing big prints?

**The build**

7. Rough size: how long and wide is the lane, and how wide is the circle? Where on the plan does it go, and what's next to it?
8. The ramp: are you set on buying a skateboard ramp, or open to a gentle wedge you make? If you're buying, which one? What are its height and angle?
9. What's the blue foam for exactly: the raised circle, the pedestal, the ramp, or the statue?
10. What's this hole's share of the S$3–4k?

## 4. Where to buy hole 1's things in Singapore (walk-in where possible)

Checked 15 Dec from listings, not visited. Phone or WhatsApp before going.

| Item | Where | Walk in? | Found | Notes |
|---|---|---|---|---|
| Artificial grass, 8 mm event carpet | **Garden Group (Singapore)**, 35 Kallang Pudding Road, Tong Lee Building Block A (rear wing), #09-01A, S349314. Tel 6699 9345, WhatsApp 9383 4500 ([site](https://www.gardensingapore.com/pages/contact-us)) | Self-collect Mon–Sat 11 am–5 pm; closed Sun and public holidays | S$13.80 for a 1 × 2 m piece on sale (regular S$24); the page showed only 2 in stock ([listing](https://www.gardensingapore.com/collections/artificial-grass-turf/products/artificial-grass-carpet-8mm-best-carpet-for-event-decorations-and-display)) | 2 m wide. Rolls better than long turf. Ask whether more is in stock |
| Artificial grass, 15 mm | Same shop | Same | S$13.90 a m² in 2 m widths, cut 1–25 m long; fire rating listed as DIN 51960 Class 1 ([listing](https://www.gardensingapore.com/collections/artificial-grass-turf/products/151-artificial-grass-sunturf-ecoturf-15mm-per-square-meter)) | Slower and bumpier for putting |
| Lawn edging (curved rail) | Same shop | Same | L-shaped, 10 cm × 10 m: S$39.90; 5 cm × 10 m: S$29.90 ([listing](https://www.gardensingapore.com/collections/lawn-edging/products/lawn-edging-l-shape-garden-edge-10m-l-x-5cm-height-black)); flexible 15 cm × 9 m: S$15 | Test the bounce in the shop |
| Blue foam (XPS) | No walk-in shop found yet. eezee.sg lists SY blue XPS boards, delivered ([listing](https://eezee.sg/product/sy-extruded-polystyrene-foam-insulation-blue-0f0e888ac5)). Kingspan makes XPS in Johor and stocks it in Singapore, for the trade ([Kingspan](https://www.insulation.kingspan.com/sg/en/campaigns/xps)) | Phone and ask | No price seen | Ask Kingspan whether they sell a few boards. White "styrofoam" (EPS) is easier to find but crumbles when cut; XPS carves cleanly |
| Plywood (wedge, circle top, pedestal box) | Sungei Kadut or Defu merchants; the list and a phone script are in `pilot/hole8-step-by-step.md` B.1–B.2 | Mostly trade; phone first; many close Saturday afternoon and Sunday | 12 mm at about S$36–55 a sheet | They'll cut straight lines to size. 8 × 4 ft sheets don't fit in a car |
| Skateboard ramps | Mostly online in Singapore: Desertcart listed ramps at S$64–96, Shein at about S$174 ([Desertcart](https://www.desertcart.sg/products/307997502-gx-skate-trick-park-ramp.md), [Shein](https://m.shein.com/sg/Skateboard-Ramp-p-292564071.html)); Carousell for second-hand meet-ups | Not walk-in | | Wrong shape for golf: see 2.3 |
| Rubber kerb or threshold ramps | Hardware shops | Probably | Not checked | Check the angle (want ≤ 10°) and the width |
| 110 mm uPVC pipe offcut (cup sleeve), 111 mm hole saw | Hardware or plumbing shop | Yes | Estimate S$10–30 for the pipe, S$35–60 for the saw | |
| Filament | Carousell (Bambu refills), Lazada | Meet-up or delivery | About S$14–16 a kg (11 Dec) | |
| Life-size cut-out print | Any large-format print shop | Yes | Not checked | Only if you go the cut-out route |

**One trip could cover most of it:** Kallang Pudding (grass, edging) and a hardware shop nearby, with the plywood delivered by the merchant.

## 5. Answers log

| Date | Question | Answer | Decided? |
|---|---|---|---|
| 15 Dec | 1. The shot | Putt up a ramp onto an island with the statue on it. Water at floor level all round: too hard goes into the water and you restart; too soft rolls back | Team member's design, round 2 |
| 15 Dec | 4. "Life-sized" | "Playable, small enough to print, big enough for people to see and make its presence known, and fitting the room so all the holes fit at once" | Yes: a statue in proportion to the hole, not person-sized |
| 15 Dec | 3. Standing on it | No: "I don't think the structural integrity would support a person". Play it from outside the course with the putter | Yes, players stand outside (see 6.1 on why it must still survive a stray foot) |
| 15 Dec | 7. Size | Asked Claude for the measurements, given the room (section 6) | Claude's proposal; not decided |
| | 2, 5, 6, 8, 9, 10 | Not answered yet (5 is now 6.6 Q1; 6 is 6.6 Q3) | |

## 6. Round 2: the island version (15 Dec)

### 6.1 Claude's check: right, with two things to settle

**What's good:**
- It's a classic pace hole, and the theme explains the rule: everyone knows the statue stands on an island.
- Both failures are easy to read. Too soft and the ball rolls back to you; too hard and it's in the water.
- Water at floor level costs almost nothing: blue carpet or felt on the floor, inside a low outer rail.
- Standing outside keeps feet off the grass. It also means the island and ramp can be light (foam), and the hole packs flat.

**Partly right: "it wouldn't support a person".** A hollow print or thin shell wouldn't. But a blue foam slab with a thin plywood top, or a plywood box on battens, easily holds a person. Children will step on it whatever the rules say, so build it so nothing collapses or snaps under a foot. Design the play so nobody *needs* to step on it.

**Two things the idea doesn't settle yet:**
1. **Where the statue stands decides what "too hard" does.** If she's on the line of the putt, a too-hard ball hits her pedestal and bounces back, and the water only catches off-line shots. If she's off to one side, a too-hard ball rolls past the cup and off the island into the water, as you described. The drawing puts her to the side; your choice (6.6 Q1).
2. **Restarting costs time.** Every ball in the water is another putt from the tee. Use a simple rule (water = 1 penalty stroke, play again from the tee) and a stroke cap, so a group can't get stuck.

### 6.2 The measurements (drawing: `holes/hole-01-plan.png`)

| Part | Size | Why |
|---|---|---|
| Overall | **3.47 m long × 1.44 m wide** | About an average share of the room (6.4) |
| Lane (tee to ramp) | 0.60 m wide inside the rails; tee 0.30 m from the back rail; 1.20 m flat from the tee to the ramp | Narrow enough to reach the ball from beside the lane, wide enough to aim |
| Lane rails | 10 cm high | Higher than two ball diameters, so a bouncing ball stays in |
| Ramp | 0.75 m long, rising 10 cm (≈ 7.6°); side walls on both edges; it crosses the water like a bridge | Over 5°, so a weak putt rolls back rather than stopping on the slope; under 10°, so it doesn't launch |
| Island | ⌀ 1.00 m, top 10 cm above the floor, no rail round it (its edge is the shore) | 10 cm is enough to sink the cup sleeve; the 1 m sets how hard the shot is (6.3) |
| Cup | ⌀ 108 mm in the island's centre; 64 mm sleeve, soft bottom | As earlier work (doc 13 §5.3) |
| Water | A ring 20 cm wide at floor level, blue | Wide enough to read as water and catch a ball; narrow enough to reach across |
| Outer rail | 10 cm high round the water; soft plastic lawn edging is fine here | A dead bounce is what you want in the water: the ball stays in rather than hopping back onto the island |
| Pedestal | ≈ 19 cm square × 27 cm, at the back-left of the island, off the putting line | The real pedestal is 0.59 × the statue's height (NPS: 89 ft against 151 ft) |
| Statue | 45 cm figure (3D print) | Torch tip ≈ 0.82 m above the floor; about 13–17 h on a fast printer (estimate) |

### 6.3 How hard is the shot?

Using doc 14's carpet drag:
- To just reach the island, the ball needs about **1.5 m/s at the foot of the ramp**. To stay on the island it must be under about **1.9 m/s**.
- From the tee, that's the same hit as a flat putt of **about 3.1 m to get up, and no more than about 4.1 m**. In words: stop a 3–4 m putt inside a 1 m window.
- That's a fair medium hole. A bigger island makes it easier, a smaller one harder.
- On short grass the ball slows faster, but the window stays about the island's width.
- A ball rolling over the cup slowly enough drops in, so some slightly-too-hard putts are saved by the cup. That's normal and fine.

**Reach.** Standing outside, the farthest a ball can sit from the outer rail is about **0.7 m** (at the cup). An adult can lean and putt that; a small child will struggle. If that matters, shrink the island to 0.8 m (reach ≈ 0.6 m, and a slightly harder shot) or let a parent tap it in.

### 6.4 Does it fit the room?

The room: `floorplan/yard/yard-plan.png`.
- **Measured:** the main room is 15 m across, the HeartTots Room 4.5 m wide.
- **Estimated:** both are ≈ 14 m deep.
- **Floor for golf:** ≈ 150–170 m² after the stage, the media area, clear paths to every door and a strip in front of the stage, if nothing else shares these rooms.
- **That's ≈ 19–21 m² a hole for 8 holes, or ≈ 15–17 m² for 10**, including the floor players stand on.
- **Hole 1's share:** it needs about 3.5 × 1.5 m plus somewhere to stand on each side. That's about 11 m² if it shares walkways with its neighbours, or about 19 m² with a 1 m ring of its own. Either way it's within its share.

### 6.5 The statue: pick a size

Pedestal in proportion; island 10 cm high. Print times are Claude's estimates; slice the real model to check.

| Figure | Pedestal | Torch tip above the floor | Fast printer | Older printer | Fits on a ⌀ 1 m island off the line? |
|---|---|---|---|---|---|
| 30 cm | ≈ 13 cm sq × 18 cm | ≈ 0.58 m | ≈ 6–8 h | ≈ 15–23 h | Easily |
| **45 cm (drawn)** | **≈ 19 cm sq × 27 cm** | **≈ 0.82 m** | **≈ 13–17 h** | **≈ 34–51 h** | **Yes** |
| 60 cm | ≈ 25 cm sq × 35 cm | ≈ 1.05 m | ≈ 23–30 h | ≈ 60–90 h | Only just: the pedestal sits at the island's edge |

For more presence without more printing: an LED in the torch, a spotlight on her, or a taller painted pedestal (which costs no printer time).

### 6.6 Round 2 questions

1. **Statue off the line (too hard = water) or on the line (her pedestal is a backstop, and the water only catches off-line shots)?**
2. **Is a torch at about 0.8 m enough presence, or do you want the 60 cm statue (about 1.05 m)?**
3. **Which 3D printer is it, and what's its bed size?** This decides whether 45 or 60 cm is realistic and how many pieces she's printed in.
4. **The water rule:** 1 penalty stroke and back to the tee? Or drop the ball at the foot of the ramp, which is quicker?
5. **The ramp: are you happy to make it as a wedge** (plywood, or blue foam with a thin plywood top) rather than buy a skateboard ramp?
6. **What's the water made of?** Blue carpet or felt on the floor is cheapest. Any preference?

## Sources

- Statue dimensions: [NPS, Statue Statistics](https://home.nps.gov/stli/learn/historyculture/statue-statistics.htm) (statue 151 ft 1 in, pedestal 89 ft, foundation 65 ft, 305 ft 1 in in all)
- Garden Group (Singapore): [contact and hours](https://www.gardensingapore.com/pages/contact-us), [8 mm grass](https://www.gardensingapore.com/collections/artificial-grass-turf/products/artificial-grass-carpet-8mm-best-carpet-for-event-decorations-and-display), [15 mm grass](https://www.gardensingapore.com/collections/artificial-grass-turf/products/151-artificial-grass-sunturf-ecoturf-15mm-per-square-meter), [lawn edging](https://www.gardensingapore.com/collections/lawn-edging/products/lawn-edging-l-shape-garden-edge-10m-l-x-5cm-height-black)
- XPS: [eezee.sg SY blue XPS](https://eezee.sg/product/sy-extruded-polystyrene-foam-insulation-blue-0f0e888ac5), [Kingspan XPS Singapore](https://www.insulation.kingspan.com/sg/en/campaigns/xps)
- Skate ramps: [Desertcart GX ramp](https://www.desertcart.sg/products/307997502-gx-skate-trick-park-ramp.md), [Shein](https://m.shein.com/sg/Skateboard-Ramp-p-292564071.html)
- Ramp physics: a rolling ball needs v ≥ √(10gh/7) to climb h, plus drag; carpet drag 0.6 m/s² from doc 14; 1.0 m/s² for grass is an assumption to measure.
- Print times: Claude's estimate (statue surface ≈ 1.2 × height², 1.3 mm shell, PLA). Slice the real model to check.
