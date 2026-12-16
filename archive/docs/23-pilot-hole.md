# Go deep on one hole first: the pilot is hole 8, Hot Dog Cart (11 Dec)

**Status:** this is Claude's response to a team member's plan on Fri 11 Dec. The team member said: "Go deep on one idea first, then do the rest. This will give us the experience we need to complete the rest. Pick the one we can do the cleanest that also has the most extensive parts: 3D printing, putting wood together with glue, power tools." Then they added: "It should be easy enough and basic enough for our first time, so a little bit of everything but easy enough. Isn't Times Square a little hard?"

It's a proposal, not a decision. It assumes the team builds the course itself to doc 22's standard: 12 mm plywood deck modules, fascia rails and wrapped carpet. That route, the budget and the hole set aren't decided either (`CLAUDE.md`, "Decided by the team").

**Update (later on 11 Dec):** the team member chose hole 8. The build procedure is now **`archive/pilot/hole8-step-by-step.md`**: every step in order, with the checks, the ten tests and where to buy everything in Singapore. Writing it corrected five details below: the carpet is laid inside the rails (a wrap would tilt them), the bank boards are 104 high, the cart is 900 high on foot plates screwed to the rails (not in sockets), the cup sits on a plywood square, and the boards are toe-screwed from behind. Where this doc and the step-by-step file differ, the step-by-step file wins.

**What comes with it:**
- `archive/pilot/hole8-build-sheets.pdf`: two A3 sheets with the drawings, the cut patterns, the parts list and the shopping list. PNGs of the same sheets are `archive/pilot/hole8-sheet-1.png` and `-2.png`, and the cut list is also in `archive/pilot/hole8-cutlist.csv`.
- `archive/pilot/print/`: the 3D-print files. The OpenSCAD source is `pilot-parts.scad`, the ready STLs are in `stl/`, the estimates are in `parts.csv`, and `preview.png` shows every part.
- The scripts that make them: `archive/tools/make_pilot_hole.py` and `archive/tools/make_pilot_prints.py`.

## In one minute

- **The plan: right, with three changes.** A pilot hole is the right way to learn a kit of parts. Docs 14 and 22 both planned one (gate G2). The three changes:
  1. Count only the techniques that repeat on the other nine holes.
  2. Let "easy enough" win when it conflicts with "covers the most".
  3. With 20 days to the event, run the pilot as a 4-session head start that hands over each skill as soon as it's proven, not as a separate phase.
- **"Isn't Times Square a little hard?" Yes.** It's the second hardest of the ten. It stacks five hard things: two ramps, extra-tall rails with stiffeners, a raised cup on a stand, a 2.4 m tower that must not tip, and the hardest weight test on the course. It's also the finale, so a first-time mistake would be the most visible one. It was doc 22's pick because it uses the most parts. That's a good reason for a later hole, not the first one.
- **The pilot: hole 8, Hot Dog Cart.** It's easy to medium and uses one flat full module and one flat half module, so there are no ramps and no tall rails. It still has a little of everything: a module joint, the standard rails and caps, a flush cup, two angled bank boards, two lids, a painted cart with a jigsawed opening, foot plates on the rails, painted artwork and a set of 3D prints. It's also the team's own reference (photo 07: an oversized everyday object and a pun sign), so building it first sets the look for every other hole.
- **Timebox:** 4 sessions, Fri 11 to Tue 15 Dec, with the test on the Tuesday night and the standard frozen on Wed 16. It needs four 12 mm plywood sheets and about S$680–1,200 of shopping, typically about S$850 (step-by-step file, part B). About half carries on to the other nine holes: paint, the carpet roll, the pipe, the hole saw, glue and PPE.
- **The calendar is now the biggest risk.** G2 (4 Dec) has passed and nothing is logged since. At about 6 volunteers a night, the other nine holes are about 100 volunteer-hours short before install (section 8). The pilot can't fix that, but it will measure it, and section 8 lists how to close the gap.

