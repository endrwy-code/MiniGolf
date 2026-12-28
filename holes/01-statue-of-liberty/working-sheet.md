# Hole 1: Statue of Liberty (working sheet)

Started 15 Dec. This is a working sheet: the team's idea, the facts that fill its gaps, the questions to settle, and the answers as they come. Nothing here is decided until the answers log says so.

Picture: `reference/team-deck-2026-12-15/04-hole-1-liberty.jpg`. Deck summary: `docs/team-deck.md`.

**Where it stands (16 Dec): settled.** The team member signed it off: "okay great hole 1 settled".
- **The design:** **version 2** in section 7, updated with the round 4 answers and the ramp fix. Section 8 explains the changes, and section 7 wins over section 6 where they differ.
- **What's left is doing it:**
  - buy and cut the plywood (the call to Sing Mah Hup Kee);
  - print the statue (the handoff in `holes/01-statue-of-liberty/statue/`);
  - build it.
- **The stroke cap** is now a question for the whole course, not this hole.
- **The design (the team member's):** the statue stands in the middle of the island on a PVC pipe bumper, and the cup is 35 cm straight behind her (no hole-in-one). You play round her without falling into the water.
- **Water rule:** 1 penalty stroke, replay from where you just played.
- **Build:** the island is a hollow plywood box 10 cm high. The ramp stands on the floor, so there's no step where it meets the lane.
- **Size:** 359 × 164 cm overall (367 since 18 Dec's octagon island). Plywood: two 12 mm sheets and one 3.6 mm sheet, S$59.23 at Sing Mah Hup Kee's prices. The team member is phoning them.
- **The statue (decided 15 Dec): The Kracken's model at 60 cm** ("the cleaner one"). It's printed on the team's Bambu Lab H2C in three pieces, and the torch is about 80 cm above the floor. The print files and a handoff for whoever prints it are in `holes/01-statue-of-liberty/statue/` (section 8.7).
- **Drawings:** `holes/01-statue-of-liberty/plan.png`, the same views with measurements only (`holes/01-statue-of-liberty/plan-simple.png`), and the cutting diagram `for-the-carpenter/hole-01-cutting.png`. All are in cm and made by `tools/make_yard_sheets.py`; the statue is drawn from the chosen model's outline.
- **Still useful to hear back:** whether Sing Mah Hup Kee cut to the list, the hotend (0.6 or 0.4 mm), and the sliced time and grams for the statue (8.5, 8.7).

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

Filament is about S$14–16 a kg as Bambu refills on Carousell (11 Dec; `archive/pilot/hole8-step-by-step.md` B.1), so cost isn't the problem; time is.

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
- **Below about 5°, a slow ball can stop on the slope.** In our 3D model a 3° carpet crest held a stopped ball (`docs/design-rules.md`). The hole's main feature, a miss rolling back to you, only works if the slope is steep enough.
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
| Plywood (wedge, circle top, pedestal box) | Sungei Kadut or Defu merchants; the list and a phone script are in `archive/pilot/hole8-step-by-step.md` B.1–B.2 | Mostly trade; phone first; many close Saturday afternoon and Sunday | 12 mm at about S$36–55 a sheet | They'll cut straight lines to size. 8 × 4 ft sheets don't fit in a car |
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
| 15 Dec | 6.6 Q1, where the statue goes | In the middle of the island, with the cup behind her: several shots round her, with the water in play on every one | Team member's design (version 2) |
| 15 Dec | The platform | Doesn't need to be solid, only stable enough not to shake; maybe curtains round the side to hide the gaps | Partly: hollow, yes; curtains, no (7.1) |
| 15 Dec | The pedestal | "I don't think we need it" | Partly: no tall pedestal, but a low solid bumper (7.1) |
| 15 Dec | Plywood | Asked for sheets, thicknesses, quantities and price, in cm, from Sing Mah Hup Kee's price list | Answered in 7.3–7.4 |
| 15 Dec | 7.6 Q1, hole-in-one | "Nah" | Yes: the cup stays 35 cm straight behind her |
| 15 Dec | 7.6 Q2, water rule | "One stroke penalty and back to where it was" | Yes: +1 stroke, replay from where you just played (8.1). Stroke cap not answered |
| 15 Dec | 7.6 Q3, printer | Bambu Lab H2C; asked Claude to look up its specs | Printer known (8.3, `docs/printer-h2c.md`); statue size not chosen |
| 15 Dec | 7.6 Q4, bumper | "I think the PVC pipes would work well" | Yes: 10 cm of 160 mm PVC pipe |
| 15 Dec | 7.6 Q5, island height | It should be low, since nobody stands on it, so it's easy to hit and feels close to ground height | Yes: it stays at 10 cm (8.1); no curtains |
| 15 Dec | 7.6 Q6, the shop | The team member will phone Sing Mah Hup Kee | In hand |
| 15 Dec | Ramp: make or buy | Make it from plywood | Yes |
| 15 Dec | Water material | Blue felt or carpet on the floor | Yes |
| 15 Dec | Bicycle wheel | "Ignore" | Not on this hole |
| 15 Dec | Blue foam | Dropped | Yes: the island is plywood |
| 15 Dec | Hole 1's budget; who builds, when, where, tools | "We are going to figure that out" | The team's to work out |
| 15 Dec | The ramp fix (8.2) | "Fix it with that fix" | Yes: the ramp stands on the floor |
| 15 Dec | 8.5 Q3, the model | Downloaded No. 1 (The Kracken, STL), No. 2 (the bronze scan, USDZ) and a third file of unknown source | Print files made for No. 1 and No. 2 at 45 and 60 cm (8.7); model and size not chosen |
| 15 Dec | 8.7 Q1, model and size | "I think we do the cleaner one at 60cm" | Yes: The Kracken's model at 60 cm (Claude's reading of "cleaner"; say if it's the bronze). Handoff written for the printer (8.7) |
| 16 Dec | The hole as a whole | "okay great hole 1 settled" | Yes: version 2 (sections 7–8) is the design. The stroke cap moves to the course-wide questions |
| 22 Dec | The statue's print files | "Our previous model … was too detailed or there is too many bumps and … needs to be smoothed out" (from the team member printing it) | **Right, and smoothed.** Part of the bumpiness came from Claude's own tool (`statue/README.md`). Same height, plinth and screw holes; ≈ 18 h instead of ≈ 24 h (test slice). Replace the old files |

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

### 6.2 The measurements (drawing: `holes/01-statue-of-liberty/plan.png`)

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

The room: `venue/yard-plan.png`.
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

## 7. Round 3: version 2, statue in the middle, hollow island (15 Dec)

Drawing: `holes/01-statue-of-liberty/plan.png`. Cutting diagram: `for-the-carpenter/hole-01-cutting.png`. All sizes in cm.

### 7.1 Claude's check of the three ideas

**1. A hollow platform that only has to stand steady: partly right.**
- **Right:** nobody stands on it, so it needn't be solid. A 12 mm top on four ribs 30 cm apart is plenty. That's roughly a sheet of plywood less than a solid box.
- **Missed: it has to stay flat, not just steady.** A top that sags where a slow ball stops makes the ball drift. With ribs 30 cm apart, a 12 mm top bends less than 1 mm under a hand, and survives a child's foot.
- **Missed: balls mustn't get underneath.** A curtain on a 10 cm-high island is really a 10 cm skirt, and a ball that drops into the water can push under it into the hollow, where nobody can reach it. A band of 3.6 mm plywood round the edge is safer and costs less: it uses about 15% of an S$11.75 sheet. Wrap felt or paint over it for the look.
- **Missed: height.** Curtains suit a taller platform, but a taller island needs a much harder putt (a 30 cm climb takes about twice the hit). Keep it at 10 cm.
- **Add:** rubber or EVA pads under the ribs, so it doesn't slide on the floor.

**2. Statue in the middle, cup behind her: right, and it's a better hole.**
- **Good:** it adds a real choice. Play safe up the middle (the statue stops a too-hard putt) and use an extra shot to go round, or aim to one side of the ramp to set up the angle and risk the water. The water now matters on every shot, and the statue sits where she reads best, in the centre.
- **Missed: the first putt changes.** A too-hard first putt no longer goes into the water: it hits the statue and comes back, maybe down the ramp. That's fine, but the rule is now "the water catches anything off line or too firm round the island".
- **Missed: it needs room.** The island goes from 100 to 120 cm across, so there's space to go round her. The hole is now 359 × 164 cm, still within its share of the room (6.4).
- **Missed: time.** Par is about 3, so four players take perhaps 4 minutes, more with water. Sending players back to the tee every time is too slow. Use "1 penalty stroke, replay from where it went in" and a stroke cap.
- **Missed: no hole-in-one.** With the cup straight behind her, an ace is impossible. Offsetting the cup 10–15 cm to one side would make a brave line possible (7.6 Q1).

**3. No pedestal: partly right.**
- **Right:** a tall granite pedestal isn't needed.
- **Missed: she still needs a low, solid base.** She's in the middle now, so the ball will hit her feet every few shots. A printed hem cracks and bounces unpredictably, and the base is also what you screw down.
- **So:** a round bumper about 15 cm across and 10 cm high, from a 160 mm PVC pipe offcut or eight stacked 15 × 15 cm plywood squares. Without the pedestal the torch is at about 65 cm for a 45 cm statue (knee to thigh height), or about 80 cm for a 60 cm statue.

### 7.2 The measurements (cm)

| Part | Size |
|---|---|
| Overall | 359 long × 164 wide (367 since 18 Dec) |
| Lane | 60 wide inside the rails. Tee 30 from the back rail, then 120 flat to the ramp. Rails 10 above the base |
| Ramp | 75 long, standing on the floor (no base under it). Its surface starts level with the lane base it butts against and rises 8.8 to the island top (≈ 6.7°). Walls 10 above the ramp surface (11.2 tall at the foot, 20 at the island) |
| Island | ⌀ 120 circle with a straight 60 cm edge where the ramp meets it. Top 10 above the floor (12 mm top on 8.8 cm ribs). Hollow |
| Statue | In the centre, on a bumper of 160 mm PVC pipe, 10 high; a 60 cm print of The Kracken's model (decided 15 Dec); torch ≈ 80 above the floor |
| Cup | ⌀ 10.8, centre 35 straight behind the statue's centre (≈ 20 from the cup's edge to the back edge); sleeve 6.4 deep. No hole-in-one (decided) |
| Water | A ring 20 wide at floor level; outer rail 10 high (lawn edging) |
| Reach from outside | At most ≈ 70 (a ball beside the statue) |

### 7.3 Plywood: what to buy

**Three 4 × 8 ft sheets (122 × 244 cm):**
- Two of 12 mm (L.T, E0) at S$23.74 each.
- One of 3.6 mm (L.T, E0) at S$11.75.
- **Total S$59.23 including GST,** at Sing Mah Hup Kee's prices (the team member's screenshot, 15 Dec).
- About 55% of the second 12 mm sheet (a 94 × 62 piece and a 244 × 39 strip) and about 85% of the 3.6 mm sheet are left over for the next holes. Hole 1 itself uses about S$36 of plywood (round 4, after the ramp fix).