## 1. The plan, logic-checked

| The team's idea | Verdict | Why | What changes |
|---|---|---|---|
| Go deep on one hole first, then do the rest | **Right** | One hole teaches the cutting, gluing, carpet, rails and cups that every hole repeats, and shows the real times and mistakes before they're multiplied by ten. It's what doc 14 (prototype hole 3) and doc 22 (prototype hole 1) planned for G2 | At 20 days out it can't be a separate phase. Each skill gets handed on as soon as the pilot proves it (section 5's freeze points), so bulk ripping starts on Mon 14 while the pilot is still being finished |
| Pick the hole with the most parts and techniques | **Partly right** | Coverage matters only where it repeats. Learning to make a 300 mm causeway (hole 6) or a 20° skewed nosing (hole 10) teaches nothing for the other holes. Learning the deck, the rail, the cap, the carpet wrap, the cup and the joint teaches something for all ten | Count only the parts that repeat. Section 2 scores the ten holes that way |
| Make it easy enough for a first time | **Right, and it wins when the two conflict** | A first build that goes wrong teaches the wrong habits, eats the timebox and has to be rebuilt. The pilot should prove the standard, not test how good the team already is | Hole 8, not hole 1. Hole 9 (one ramp) is the second hole, so ramps get learned on the simplest raised hole |
| Include 3D printing | **Partly right** | Printing is good for jigs that make every volunteer's cut the same, and for small parts that repeat on every hole and look better printed. It's the slowest technique per part (a palm-sized part takes 1–3 hours), and it's wrong for anything big, structural or on the playing surface | Print jigs first, tonight, and small course parts overnight; nothing structural (section 4) |

**What the plan missed:**
1. **The learning has to be written down.** Otherwise the "experience" stays in the lead builder's head, and next week's rotating volunteers can't use it. The pilot's real output is a time log, a photo of every step and a one-page card per part (section 7).
2. **Build it with the people who will build the rest.** If the most skilled person builds the pilot alone, nobody else learns. The lead builder should teach as they build. Two or three volunteers each own a station (saw helper, paint, assembly) and later run that station for the other holes.
3. **Order the materials that don't depend on the pilot now.** Plywood thickness, carpet colours and paint won't change. If the route and budget are confirmed, the rest of the plywood and the other carpet colours should be ordered by Mon 14, not after the test.
4. **The date.** See section 8.

## 2. Which hole: the ten ranked for a first build

"Repeats" means a part type that other holes also use. "Build h" is doc 22's estimate for a practised crew; a first build takes about twice as long.

| Hole (doc 22's version) | First-time difficulty | What it teaches that repeats | Build h (+ dress) | As the pilot |
|---|---|---|---|---|
| 4 Gridlock | Easy | Boxes (2 holes) | 7 (+5) | Too little: no flat prop, no angles, little artwork |
| **8 Hot Dog Cart** | **Easy to medium** | **A flat prop with an opening, fixed to the rails (6 holes), angled bank boards (4), lids (3), painted art, a channel and a flush cup** | **8 (+6)** | **Recommended** |
| 3 The Subway | Medium | A flat (6), lids (3), channels (3) | 10 (+5) | The tunnel box and lift-off lid are fiddly for a first build |
| 2 Grand Central | Medium | Banks (4), a box (2), a flat (6), a side-by-side joint | 9 (+4) | Two modules joined along their long edges is an unusual joint to learn first |
| 5 Central Park | Medium | Banks (4), lids, 90° turns | 10 (+4) | Four modules and three joints for one hole |
| 9 Brooklyn Pizza | Medium | One ramp (5 holes), a raised cup (4), a slightly taller rail (5) | 10 (+4) | **Second**: the simplest raised hole, so ramps get learned here |
| 10 Brownstone Stoops | Medium to hard | Steps (5), tall rails (5) | 12 (+4) | Two drops, a skewed nosing, 271 mm rails with stiffeners |
| 7 Brooklyn Bridge | Medium to hard | Ramps (5), tall rails (5), a raised cup (4), flats (6) | 8 (+4) | A hill with two ramps, two tees, three half modules |
| 1 Times Square | **Hard** | Ramps (5), tall rails (5), a raised cup (4), flats (6) | 11 (+6) | Five hard things at once, and the most visible hole |
| 6 Liberty Island | Hardest | The most parts of all, but its causeway and channels are its own | 11 (+5) | The fiddliest carpet (inside corners round a 300 mm causeway) and the riskiest physics. Build it last, with the best crew |

**Why hole 8.**
- **It's easy where it matters.** Both modules are flat and both rails are the standard 171 mm, so the lead builder makes the standard deck, rail and cap first. Those are the parts all ten holes repeat, and here there's nothing else to worry about at the same time.
- **It still has a bit of everything:**
  - table-saw rips at five widths and mitre-saw cross-cuts, including a 14° mitre
  - glue-and-screw ribs, and laminating (two 12 mm layers glued into a 24 mm board)
  - a hole saw for the cup, and a dowelled joint with splice plates
  - a jigsaw for the cart outline and its opening
  - carpet cut, wrapped and stapled
  - sanding and painting, both flat colour and artwork
  - a mix of timber and plywood (2"×2" uprights)
  - 3D printing, both jigs and parts
- **Its unknowns are cheap to fix.** If a bank board plays wrong, it's unscrewed from below and moved. If the opening is too hard, it's widened with a jigsaw.
- **It sets the look.** The hot dog is the team's own reference photo 07 (an oversized everyday object and a pun sign). The cart's flat, its fixing and its artwork become the template for the flats on holes 7, 6, 1, 3 and 2.
- **It tests two physics questions the rest depend on:**
  - the carpet's speed, on a flat deck with nothing in the way, which is the cleanest Stimp reading (test 6)
  - how a ball rebounds off painted plywood, off its bank boards, which holes 5 and 2 need (test 7)

**What hole 8 doesn't teach,** and where the team learns it instead:
- ramps, taller rails and a raised cup: hole 9 Pizza, built second
- the box (cab block): hole 4

## 3. Hole 8 as the pilot builds it

All sizes are in mm. Sheet 1 of `archive/pilot/hole8-build-sheets.pdf` draws everything here.

**Plays.** Putt from the tee (300 from the tee end, on the centreline) through a 220 × 120 opening at deck level under the cart (x 1600). The opening's centre is 150 left of the centreline. Beyond, two bank boards at about 28° funnel the ball into a 200 mm channel, where the cup sits 245 from the end. A firm ball rebounds off the end and passes back over the cup. A miss bounces back off the cart. Par 2. The junior tee (x 1100, z 300) is in line with the opening.

**Rough pace:** an ace needs about 2.0–2.3 m/s from the tee (Claude's estimate at doc 14's 0.6 m/s² carpet drag, allowing for one bank). That's about the same as the pizza hole. Test 6 measures it.

**Build:** two modules:
- M1: a full module, 2440 × 900, holding the tee, the tee rail and the cart.
- M2: a half module, 1215 × 900, holding the funnel, the lids and the cup.

Both are 74 high, with ribs at doc 22's positions and 171 rails with white caps. The cart is a 3 mm plywood face on a 12 × 45 frame and two 2"×2" uprights outside the rails. Each upright carries a foot plate that screws to the rail with four screws, so the cart lifts off for transport.

**Changed from doc 22 on the pilot, and why:**

| Change | Why |
|---|---|
| Half module 1215 long, not 1220 | Two 1220 parts don't fit in a 2440 strip once you allow for the saw cut. At 1215 the deck, rails and ribs of two half modules come out of one strip. The lane is 5 mm shorter |
| Bank boards cut square where they meet the rail, not at 28° | A 28° end cut is beyond most mitre saws (it's a 62° setting). A square end touches the rail with its play-face corner and leaves its back corner in the covered dead zone, where no ball can reach. The only angled cut is the 14° mitre where each board meets its channel wall, which any mitre saw makes |
| Lids sit on the boards and on 12 × 30 ledgers, with two supports under each lid | Kids lean on the bun. A 12 mm lid spanning 350 mm needs support mid-span |
| Cup: test doc 22's folded flaps against a flush rim | With flaps, the folded carpet narrows the 104 mm sleeve to about 96 mm and can look ragged. With a flush rim, you cut the carpet from below along the plywood hole, then push a 70 mm sleeve up until its rim sits 1 mm below the carpet top. It's cleaner, and the hard rim is like a real cup. Build both on an offcut test block and keep the better one (test 5) |
| 3 mm EVA pads at the rib crossings, not a continuous strip | The pads carry the load just as well. A continuous strip would be about 40 m on every hole: a lot of glue time for no gain. The rails stop 3 mm off the floor, so they can't rock the module |
| The cart is 900 high and 1038 wide, with a hot dog on top and no umbrella | An umbrella overhanging the rails would sit at a child's head height in the walkway, and a lower cart puts less leverage on its fixings |
| The cart and the sign are fixed through foot plates screwed to the rails | Drop-in sockets would let a 1.1 m cart lever its screws out. A 300 mm foot plate spreads four screws along the rail, and it still comes off for transport. Every flat on the course can use the same plate |
| The carpet is laid inside the rails after they're fixed, and knife-trimmed | A carpet wrapped down the deck edge sits behind the rail at the bottom only, so it tilts the rail outward |
| Bank boards and channel walls are 104 high | They stand on bare plywood, so they need the carpet's 4 mm extra to stand 100 above the carpet |

## 4. 3D printing: what's worth printing

The rule: **print what makes every volunteer's work the same (jigs), or what repeats on every hole and looks better printed. Nothing structural, nothing big, and nothing on the playing surface except flush tee inserts.** The files are in `archive/pilot/print/`. The parts fit a 220 × 220 bed. Set the carpet thickness and the clearance at the top of `pilot-parts.scad`, then re-run `python3 archive/tools/make_pilot_prints.py`.

| Part | Why it's printed | Pilot | All 10 | Each (estimate) |
|---|---|---|---|---|
| Strip gauges 45, 55, 60, 104, 171 | A volunteer checks every ripped strip in a second (go / no-go, ±0.5 mm). Uneven ribs are doc 22's biggest risk | 1 each | the same | about 1 h |
| Dowel drill guides L and R | They put the joint holes in the same place on every module, so any module joins any other (doc 22's jig J4) | 1 each | 2 each | about 6 h |
| Mitre check square 14° | Checks the bank-board mitres. Make 22.5° and 45° later, for holes 5 and 2 | 1 | 3 | about 2 h |
| DIY Stimp ramp | The same release every time, so roll-outs compare carpets and holes (test 6) | 1 | 1 | about 11 h, overnight |
| Cup depth gauge (bridge and rod) | Checks every cup is 60–68 deep (doc 13 section 5.3) | 1 | 1 | about 2 h |
| Knife ring and tee inserts (adult, junior "J") | A crisp, flush tee mark with a dimple that holds the ball | 1 + 1 + 1 | 1 + 10 + 10 | about 1 h |
| Rail end boots | Cover the end grain where a rail stops at the tee end, and round the corner | 2 | about 30 | about 1 h |
| Corner covers | Hide the hardest joint for beginners (two caps meeting at a corner) and round it. Compare one against a sanded corner on the pilot | 2 | about 20 | about 2.5 h |
| 11:59 clock | The "find the 11:59" game: one per hole | 1 | 10 | about 1.5 h |
| Hole-number badge | On the sign post. A rounded square, because a numbered circle is close to the subway's licensed line symbols and the subway also uses diamonds (for express trains) | 1 | 10 | about 2 h |
| Squeeze bottles (mustard, ketchup) | Oversized-object decor on the cart. Print in vase mode (one wall, fast) | 2 | 2 | about 1.5 h |

**Totals (estimates):**
- **The pilot:** about 0.7 kg of filament and 48 printer-hours on an ordinary printer. A fast printer roughly halves that.
- **All ten holes:** about 2.8 kg and 190 printer-hours. That's one ordinary printer running about 15 hours a day from now to 23 Dec, or two printers half that. If there's only one slow printer, drop the corner covers (sand the cap corners round instead) and the hours fall by about a quarter.

Your slicer's estimate replaces these.

- **Order:** jigs first (tonight: the strip gauges and dowel guides, then the Stimp ramp overnight), course parts after the pilot confirms them.
- **Material:** PETG for anything on the course (it doesn't soften in a hot lorry); PLA for jigs and decor.
- **Fire:** keep printed parts small and away from LED heat. The venue's fire question (doc 22 section 6) covers props too.

## 5. The build, step by step

*Superseded in detail by `archive/pilot/hole8-step-by-step.md`, which adds a Sunday-afternoon session (painting, lids, the cart) so the test stays on Tuesday. The outline below still holds.*

Four sessions, with 4–5 people on the Saturday and 3–4 on the evenings. One trained person (the lead builder) runs the table saw and mitre saw. Everyone else uses drills, sanders, the staple gun and brushes (doc 22 section 5.2). Every step lists what it teaches and what to log.

**Session 0: Fri 11 Dec, evening (1–2 people)**
1. Agree the pilot. Borrow the tools: a table saw, a mitre saw, a jigsaw, 3–4 cordless drills, a random-orbit sander, 8 clamps, a 2 m straightedge, a staple gun and a 3D printer.
2. Buy or order the shopping list on sheet 2 (about S$680–1,200; the step-by-step file, part B, says where): four 12 mm sheets, one 3 mm sheet, two 2"×2" lengths, the green carpet roll, the paint and the consumables. Get two plywood prices while doing it (doc 22's risk 2).
3. Start printing: the strip gauges and both dowel guides, then the Stimp ramp overnight. Check the gauges with calipers.
4. The art lead sketches the cart, the pun sign "Relish the Moment" and the A3 sign (number, name, par 2, the rules). No real logos or brands.

**Session 1: Sat 12 Dec (4–5 people, about 8 hours)**

*Station A, cutting (the lead builder and a helper):*
1. Rip every strip of one width in one go, at one fence setting: 900 (two deck tops), then 55 (all ribs), 171, 100, 60, 45 and 30. Check each strip with its printed gauge, pencil its ID on it (the cut patterns are on sheet 2), and stack the strips flat. *Teaches: ripping, fence settings, batch discipline. Log the minutes per sheet.*
2. Cross-cut to length on the mitre saw. Cut the 14° mitres on the four bank and channel layers.
3. Make jig J1 (the rib story stick) and J3 (the screw-spacing stick) from strips. Make J5 (the cup template) from the lid blank.

*Station B, painting (2 people):*
1. Sand the rail, cap, board and fascia strips, then give them the first coat on the paint bench: rails charcoal on both faces, caps white.
2. Glue the two layers of each bank board and channel wall, and the two tee-rail strips, and clamp them overnight. *Teaches: laminating.*

*Station C, the decks (2 people, once the 55 ribs are cut):*
1. Following doc 22 section 2.6 steps 2–3: mark the rib lines with J1, glue and screw the ribs (3.5 × 30 at 200, pilot holes centred), doubling the edge and end ribs. Build M1, then M2.
2. Turn each deck over onto a flat floor and check it with the 2 m straightedge: no gap over 1 mm.

*Teaches: glue-and-screw, pilot holes and countersinking, building to a jig. Log the minutes per module.*

**Freeze point 1 (end of Saturday):** the strip widths, the rib height and the deck method are proven. From Mon 14, a second crew can rip and paint strips for the other nine holes.

**Session 2: Mon 14 Dec, evening (3–4 people, about 3 hours)**
1. **Cups.** First build an offcut test block (450 × 450 on 55 ribs) with both cup options side by side: doc 22's folded flaps, and the flush rim. Then drill M2's cup with the hole saw at x 970 from its joint end, z 450, using J5. Glue the sleeve and its hardboard disc in, then the EVA disc. *Teaches: hole saw, gluing PVC.*
2. **Carpet.** Cut strips 970 wide from the 2 m roll. Wrap them over the long edges, 20 down the edge ribs, and staple. At the joint, cut the carpet flush with the module end. At the tee end, wrap it over the fascia. *Teaches: carpet. Log any wrinkles and how you fixed them.*
3. **Rails and caps.** Stand each rail on the floor against the deck edge (jig J2), glue it below the carpet line and screw it at 200 with 3.5 × 40 into the doubled rib. The end rail laps over the side rails' ends. Then glue and pin the caps flush with the inside face; they stop 150 short of the joint.
4. **Joint.** Join the modules with the printed L and R guides: drill the 10 mm dowel holes, glue the dowels into M1, fit the splice plates and the 300 bridging caps. Check it with the straightedge, then roll a slow ball across.

**Freeze point 2:** carpet, rails, caps, cups and the joint are proven. A module line for the plain modules of holes 4, 3, 2 and 5 can start on Tue 15 or Wed 16 with the station owners leading.

**Session 3: Tue 15 Dec, evening (4 people, about 3 hours, then the test)**
1. **Bank boards and channel walls.** Mark the lines full size (from the joint at the rail to x 3100, z 350, then straight to the end). Tip M2 on its side and screw the boards up from below, through the deck, at 3.5 × 40. Glue the ledgers on, stand the lid supports, then cut both lids from the lid blank along the funnel lines and fix them on. Paint them as the bun, with a mustard zigzag.
2. **Cart.**
   - Jigsaw the face from the 3 mm sheet, with the notches over the rails and the 220 × 120 opening.
   - Glue and staple it to the frame: the cross member at 120 above the carpet forms the top of the opening, and side members line the opening.
   - Fix the 2"×2" uprights and their foot plates, lower the cart in through notches in the caps, and screw each foot plate to the rail.
   - Paint the artwork (the art lead).
   - Fit the printed squeeze bottles and the 11:59 clock.
3. **Sign.** Mount the A3 print on its backing, fix it to a 2"×2" post on a foot plate at the tee end, and put the printed badge on top.
4. **Prints on the course.** Knife the two tee holes using the ring and glue the inserts in. Fit the rail end boots at the tee end and the corner covers at the far end (try one corner sanded instead, to compare).
5. **Test night:** section 6.

**Freeze point 3 (Wed 16):** the hole's features, the physics numbers and the times are in. Update doc 22's standard and the one-page cards (section 7), then start the rest.

## 6. Tests on the Tuesday night

Doc 22's nine prototype tests, adapted, plus two for hole 8. Record each result in the log (section 7).

| # | Test | Pass |
|---|---|---|
| 1 | **Flat:** 2 m straightedge along and across both modules; a slow ball down each module | No gap over 1 mm; the ball runs straight |
| 2 | **Stand:** an adult stands and steps anywhere on the deck | No creak, no visible dip |
| 3 | **Kick:** a firm kick at the top of each rail and at a bank board | Nothing moves; no screw or cap loosens |
| 4 | **Joint:** fingernail and a slow ball across the joint | Nothing catches; no hop or turn |
| 5 | **Cup (the flush rim; doc 22's folded flaps are the fallback):** depth with the printed gauge; a ball resting at the lip; a putt at about 1.2 m/s over the centre; lifting a ball out | 60–68 deep; it stays in; it drops; easy to lift out. If the flush rim fails, switch all ten to flaps |
| 6 | **Speed (DIY Stimp):** release the printed ramp onto the flat part of M1 ten times. Mark 200 and 400 from the ramp's exit, film it at 240 fps, and take the time between the marks. Then measure the total roll-out D | Drag = v² ÷ (2 × (D − 0.3)), where v = 0.2 ÷ the time between the marks. Compare it with doc 22's 0.6 m/s². If it's clearly faster, doc 22's ramp rises and the pizza window change before hole 9 is built |
| 7 | **Bank rebound:** roll balls from the Stimp ramp at the left bank board at three angles; mark where they come off | Note the real rebound angle against a mirror bounce. Holes 5 and 2 are aimed from this |
| 8 | **Cart:** pull with a 15 kg-force at the top of the cart (a luggage scale); roll balls at the cart's foot | It doesn't move or rock; no ball goes under it or sticks in the opening |
| 9 | **Pace:** three groups of four, one with children, play it with the junior tee | Each group finishes in 2.5 minutes or less; children get through the opening within about three putts |
| 10 | **Carry:** two people lift each module and walk it 20 m; lift the cart out and back in | Comfortable; the modules stack rail on rail without touching the carpet; the cart drops in and sits square |

Also note down everything that looked messy: carpet edges, paint drips, gaps at the caps. These fixes are cheap now and expensive on ten holes.

## 7. What to write down, so the experience transfers

The point of going deep on one is that the other nine get easier, which only works if the learning leaves the room.

1. **A time log.** For each step, record who did it, how many minutes, and what went wrong. A sheet on the workshop wall and a phone photo of it each night is enough. Compare the totals with doc 22's hours, then re-plan section 8 with the real figures.
2. **A photo of every step,** from the same angle, for the cards.
3. **The settings:** each fence setting, blade, screw length and glue time; which carpet direction worked; the cup option chosen; the Stimp drag.
4. **One page per repeated part,** each with photos, sizes, the jig and the check:
   - the plain module
   - the rail and cap
   - the carpet wrap
   - the cup
   - the joint
   - bank board and lid
   - the flat and its foot plates

   The station owners use these to teach the next volunteers.
5. **Mistakes and fixes.** Each one goes back into doc 22's standard so it doesn't happen nine more times.

## 8. After the pilot: the rest, in a learning order, and the calendar

**Order.** Two crews from Wed 16, with each hole's hardest work going to whoever has done the step before.

| Crew | Who | Holes, in order | Why |
|---|---|---|---|
| A | The lead builder and the pilot crew | 9 Pizza (the ramp lesson), then 7 Bridge, 10 Stoops, 1 Times Square, 6 Liberty | The raised holes, in order of difficulty. Hole 9's single ramp proves the tapered ribs, the ramp crest and the raised cup before the four harder raised holes |
| B | The station owners and new volunteers | 4 Gridlock (practise the standard alone, plus boxes), then 3 Subway, 2 Grand Central, 5 Central Park | The flat holes reuse what hole 8 proved: modules, banks, lids, flats and foot plates |

**The calendar, honestly.** Today is Fri 11 Dec. Christmas is Thu 24 and Fri 25. Install is Mon 28 to Wed 30 (G5 6 pm on the 30th).
- Doc 22 puts the whole build at about 470 volunteer-hours for a team new to this. About 370 of those come before install; the pilot uses about 40–50.
- That leaves about 320 volunteer-hours for the other nine holes, the painting, the fixes and a dry run.
- At about 6 people on weekday evenings (3 hours each), 8 people all day on Sat 19 and 4 on Sun 20 afternoon, the team has about 225 hours between Mon 14 and Wed 23.
- **That's about 100 hours short.** These are estimates, and the pilot's time log replaces them on Wed 16.

**Ways to close the gap, in the order to try them:**
1. 10 people on build evenings instead of 6: about +95 hours.
2. Daytime volunteers on leave during the December holidays.
3. Pay the yard to rip the deck tops, rails and caps: about S$200 and about 16 hours saved (doc 22 upgrade A).
4. A hired carpenter for 2–3 days on the raised holes: about S$300–750 (doc 08 rates) and the hardest 25 hours done by a pro.
5. Cut scope: keep flats on holes 8, 6 and 1 only, use painted signs elsewhere, and shorten holes 10 and 9 to 3.66 m.

**Gates.** G3 (all ten holes dry-run on Fri 18 Dec) no longer fits. Proposed instead:
- a partial dry run of the finished holes on Sat 19
- a full dry run on Wed 23, combining G3 and G4
- fixes on Sat 26 if the auditorium and the team are free
- install on Mon 28

The team should decide this now (section 10).

## 9. Risks of the pilot itself

| Risk | What to do |
|---|---|
| The pilot grows past Tue 15 | Freeze points 1 and 2 hand over the deck and rail standards even if the cart isn't finished. The cart can be finished alongside the rest |
| No lead builder or table saw this weekend | Then the yard rips the strips (doc 22 upgrade A), and a circular saw with a clamped straight-edge guide does the rest at about ±1 mm |
| No 3D printer | Nothing in the pilot depends on one. Use doc 22's plywood jigs (J4 from an offcut), a tape measure for the strips and painted tee spots. The prints are polish, plus three good jigs |
| Plywood isn't S$36 | Get the price on Friday; at S$45 the pilot costs S$36 more. The bigger effect is on the full course (doc 22 section 6) |
| The flush cup fails | Use doc 22's folded flaps; the test block decides on Monday |
| The rebound off painted plywood is dead | Try one board faced with film-faced plywood (doc 22 section 2.1) before ordering the rest |

## 10. Decisions for the team

1. **The method:** a pilot hole as a 4-session head start, with the freeze points handing on each skill. Yes or no.
2. **The hole:** hole 8 Hot Dog Cart (recommended), or say which one.
3. **The route and budget:** the pilot assumes doc 22's DIY build. Confirm it, or say what changes. Only the pilot's shopping (about S$680–1,200, about half of which carries over) should be spent before this is confirmed.
4. **People:** who is the lead builder (runs the saws and teaches), who owns each station (saw helper, paint, assembly), and who is the art lead, by Sat 12.
5. **A 3D printer:** whose, which model and bed size, and PETG available or not.
6. **The calendar:** accept that G3 becomes a partial dry run on Sat 19 and a full one on Wed 23, and choose how to close the roughly 100-hour gap (section 8).

## Files

| File | What it is | How to remake it |
|---|---|---|
| `archive/pilot/hole8-step-by-step.md` | The build procedure: buying in Singapore, every step with its checks, the tests, the time log | edit by hand; keep it in step with the build sheets |
| `archive/pilot/hole8-build-sheets.pdf` (and `.html`, `hole8-sheet-1.png`, `hole8-sheet-2.png`) | Sheet 1: plan 1:20, long section, two half sections 1:5, the cart seen from the tee, notes. Sheet 2: four sheet cut patterns, parts list, shopping list, print list | `python3 archive/tools/make_pilot_hole.py` |
| `archive/pilot/hole8-cutlist.csv` | Every plywood part: ID, size, quantity, sheet, where it goes | the same |
| `archive/pilot/print/pilot-parts.scad` | All 3D-printed parts, in OpenSCAD source (free, openscad.org). Set `carpet` and `tol` first | edit by hand |
| `archive/pilot/print/stl/*.stl`, `parts.csv`, `preview.png` | Ready STLs, quantities, and filament and time estimates; a picture of every part | `python3 archive/tools/make_pilot_prints.py --previews` |