**Why these thicknesses:**
- **12 mm for everything structural:** the island top, ribs, ramp, bases and rails. It holds screws in its edge (pre-drilled), stays flat over 30 cm, and S$5 more than 9 mm isn't worth a second thickness to manage.
- **3.6 mm only for the band round the island,** because it has to bend round a 60 cm radius.
- 5 mm and 9 mm aren't needed, and nor is 18 mm.

**The cut list (updated in round 4 for the ramp fix, 8.2):**

| Sheet | Part | Size (cm) | Qty | Notes |
|---|---|---|---|---|
| A, 12 mm | A1 island top | 122 × 122, then a ⌀ 120 circle with a straight 60 cm edge | 1 | The shop cuts the square; the circle is cut at home (string compass and jigsaw) |
| A | A2, A3 island ribs | 110 × 8.8 | 2 | Run along the hole, 15 either side of the centre |
| A | A4, A5 island ribs | 79 × 8.8 | 2 | 45 either side of the centre |
| A | A6 block | 28.8 × 8.8 | 1 | Between the two middle ribs, under the statue |
| A | A7 ramp top | 76 × 60 | 1 | Trim to fit. Its lower end rests on the floor and butts against the lane base, so the two surfaces meet level |
| A | A8 ramp walls | 75 × 31.2, cut on the diagonal | 2 | Two trapezoids, 75 long, 11.2 tall at the foot and 20 at the island; they stand on the floor |
| A | A9, A10 ramp ribs | 75 × 8.8, each cut on the diagonal | 3 (+1 spare) | Right triangles; they stand on the floor |
| B, 12 mm | B1 lane base | 150 × 62.4 | 1 | The ramp butts against its end. (Round 3's B2 ramp base is gone) |
| B | B3, B4 side rails | 148.8 × 10 | 2 | On top of the base, screwed from below |
| B | B5 back rail | 62.4 × 10 | 1 | Across the end |
| C, 3.6 mm | C1–C3 island band | 122 × 10, cut across the sheet | 3 | 314 cm needed round the island (not along the straight edge) |
| Spare (A) | Bumper discs | 2 discs, cut to fit inside the PVC pipe (≈ 15) | 2 | One screwed to the island over the block, one on top for the statue |

**At the shop:**
- **Ask them to make the straight cuts** (the 122 × 122 square, the 8.8 and 10 cm strips, the lane base 150 × 62.4, the ramp top 76 × 60, the 75 × 31.2 piece for the walls, and the 3.6 mm band strips; the 7.6 cm strips of round 3 are gone since the ramp fix). It's faster and straighter than doing it ourselves, and the pieces then fit in a car.
- **The biggest piece is the 122 × 122 square.** Measure the car boot's opening before going, because a stiff board won't go through a gap smaller than itself.
- **Sight along each sheet's edge before buying.** Cheap light plywood can be warped, and a warped island top makes the ball drift.
- **Where:**
  - **Sing Mah Hup Kee:** 1078 Eunos Avenue 6, #01-170, Eunos Industrial Estate, S409634, tel 6747 7538 ([directory listing](https://recordowl.com/company/sing-mah-hup-kee-trading-co-pte-ltd)). It isn't confirmed that they cut to size, so phone first.
  - **Chip Seng Timber:** 1049 Eunos Avenue 6, #01-136, in the same estate, is listed as offering wood cutting ([FunEmpire list](https://old.funempire.com/sg/blog/wood-cutting-service-singapore)). Use them if Sing Mah Hup Kee won't cut.

### 7.4 Everything else for hole 1 (estimates unless marked found)

| Item | Amount | S$ |
|---|---|---|
| Artificial grass (lane, ramp, island) | About 2 × 2.5 m from a 2 m-wide roll, so there's no join on the island | ≈ 35–70 (found S$13.90/m² for 15 mm; ask for the 8 mm in that size) |
| Blue felt or carpet for the water | ≈ 170 × 170 | ≈ 10–25 |
| Lawn edging 10 cm × 10 m (outer rail) | 1 roll (≈ 5.2 m used) | 39.90 (found) |
| 110 mm uPVC offcut (cup sleeve) | 10 cm | ≈ 10–30 |
| Statue bumper: 160 mm PVC pipe offcut (chosen) | 10 cm | ≈ 5–15 |
| Filament for the statue | ≈ 0.5–0.6 kg (45 cm) or ≈ 1 kg (60 cm) | ≈ 8–16 |
| 2 flat steel mending plates (lane-to-ramp join) | 2 | ≈ 2–5 |
| Screws, wood glue, EVA pads, sandpaper | Shared with other holes | ≈ 30–50 to start |
| **Hole 1 in all, with the plywood** | | **≈ S$190–260**, within its share of S$3–4k (about S$300–450 a hole) |

Tools to borrow: a jigsaw (for the circle), a drill-driver with a countersink bit, a 111 mm hole saw (cup), a sander (the ramp's feather edge), a staple gun (band, felt), clamps, a tape measure and a string for the compass.

### 7.5 How it goes together (short version)

1. Screw the four ribs and the block to the underside of the island top (pre-drill and countersink), ribs 30 cm apart.
2. Glue and staple the band round the edge, butting the three strips onto small blocks.
3. Stand the three ramp ribs on the floor, screw the walls to the outer two, and fix the ramp top. Butt the ramp against the lane base so the top surfaces meet, and screw a mending plate across the outside of each rail-to-wall join.
4. Screw the rails onto the lane base from below.
5. Cut the cup hole 35 cm behind the centre. Screw one bumper disc over the block at the centre, slip the pipe over it and screw through the pipe wall, then fit the top disc the same way.
6. Glue on the grass, running one piece over the ramp's foot and up the ramp.
7. Lay the water ring and the edging round it.

The full step-by-step comes once the design is frozen.

### 7.6 Round 3 questions (answered 15 Dec: see the answers log and section 8)

1. **Should a hole-in-one be possible?** With the cup straight behind her there's no ace; offset it 10–15 cm to one side and a brave line exists.
2. **The water rule:** 1 penalty stroke and replay from where it went in (quick), or back to the ramp's foot? And a stroke cap of 5?
3. **Statue size, now there's no pedestal:** 45 cm (torch ≈ 65 cm off the floor) or 60 cm (≈ 80 cm)? And which printer is it? (Still the one unanswered question that decides the statue.)
4. **The bumper:** a PVC pipe offcut (round, and the quickest) or stacked plywood squares (square)? Round bounces balls off at an angle; square gives straight rebounds.
5. **Did you picture the island taller than 10 cm** when you thought of curtains? If so, tell me how tall, and I'll check the ramp.
6. **The shop:** will you phone Sing Mah Hup Kee to ask whether they'll cut to the list, or go straight to Chip Seng?

## 8. Round 4: the answers, the ramp fix and the printer (15 Dec)

Sections 7.2–7.5 now include these changes; this section says why.

### 8.1 Claude's check of the answers

**No hole-in-one (Q1): fine.** The cup stays 35 cm straight behind her. Every player needs at least two shots, so the hole is about pace and the water, not luck. Par stays 3.

**"One stroke penalty and back to where it was" (Q2): right, and better than Claude's suggestion.**
- **How Claude reads it:** add 1 stroke and replay from where you just hit the ball, as in real golf. Check that's what you meant.
- **Good:** nobody has to judge where a ball crossed the shore, so there's nothing to argue about. The player also retakes the same shot, which is the point of a pace hole.
- **Missed:** a first putt that goes in the water goes back to the tee. That's fine: it's the same 3–4 m putt.
- **Still open: the stroke cap.** Every splash now costs a stroke, so a player who keeps going in could take 10 shots and hold up the queue. A cap (5, then pick up) fixes that. It's a course-wide choice (8.5 Q4).

**The PVC pipe bumper (Q4): right.**
- **What to buy:** 10 cm of 160 mm PVC pipe (160 mm outside). Shops may call it 150 mm or 6-inch, so measure it. Ask the shop that sells the 110 mm cup sleeve for an offcut of each.
- **How it plays:** round, so a ball glances off at an angle that depends on where it hits. That adds a little skill and is fine.
- **Fixing:** two 12 mm plywood discs cut to fit inside the pipe, from the spare on sheet A. Screw one to the island top over the block (A6) and put one at the top for the statue to screw onto. Fix each with three screws through the pipe wall.

**Keep the island low (Q5): right, and it's already low.**
- **It's 10 cm now:** about ankle height, or two and a half balls. The ball sits 10 cm above your feet, so putting it feels close to putting on the floor.
- **Lower gains little:**
  - The cup sleeve needs about 6.4 cm under the surface, so about 7 cm is the least possible.
  - At 7 cm the ramp would drop under 5°, where a weak putt can stop on it, unless the ramp is shortened.
- **10 cm also gives the water a real edge.** A ball drops off the shore and stays in.
- **So:** it stays at 10 cm, with the 3.6 mm band and no curtains.

**The rest:** the ramp is made from plywood; the water is blue felt or carpet; no bicycle wheel or blue foam on this hole; the team works out hole 1's budget and who builds.

### 8.2 The ramp fix

**The problem (Claude's error in round 3):**
- The sloping ramp board (A7) sat on a base board (B2), so its surface started 12 mm above the lane.
- A golf ball is 4.3 cm across, so 12 mm is over half its radius, and the ball would hit it like a kerb.
- "Sand it to a feather" meant taking a 15–20 cm wedge off 12 mm plywood down to nothing. That leaves an edge that splinters and peels.

**The fix (agreed 15 Dec):**
- **No base under the ramp.** B2 is gone. The ramp's ribs and the lower end of its top stand on the floor, so the top's surface starts 1.2 cm up, level with the lane base it butts against. One piece of grass runs over the join.
- **Ribs:** right triangles 75 × 8.8 (were 7.6), cut from the same 8.8 cm strip as the island ribs.
- **Walls:** they stand on the floor, 11.2 tall at the foot (level with the tops of the lane rails) and 20 at the island (still 10 above the ramp surface). Both come from one 75 × 31.2 piece cut on the diagonal.
- **Keeping lane and ramp in line:** a flat steel mending plate screwed across the outside of each rail-to-wall join.
- **The same:** the ramp still rises 8.8 cm over 75 cm (≈ 6.7°), and nothing else on the hole changes.
- **Saved:** one 75 × 62.4 piece of 12 mm plywood. Sheet B now has about 55% spare.

### 8.3 The statue on the Bambu Lab H2C

The printer's facts, and what they mean for the whole course: `docs/printer-h2c.md`. For the statue:
- **It prints pieces up to about 30 × 32 × 32 cm.** Bambu's spec sheet gives 305 × 320 × 325 mm with one nozzle (`reference/printer/bambu-h2c-spec-sheet.pdf`).
- **So both sizes print in two pieces,** joined with a printed peg and glue.
- **Width isn't a problem.** On the real statue, heel to top of head is 74% of the height (111 ft 1 in of 151 ft 1 in) and the waist is 23% (35 ft), per NPS.

| | 45 cm | 60 cm |
|---|---|---|
| Pieces | 2 plus the flame (in the actual files the cut is ≈ 13.5 cm up, about the knees) | 2 plus the flame (cut ≈ 26 cm up, just below the hips) |
| Waist width | ≈ 10 cm | ≈ 14 cm |
| Torch tip above the floor (on the 10 cm bumper and 10 cm island) | ≈ 65 cm (knee to thigh) | ≈ 80 cm (thigh to hip) |
| Filament (2 walls, light infill, supports) | ≈ 0.5–0.6 kg | ≈ 1 kg |
| Print time with the 0.6 mm hotend | ≈ 8–14 h | ≈ 16–26 h |
| Print time with the 0.4 mm hotend | ≈ 12–21 h | ≈ 24–39 h |

**About the print times:**
- The actual files (8.7) come out at ≈ 7–14 h for 45 cm and ≈ 15–29 h for 60 cm on the 0.6 mm hotend, depending on the model.
- They're Claude's estimates: surface ≈ 1.2 × height², 1.3 mm walls, lightning infill and about 25% extra for supports.
- They assume an average flow of 9–15 mm³/s with the 0.6 mm hotend and 6–10 with the 0.4. That's well under Bambu's rated 30 and 25 mm³/s, because a figure is mostly short, curved moves.
- For the real number, load the model in Bambu Studio at both sizes. That takes two minutes.

**Practical points:**
- **Print the flame as its own small piece,** in yellow or orange. The statue is then one green filament, with no painting and no multi-colour print. (The flame comes out 2–3 cm across, too small for an LED inside.)
- **The 0.6 mm hotend is faster and tougher.** The face comes out a little softer, but nobody sees that from 1–3 m away. A reseller's box list includes one 0.6 mm hotend with the AMS combo; check your box.
- **Fixing her down:** screw her base onto the bumper's top disc. The files have three pilot holes under her base, and each folder has a full-size drilling template for the disc (8.7).

**Claude's recommendation (not decided):** 60 cm with the 0.6 mm hotend, if the other holes don't need the printer much this week.
- **Why:** she's half the island's width, so she's in proportion, she photographs better, and she's two long overnight prints.
- **If the printer queue is tight:** 45 cm saves about half a day to a day of printing.

### 8.4 Hole 1 now: what's settled

- **The design:** the statue in the middle on a 10 cm PVC pipe bumper, and the cup 35 cm straight behind her (no ace). The water is a floor-level ring round a hollow island 10 cm high and 120 cm across, and the ramp stands on the floor. 359 × 164 cm overall.
- **Play:** players stand outside the hole. A ball in the water costs 1 stroke, and you replay from where you just played.
- **Materials:** plywood (two 12 mm sheets and one 3.6 mm sheet, S$59.23) and blue felt or carpet for the water. No blue foam, no curtains and no bicycle wheel.
- **The statue:** printed on the team's Bambu H2C in two pieces. The size is still open.

### 8.5 Round 4 questions

1. **The statue: 45 or 60 cm?** Answered 15 Dec: 60 cm, The Kracken's model (8.7).
2. **Do you have a 0.6 mm hotend for the H2C?** And is yours the AMS combo or the Laser Full Combo? With the laser, signs could be cut on it too.
3. **The model:** done. The team member downloaded both, and the print files are ready (8.7).
4. **Stroke cap:** 5 shots, then pick up? This is course-wide, and it matters more now that every splash costs a stroke.
5. **After you phone Sing Mah Hup Kee:** do they cut to the list, and when can you collect? If they won't cut, try Chip Seng Timber in the same estate (7.3).

### 8.6 The statue model: download and resize one (Claude's recommendation, 15 Dec)

The team member asked whether to make their own model in Blender or resize one found online.
- **Resize one.**
  - A recognisable figure (face, robe folds, hand, crown) is the hardest kind of 3D modelling. It's sculpting, an artist's skill that takes weeks to learn.
  - In 16 days a beginner's statue would look low quality; a downloaded one won't.
- **Free models exist** (web search, 15 Dec):
  - MakerWorld lists several: a "high detail" one, and stylised and low-poly ones.
  - CGTrader lists a free low-poly one.
  - None found so far is a scan of the real statue.
  - Not checked yet: each one's licence, whether it has a pedestal, and how thick the raised arm is.
- **The rest is done in Bambu Studio, with no Blender:**
  - Scale her to 45 or 60 cm and cut off any pedestal (she stands on the PVC pipe).
  - Cut her at the waist with connectors. Bambu's cut tool offers plug, dowel and snap.
  - Cut the flame off as its own piece, and add a screw hole in the base.
  - Slice for the real print time and grams.
- **A known bug:** a forum report (Bambu Studio 2.9.1.70) says the connectors didn't appear when the model was taller than the printer. If that happens, cut without connectors and glue a short wooden dowel into holes drilled in both halves.
- **Licence:** "free" often means personal use only, and the event charges entry. Pick a model whose licence allows this use (for example CC BY, with a small credit by the hole), or message the designer and ask.
- **When to make your own:** simple geometric parts, such as an adapter onto the PVC pipe, signs or letters. Use Tinkercad, or Bambu Studio's own shapes and text tool, or Claude can generate them as STL files.
- **Blender** is only needed to repair or change a downloaded mesh. Its 3D-Print Toolbox add-on checks that a model is printable.

**The shortlist (web search, 15 Dec; check each page's licence line before downloading):**

| # | Model | Licence | Look | Notes |
|---|---|---|---|---|
| 1 | ["The Statue of Liberty" by The Kracken](https://www.printables.com/model/31771-the-statue-of-liberty) (Printables) | **CC BY 4.0, commercial use allowed** (confirmed on its page, 15 Dec) | Full figure; the robe is a little low-poly | 23.5 cm as designed, on a 7 cm square base. **Claude's first choice:** the licence allows our use with a credit |
| 2 | ["Statue of Liberty Bronze Model" by jerryfisher](https://sketchfab.com/3d-models/statue-of-liberty-bronze-model-5b9aa58d51624f01b9009b52379bf18a) (Sketchfab) | **CC BY** (4.0 on its [Zenodo copy](https://zenodo.org/records/10296738)) | A photogrammetry scan of a 19th-century bronze statuette: real sculpted detail | Scans often need repair (holes, a rough base); Claude can do that. A Sketchfab account is needed to download |
| 3 | ["Statue of Liberty - High Res" by Printer Go Brrr](https://www.printables.com/model/1073443-statue-of-liberty-high-res) (Printables) | **Unclear:** one summary says CC BY-NC-SA (no commercial use) | No. 1 with a smoothed robe | Use only if the page says commercial use is fine, or the designer agrees |
| 4 | ["Statue of Liberty Multipart print" by wolffman](https://www.printables.com/model/516159-statue-of-liberty-multipart-print) (Printables) | Check (a remix of No. 1) | Already split into parts | Worth a look for how it splits |
| 5 | ["The Statue of Liberty - High Detail Monument"](https://makerworld.com/models/1868396) (MakerWorld) | Not confirmed; MakerWorld's own licences are often personal-use only | Detailed | Opens straight in Bambu Studio |

**Ruled out:** [Scan the World's statue](https://www.myminifactory.com/object/3d-print-statue-of-liberty-in-manhatten-new-york-2077) and a Thangs model are both CC BY-NC-SA (non-commercial). The event charges entry, so avoid non-commercial licences unless the designer agrees.

**What Claude does once the files are here** (the team member downloads them, accepting the licence, and attaches them to the chat):
- **Size and split:** scale to 45 and 60 cm; take off any pedestal; split each into pieces that fit 30 × 32 × 32 cm, with dowel holes.
- **Extra pieces:** cut the flame off as its own piece; add a flat base with screw holes for the bumper's top disc.
- **Checks:** that the mesh is watertight, how thick the raised arm and the torch are at each size, and the grams and print time for each.
- **Output:** ready-to-open files plus preview pictures, with a credit file for the designer.
- **Tools:** a few Python libraries, pinned in `tools/requirements-3d.txt`, run by `tools/make_statue.py`. No Blender or skill is needed. **Done 15 Dec: see 8.7.**

### 8.7 The print files (15 Dec)

The team member downloaded No. 1 (The Kracken's model, as an STL) and No. 2 (the bronze scan, as a USDZ), plus a third file. Claude made print files for both models at both sizes, in `holes/01-statue-of-liberty/statue/`. Its README covers how to print, assemble and fix her down, and the credit for the sign.

**Claude's check of the downloads:**
- **The Kracken: right for our use.**
  - The STL in the zip and the loose STL are the same file.
  - The model page the team member saved says CC BY 4.0, commercial use allowed.
  - It's 23.5 cm tall on a stepped pedestal. Her plinth is the pedestal's top tier; the rest is cut off, because she stands on the PVC pipe.
- **The bronze scan: usable, after a rebuild.**
  - It has 391,000 triangles in 5 parts, with about 40,000 open edges where the parts meet. That's normal for a scan, and Claude rebuilt it as one closed solid.
  - Its licence is CC BY per a web search. **Check:** did the Sketchfab page say "CC Attribution" when you downloaded it?
- **The third file ("Statue of Liberty reworked with base", a 3MF): not used yet.**
  - It's The Kracken's figure, smoothed, on its pedestal, saved in Bambu Studio in Nov 2024.
  - The file names no designer and no licence. Where did it come from?

**What came out (estimates; slice for the real numbers):**

| | 45 cm | 60 cm |
|---|---|---|
| Bronze scan | 3 pieces, ≈ 570 g, ≈ 8–14 h | 3 pieces, ≈ 1.2 kg, ≈ 18–29 h |
| The Kracken | 3 pieces, ≈ 480 g, ≈ 7–12 h | 3 pieces, ≈ 980 g, ≈ 15–25 h |

Times are on the 0.6 mm hotend; allow about 1.5 times as long on the 0.4. The pieces are the bottom, the top and the flame, plus a small plate of pins.

**Checks the script makes, all passed:**
- **Every piece is one closed solid and fits the H2C.** The tallest piece is 315 mm, against the printer's 325.
- **Nothing is thinner than 3 mm.** The crown spikes were thickened to 3.2 mm.
- **The two dowels** sit in the thickest part of the body at the cut, at least 6 mm in from the surface.
- **The three screw holes** are at least 6 mm in from the edge of her base.

**Fixed along the way:**
- A dowel had landed in the tablet.
- The screw circle was too near the base's edge.
- The crown spikes were 2–3 mm thick.
- The pins printed standing up, so they could snap along a layer, and they sat on top of each other in the file.

**On the bumper:**
- **The bronze's base is square:** 119 mm at 45 cm and 158 mm at 60 cm.
- **On the 160 mm pipe, the corners stick out:** by a few mm at 45 cm and by about 3 cm at 60 cm.
- **That's fine:** it's 10 cm up, and the ball touches the pipe 2 cm up.

**Claude's recommendation (not decided):** the bronze at 60 cm, if the printer has about a day and a half free this week. Otherwise the bronze at 45 cm.
- The bronze looks better: it's sculpted detail, not modelling.
- Both licences allow our use with a credit at the hole.

**Decided (15 Dec, the team member): "I think we do the cleaner one at 60cm".**
- **Claude reads "cleaner" as The Kracken's model:** crisper edges and a clean square plinth, with none of the scan's speckle. Say if you meant the bronze.
- **It suits us anyway:** its licence is confirmed on the page you saved, so questions 3 and 4 below no longer hold anything up.
- **Her plinth:** about 15 cm square with cut corners, so on the 160 mm pipe the corners stick out a little.
- **For whoever prints her:** `holes/01-statue-of-liberty/statue/HANDOFF-printing-kracken-60cm.md`. It gives the files, the Bambu Studio settings, what to send back, how to put her together and the credit. It's written so their Claude can pick it up.

**Round 4 statue questions:**
1. **Bronze or The Kracken, and 45 or 60 cm?** Answered 15 Dec: "the cleaner one at 60 cm", The Kracken's (see below).
2. **Slice the one you pick in Bambu Studio.** What time and grams does it give? That updates the course's printer budget.
3. **The third file:** where did "reworked with base" come from (site and designer)?
4. **The bronze's licence:** did its Sketchfab page say "CC Attribution"?
5. **Hotend:** is there a 0.6 mm one for the H2C (8.5 Q2)?

## Sources

- Statue dimensions: [NPS, Statue Statistics](https://home.nps.gov/stli/learn/historyculture/statue-statistics.htm) (statue 151 ft 1 in, pedestal 89 ft, foundation 65 ft, 305 ft 1 in in all)
- Garden Group (Singapore): [contact and hours](https://www.gardensingapore.com/pages/contact-us), [8 mm grass](https://www.gardensingapore.com/collections/artificial-grass-turf/products/artificial-grass-carpet-8mm-best-carpet-for-event-decorations-and-display), [15 mm grass](https://www.gardensingapore.com/collections/artificial-grass-turf/products/151-artificial-grass-sunturf-ecoturf-15mm-per-square-meter), [lawn edging](https://www.gardensingapore.com/collections/lawn-edging/products/lawn-edging-l-shape-garden-edge-10m-l-x-5cm-height-black)
- XPS: [eezee.sg SY blue XPS](https://eezee.sg/product/sy-extruded-polystyrene-foam-insulation-blue-0f0e888ac5), [Kingspan XPS Singapore](https://www.insulation.kingspan.com/sg/en/campaigns/xps)
- Plywood: Sing Mah Hup Kee price list (team member's screenshot, 15 Dec); [Sing Mah Hup Kee listing](https://recordowl.com/company/sing-mah-hup-kee-trading-co-pte-ltd); [wood cutting services list](https://old.funempire.com/sg/blog/wood-cutting-service-singapore)
- Skate ramps: [Desertcart GX ramp](https://www.desertcart.sg/products/307997502-gx-skate-trick-park-ramp.md), [Shein](https://m.shein.com/sg/Skateboard-Ramp-p-292564071.html)
- Ramp physics: a rolling ball needs v ≥ √(10gh/7) to climb h, plus drag; carpet drag 0.6 m/s² from doc 14; 1.0 m/s² for grass is an assumption to measure.
- Print times: Claude's estimate (statue surface ≈ 1.2 × height², 1.3 mm shell, PLA). Slice the real model to check.
- Statue proportions: [NPS, Statue Statistics](https://www.nps.gov/stli/historyculture/statue-statistics.htm) (heel to top of head 111 ft 1 in; waist 35 ft; right arm 42 ft)
- The printer: see the sources in `docs/printer-h2c.md`. Statue print times in 8.3 are Claude's estimates; slice the real model to check.
- Statue models (web search, 15 Dec; licences not yet checked): [MakerWorld, "The Statue of Liberty - High Detail Monument"](https://makerworld.com/models/1868396), [CGTrader, free low-poly Statue of Liberty](https://www.cgtrader.com/free-3d-print-models/art/sculpture/low-poly-statue-of-liberty-09e40fb2-0f48-4d48-b2e3-def18c053c87)
- Splitting: [Bambu Studio cut tool (wiki)](https://wiki.bambulab.com/en/software/bambu-studio/cut-tool); [forum bug report: connectors missing on oversized models](https://forum.bambulab.com/t/bug-cut-tool-fails-to-generate-connectors-on-oversized-models/263637)

## 22 Dec: the simple version (answers log)

**The team member:** carpenters can't take on last-minute work this complicated, so give them only the wooden shape, nailed together. No ribs or extra layers beyond what it needs to stand, no decorations or 3D prints; the cut-outs for them stay, and the team fits them. Hole 6 loses its pipes. One copy for the carpenter, one for the team.

**What Claude did here:** 15 pieces (was 23). The island sits on a plain frame, 86 square, with no skirt; the ramp rests on two rectangular supports. The statue, felt, grass and cup are the team's. Sizes: `tools/make_skeleton_model.py`. How the simplification was done is Claude's proposal.

## 23 Dec: higher, and a smaller cup hole (answers log)

**The team member, after agreeing it with the carpenter:** the cup hole is 10.8 (was 11.1), and this hole is 16.5 high (was 10): it feels more exciting.

**Claude's check (on paper):** over the same 75 run the ramp goes from 6.7° to 11.5°. The softest putt that gets up rises from 1.66 to 1.92 m/s, and the range between that and running off the far side of the island narrows from 37% to 29% (grass drag assumed). Playable, harder. A ramp 100 long would be 8.7°. Not known: the ramp length the carpenter is using.

## 23 Dec: the colours (answers log)

**The team member** (sketches on the team copy, and a list): "brown borders, grass, blue mat". The paints are Nippon Paint chips they picked.

**In the model now:** Wooden Door (NP N 3136 A): side boards, ramp sides, island edge and frame; Grass: lane, ramp and island; Bought mat: on the floor round the island. The mat round the island is bought, not painted. Picture: `docs/colours/hole-01.png`; codes and amounts: `docs/colours/README.md`.

## 28 Dec: the skirt (answers log)

**The team member** sent eight photos and a list of what isn't done. Here: "make extra wood pieces to come from the sides down to the ground so it looks more coherent".

**Claude's check: right.** The simple version dropped the skirt on 22 Dec, and the island now shows a dark gap and its frame. Seven faces: three 60 and four 42.4 long, in 12 mm so they can take a kick, 16 high (0.5 short of the floor for the mat). Corners sawn at 22.5°. Two braces behind each long face; behind the corner faces the frame is only 2.8 away.

## 29 Dec: no skirt (answers log)

**The team member,** listing the last wood to cut: "we no longer want the skirt". Seven boards and six braces come out of the woodworker's cut list. **Claude's check: fine.** It's only for looks: the frame still closes the island off, so a ball that rolls under the edge can be reached. The black edge and the frame now show, so both get the plan's brown.
