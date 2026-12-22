# STATUS: the source of truth (updated Tue 22 Dec 2026)

**For the cutter: one file, [`MiniGolf-Cut-List-by-Hole.pdf`](for-the-carpenter/cutter-sheets/MiniGolf-Cut-List-by-Hole.pdf) (22 Dec, issue 2; replaces every earlier one).** In mm: what to cut now and what waits, what changed, every piece hole by hole, the shapes and holes, then the sheet layouts. Total 17 × 12 mm + 2 × 3.6 mm, S$427.08 of plywood.
- **Cut now: holes 1–7** (holes 3, 4 and 7 released by the team, 22 Dec). **Three things on them come later:** hole 2's wheel slots (measure the wheels), hole 3's loop notch in 3·A1 and 3·A2 (print and test the loop), and hole 7's D2 and D3 (measure the grass). **Waits:** hole 8, for its full-size mock-up. All of it is `RELEASE` and `HOLD` in `tools/make_combined_cut_list.py`; tell Claude when one is ready.
- **If the 18 Dec list already went to the cutter,** page 1's five changes matter, above all hole 5's side boards (2A) and base (1A).
- Only if the cutter wants the cutting steps for each sheet: [Rev 10, 37 pages](for-the-carpenter/cutter-sheets/MiniGolf-1-8-Cutter-Rev10.pdf).

**For the printer: every print file is ready (22 Dec), in the order to print them: [`for-the-printer/README.md`](for-the-printer/README.md).** The statue is now smooth: the first version was too detailed and bumpy, so **delete its old files.** The loop, the bridge towers, the subway passengers, seat covers, pole caps and flanges are new, all plain and smooth, needing no supports. In all ≈ 107 h (test slice), and about 156 h are left before Tuesday's play test, so **start the loop tonight.** Only hole 2's fillers wait, for the real wheels.

**For the builders:** a step-by-step manual for each hole and a sheet of build checks, in [`docs/building-manuals/`](docs/building-manuals/). They have no tool behind them, so they don't follow later changes: where one differs from the hole's `README.md`, the README is right. Known so far: hole 3's funnel walls now come 600 long, and the base notches and cup sizes the manuals ask you to check are settled.

Countdown party mini golf, Thu 31 Dec 2026, at The Yard (TLR 1). The team builds it (DIY, budget S$3–4k). **This file says what is done and what isn't.** Both team members' Claude sessions read it from `main` and push every change straight back (`CLAUDE.md`, Git). Each hole's details are in its folder's `README.md`.

**How to keep it current:** when something happens in real life (wood bought, a sheet cut, the statue printed, a hole built, a receipt paid), tell Claude in any session, for example "hole 1 wood bought, S$59". Claude ticks the board, the to-do list and the spend, and pushes to `main`. You can also edit this file on GitHub. **Nothing counts as done until it's ticked here.**

## Countdown: 9 days to go

| When | What (Claude's proposed schedule, **not decided**) |
|---|---|
| Thu 17 – Fri 18 Dec | OK and buy the combined wood order (15 × 12 mm + 2 × 3.6 mm, delivered to the cutter) and have batch A cut (holes 1, 2, 5, 6); order the wheels; start printing the statue; mock up Midnight Pinball |
| Sat 19 – Mon 21 Dec | Answer the open questions on holes 3, 5, 6 and 7; design the holes that stay. **Mon 21: design freeze.** A hole without a settled design and cut list by then is simplified or dropped |
| Tue 22 – Thu 24 Dec | **Behind, as far as reported: the wood isn't bought or cut yet.** Get batch A cut and start holes 1, 2, 5 and 6; batch B (holes 3, 4, 7) is released too (22 Dec); hole 8's two sheets follow its mock-up |
| Fri 25 Dec | Christmas (no work assumed) |
| Sat 26 – Mon 28 Dec | Build the rest; paint, glow strips, signs |
| Tue 29 Dec | Play-test the whole course: every hole, 20 balls at each tricky part |
| Wed 30 Dec | Fix what the test found; pack; set up at the venue if it allows |
| Thu 31 Dec | Transport, set up, play |

- **Unknown, and it moves the whole schedule:** when can the team get into The Yard to set up (30 Dec, or only on the day)? Ask the venue.
- **Claude's course check of 17 Dec:** `docs/review-2026-12-17.md` (progress, a verdict on every hole, savings, what's missing, a rough all-in budget, the next three days).
- **Claude's check of the timeline (estimate, not measured):**
  - no hole is built yet, and two holes (8 and 9) aren't started;
  - hole 5's build estimate is 1.5–2 days for two people, about 3–4 person-days;
  - if that's typical, 8 holes take about 25–30 person-days of building;
  - the 6 building days from 22 to 28 Dec (Christmas off) then need **about 4–5 people building every day**;
  - so ten holes probably don't fit. Settle on 8 now (the deck already says "probably 8");
  - having the shop make the straight cuts, and printing early, both save building days.

## Progress board

✅ done · 🟡 started, or waiting on an answer · ⬜ not started · – none planned

Real-world steps (bought, cut, printed, built) stay ⬜ until someone reports them. **As of 22 Dec, only the grass (7 rolls) is reported bought; nothing is reported cut, printed or built.**

| # | Hole | Design settled | Cut list | Wood bought + cut | Other parts bought | 3D prints | Built | Dressed (paint, glow, sign) | Play-tested | Next action |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Statue of Liberty | ✅ 16 Dec | ✅ | ⬜ | ⬜ grass, felt, edging, PVC | ⬜ statue, ≈ 18 h: **files smoothed 22 Dec** | ⬜ | ⬜ | ⬜ | Wood in batch A of the combined order; print the statue straight after hole 3's loop |
| 2 | Bike wheels | ✅ 16 Dec | ✅ | ⬜ | ⬜ 4 wheels (Shopee), grass | ⬜ 3 fillers, ≈ 2 h: designed 22 Dec, re-made once the wheels are measured | ⬜ | ⬜ | ⬜ | Order the wheels today; wood in batch A |
| 3 | Loop | ✅ 17 Dec | ✅ | ⬜ | ⬜ paint, felt, pool noodle, cup sleeve | ⬜ loop with its 2 base halves, ≈ 26 h: **files ready 22 Dec; print it first** | ⬜ | ⬜ taxis (plywood, painted) | ⬜ | Test the paint on an offcut; print and test the loop: only its notch in the two module tops (3·A1, 3·A2) waits for it (wood released 22 Dec) |
| 4 | Subway Car (replaces Broadway) | ✅ 17 Dec: 60 × 360, six-pole slalom, printed floor and walls | ✅ 3 × 12 mm, S$71.22 | ⬜ | ⬜ 20 mm aluminium tube ≈ 2.1 m, vinyl ≈ 8 m² | ⬜ passengers ≈ 16 h, seat covers ≈ 12 h, caps and flanges ≈ 1 h: **files ready 22 Dec** | ⬜ | ⬜ vinyl artwork (ChatGPT + Canva, `holes/04-subway-car/print-artwork.md`) | ⬜ | Make the artwork; phone the print shops (quotes by Mon 21); wood in batch B (no wood change). **18 Dec:** 7 printed passengers as obstacles (`people-proposal.png`, drawn into `plan.png`): modelled 22 Dec; set positions in the play test |
| 5 | Arcade Board | ✅ 17 Dec (who builds still open) | ✅ | ⬜ | ⬜ | – | ⬜ | ⬜ | ⬜ | Wood in batch A |
| 6 | Pipes | ✅ 17 Dec: round 4, its build and the 4 play fixes (`holes/06-pipes/final.png`) | ✅ 3 × 12 mm, S$71.22 | ⬜ | ⬜ uPVC ≈ 1.8 m, grass | – | ⬜ | ⬜ | ⬜ | Buy the 110 mm pipe; wood in batch A; build and test the pipe box first |
| 7 | Bridge | ✅ 18 Dec: level, no walls, Brooklyn Bridge 180 × 20, painted plywood, printed towers; **no river: one width 82.4, side boards catch a fall (+1, replay)** | ✅ 2 × 12 mm, S$47.48 (redrawn 18 Dec) | ⬜ | ⬜ grass, uPVC (no felt or edging now) | ⬜ 2 towers, ≈ 32 h: **files ready 22 Dec** | ⬜ | ⬜ | ⬜ | Wood in batch B; towers printed or plywood (`look.png`). Bridge stays 20 (plays hard; fallback: tee 10 before the bridge, no recut) |
| 8 | [Midnight Pinball](holes/08-midnight-pinball/README.md) | 🟡 Chosen 18 Dec. Eight bumpers, four wedges and a centre ramp; drawn in cm (18 Dec); 5 questions (`working-sheet.md`); positions held until a full-size mock-up | 🟡 Rev 08 proposal: B7 + B8, 2 × 12 mm, S$47.48 | ⬜ | ⬜ | – | ⬜ | ⬜ | ⬜ | Answer the 5 questions, then the full-size mock-up |
| 9 | Hoops | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | Keep or drop? |
| 10 | Quarter pipe | 🟡 round 1 (17 Dec): Claude's reading, a wall ride round an obstacle; 6 questions | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | Keep or drop? Then answer Q2–3 (`holes/10-quarter-pipe/README.md`) |

**In numbers:** 7 of 10 designs settled (hole 8 chosen, waiting on its mock-up), 7 cut lists ready plus hole 8's Rev 08 proposal, 0 holes built, S$140 spent (grass).

**The cutter (team, 18 Dec):** a manual cutter, no CNC or laser. Saw cut 3 mm (the layouts allow for it). Can cut the cup holes but not curves easily, so there are none. Cuts everything by **Thu 24 Dec**, and may also build. The wood order is settled. **Grass:** 7 rolls bought (at most 14.0 m²; one is an odd shape). Holes 1, 2, 6, 7 and 8 need 14.0 m² before any waste, so it's short by at least 2 rolls (Claude's layout, 22 Dec), and the pile height must be measured (the heights assume 8 mm).

**Hole 8 is Midnight Pinball.** With holes 1–8 chosen, the deck's eight-hole plan has 9 and 10 dropping; the team still has to confirm that (or keep one as a ninth).
- Hole 9 repeats hole 5's "aim at a target for a score".
- Midnight Pinball replaces the Sand and Ball Drop concepts.

## To-do list

"Who" is blank until the team fills it in. "By" is Claude's proposed date, not a decision. Tick ✅ when it's done.

### Decisions (the team)

| | Task | Who | By |
|---|---|---|---|
| ✅ | Choose hole 8 — Midnight Pinball | | Fri 18 |
| ✅ | Hole 4's passengers and hole 7's no-river, one-width bridge (20 wide): applied 18 Dec, all drawings and the cut list redrawn (Rev 10) | | |
| ⬜ | Confirm holes 9 and 10 are dropped (or keep one as a ninth) | | Mon 21 |
| ⬜ | Measure the External Meeting Room (the deck puts hole 8 there; not measured): it needs 242 × 82 for the frame, the sign at the cup end, and room to stand and swing along both sides | | Sat 19 |
| ✅ | Holes 3, 4 and 7 released to the cutter before the loop test (22 Dec). The risk taken: about one sheet (S$23.74) wasted if hole 3 is dropped | | |
| ⬜ | **Give the cutter the three later cuts before they finish on Thu 24 Dec:** the wheels' width (hole 2's slots), the loop's OK (hole 3's notch), one height for 7·D2 and D3. If one isn't ready, ask the cutter to come back to it | | Wed 23 |
| ⬜ | Hole 8 full-size mock-up before B7/B8 are cut: bumper and wedge positions, ramp, putter reach, slow and firm putts, trapped balls (`holes/08-midnight-pinball/README.md`) | | Mon 21 |
| ✅ | OK hole 6's build (17 Dec) | | |
| ✅ | Hole 6: the four play fixes agreed (17 Dec), then corrected by a second review: funnel wedges, wall 36, blocks fixed after the test, the drop checked (no felt) (`holes/06-pipes/final.png`) | | |
| ✅ | Hole 5: OK the size and cup layout (17 Dec) | | |
| ✅ | Answer hole 3's 8 questions (17 Dec) | | |
| ⬜ | Hole 3: test the painted road on an offcut against carpet, and report | Team member | Sat 19 |
| ✅ | Answer hole 7's questions (all 8, 17 Dec) | | Sat 19 |
| ⬜ | Design the hole that stays from 8, 9 and 10 | | Mon 21 |
| ⬜ | Course rules: a stroke cap; putters (one each or shared); a coloured ball each; a knocked ball goes back | | Mon 21 |
| 🟡 | Room layout: Claude's proposal drawn 17 Dec (`venue/floor-plan.png`, follows the deck's plan, ≈ 1 m round each hole); the team to OK it and tape the room's depth | | Mon 21 |
| ⬜ | Glow strips and painted sides: design them for every hole | | Tue 22 |

### Buying

| | Task | Who | By |
|---|---|---|---|
| ⬜ | **Measure the grass's pile height** (a ruler pushed down to the backing). The heights assume 8 mm. The cutter rips hole 7's D2 and D3 last, to a height that depends on it: send it before Thu 24, when the cutter finishes | | Sat 19 |
| ⬜ | Grass: 3 more rolls, 148 × 126 or bigger (≈ S$60). Two is the least that works, with seams across the lanes, and only if the odd 170 × 147 roll holds hole 1's 120 × 120 island: check that first. The same grass and pile as the others | | Wed 23 |
| ✅ | No curves, and the cutter cuts every hole and shape: Rev 10's shapes-and-holes pages (18 Dec). Holes 1, 3, 5 and 6 redrawn without curves (hole 1 octagon island, 8 cm longer; hole 5 straight formers, gable sign, square deck holes) | | |
| ⬜ | Give the cutter `MiniGolf-Cut-List-by-Hole.pdf` (22 Dec) and ask: did they cut anything from the 18 Dec list? Also have them test-fit the 21 mm pole hole on an offcut with the real 20 mm tube | | Tue 22 |
| 🟡 | Cutting: the team has its own contact (17 Dec). Confirm with them: do they supply the plywood or do we bring it; straight cuts only, or the curves, circles and holes too; price and how long | | Thu 17 |
| ⬜ | Order the four 16-inch wheels on Shopee (front wheels, ask whether a tube is included, delivery by 18–20 Dec) | | Thu 17 |
| ⬜ | **Buy the wood: 17 × 12 mm + 2 × 3.6 mm, S$427.08,** delivered to the cutter (≈ 350–430 kg, estimate). The order is settled (team, 18 Dec): all eight holes nested together. Sheets A1–A10, B1–B6 and hole 1's skirt strips are cut now; B7 and B8 after hole 8's mock-up | | Tue 22 |
| ⬜ | Ask the cutter: price per cut (holes 1–7: ≈ 430 straight cuts, ≈ 90 of them on small pieces; plus hole 8 and the shapes and holes); ask them to keep every offcut; who supplies the plywood; can they cut the 17 sheets this week (batch A first) | | Thu 17 |
| ⬜ | Phone Garden Group (9383 4500): the 8 mm grass is listed only as 1 × 2 m pieces, 2 in stock (checked 17 Dec). Ask for one ≈ 9.5 m cut from the 2 m roll, laid out as in `docs/review-2026-12-17.md` §3 | | Thu 17 |
| ⬜ | Book a van or small lorry for 31 Dec (several m³ of modules, some 122 × 122; book early, it's New Year's Eve) | | Fri 18 |
| ⬜ | Putters, balls, scorecards: not costed yet (estimate S$200–600); look at Decathlon in person or borrow | | Tue 22 |
| ⬜ | Holes 1 and 2's other parts: grass, lawn edging, blue felt (Garden Group, Kallang Pudding, for the grass and edging), a 160 mm PVC offcut | | Sat 19 |
| ⬜ | One 5.8 m length of 110 mm ("4-inch") uPVC drainage pipe: every hole's cup and hole 6's channels (≈ 2.4 m used). About S$48 online; walk-in suppliers in `docs/shopping-list.md`; phone first and ask them to cut it to fit the car | | Sat 19 |
| ⬜ | Confirm B7 and B8 dimensions, ramp fit and bumper positions before release | | Tue 22 |
| ⬜ | For the whole course: putters, balls, LED glow strips, paint, screws, glue | | Tue 22 |
| ⬜ | Hole 4's vinyl: run the ChatGPT prompts (`holes/04-subway-car/print-artwork.md`) and send the images to Claude for layout, phone the Paya Lebar shops, test an A4 floor sample, order ≈ 8 m² (3–5 working days) | | Tue 22 |

### Printing (Bambu Lab H2C)

| | Task | Who | By |
|---|---|---|---|
| ✅ | Model every printed part and smooth the statue (22 Dec): `for-the-printer/README.md` | Claude | Tue 22 |
| ⬜ | Say which hotend the printer has (0.6 mm is what the hours assume; 0.4 mm takes 1.5–1.8 times as long), and which filament is in hand: ≈ 1.4 kg PETG and 4.9 kg PLA are needed | | Tue 22 |
| ⬜ | 1. Hole 3's loop (≈ 26 h, PETG): print it and test it with a ball | | Start Tue 22 |
| ⬜ | **Decide: let the cutter cut the loop's notch now?** Claude's suggestion. The printed base is made to fit it (23 × 27 a side), so its size won't change. If the loop fails its test, the two cut-out pieces go back in on the same cleats and the road is whole again | | Wed 23 |
| ⬜ | 2. Hole 1's statue, the smoothed files (≈ 18 h; `holes/01-statue-of-liberty/statue/HANDOFF-printing-kracken-60cm.md`); send back the sliced hours and grams | | After the loop |
| ⬜ | 3. Hole 4's pole caps and passengers (≈ 17 h) | | Sat 26 |
| ⬜ | 4. Hole 7's towers (≈ 32 h) | | Mon 28 |
| ⬜ | 5. Hole 4's seat covers (≈ 12 h): the first to drop if hours run short | | Mon 28 |
| ⬜ | Hole 2's three fillers (≈ 2 h): measure a wheel (across, tyre width, gap to the rail at hub height), tell Claude, then print | | When the wheels come |

### Building

| | Task | Who | By |
|---|---|---|---|
| ⬜ | Hole 1 (steps: `holes/01-statue-of-liberty/working-sheet.md` §7.5) | | Thu 24 |
| ⬜ | Hole 2: measure the wheels, cut the slots, build | | Thu 24 |
| ⬜ | Holes 5 and 6 | | Mon 28 |
| ⬜ | The other holes that stay | | Mon 28 |
| ⬜ | Paint, glow strips and signs on every hole | | Mon 28 |
| ⬜ | Play-test the whole course | | Tue 29 |

### People, transport and the venue

| | Task | Who | By |
|---|---|---|---|
| ⬜ | Who builds, where (a workshop?), on which days, and with whose tools | | Fri 18 |
| ⬜ | Ask The Yard: when can the team set up; the fire rules for foam and turf; is the External Meeting Room in; do other activities share the rooms | | Fri 18 |
| ⬜ | Transport: a van or small lorry for the volume (several m³: hole 2's four 122 × 122 × 20 modules, the 122 × 122 island, hole 5's 151 × 82 × 38 ramp box, hole 4's three car modules); the longest pieces are hole 7's bridge (180 × 20 × 11) and side boards (180 × 20.8) and hole 3's module 1 (173 × 61 × 20). Check The Yard's doors and lift for the 122 × 122 modules. The plywood itself is the merchant's delivery | | Mon 28 |

## Printer hours

Test-sliced 22 Dec in PrusaSlicer with H2C-like limits, 0.6 mm hotend; Bambu Studio's slice is the real number. From the evening of 22 Dec to the play test on Tue 29 is ≈ 156 h.

| Hole | Part | Hours | Status |
|---|---|---|---|
| 3 | Loop ≈ 42, 4 quarters + 2 base halves in PETG, one solid colour, ≈ 1.4 kg | ≈ 26 | ⬜ files ready; print first |
| 1 | Statue, 60 cm, smoothed, ≈ 1 kg | ≈ 18 | ⬜ files ready |
| 4 | Pole caps and flanges, 6 of each | ≈ 1 | ⬜ files ready |
| 4 | Passengers, 7 smooth figures, ≈ 0.9 kg | ≈ 16 | ⬜ files ready |
| 7 | Two towers, ≈ 2.1 kg | ≈ 32 | ⬜ files ready |
| 4 | Seat covers, 18 pieces, ≈ 0.7 kg | ≈ 12 | ⬜ files ready; first to drop |
| 2 | Three fillers | ≈ 2 | ⬜ waits for the real wheels |
| **In all** | 6.3 kg (1.4 PETG, 4.9 PLA) | **≈ 107** | ≈ 70% of the hours left, Christmas Day included. One failed long plate or a late start costs the towers or the seat covers |

## Money

| | Planned (S$) | Spent (S$) |
|---|---|---|
| Plywood, holes 1–7, combined order (settled 18 Dec): 15 × 12 mm + 2 × 3.6 mm (Sing Mah Hup Kee's prices). Cut hole by hole it's 18 + 2, S$450.82 | 379.60 | 0 reported |
| Plywood, hole 8 (Rev 08 proposal, 18 Dec): B7 + B8, 2 × 12 mm; all holes 17 + 2 = S$427.08 | 47.48 | 0 reported |
| Hole 8's other parts: ≈ 1.5 m of 110 mm uPVC (posts, cup), 630 × 240 × 1.5 flexible polycarbonate, grass ≈ 2.4 × 0.8 m, bolts, screws, graphics | not costed yet | 0 reported |
| Paint for hole 3's road and taxis | ≈ 40–70 | 0 reported |
| Printed vinyl, hole 4 (≈ 8 m²) | not quoted yet | 0 reported |
| Wheels, hole 2 (4 × S$19.90–29.90) | ≈ 80–120 | 0 reported |
| Grass: 7 rolls from Happiness Initiative, one of each size (148 × 126, 130 × 108, 170 × 147 odd shape, 148 × 118, 150 × 199, 148 × 130, 148 × 108), S$20 a roll (reported 18 Dec) | 140 | 140 |
| Everything else: Claude's rough all-in for 8 holes is ≈ S$2,060–3,960 (mostly estimates; `docs/review-2026-12-17.md` §7) | not costed yet | 0 reported |
| **Budget** | **≈ 3,000–4,000** | |

## The wood order (details in `for-the-carpenter/`)

- **One combined order, settled 18 Dec.** Holes 1–7 nested together take **15 × 12 mm + 2 × 3.6 mm, S$379.60** (S$71.22 less than hole by hole); hole 8 adds B7 and B8: **17 + 2, S$427.08**. The second 3.6 mm sheet gives hole 1's seven skirt faces, and the rest covers a mis-cut skin. Two batches at no extra cost: **A, holes 1, 2, 5 and 6 (A1–A10), first; B, holes 3, 4 and 7 (B1–B6), released 22 Dec.** Strip-by-strip list and what every piece does: `for-the-carpenter/combined-order.md`.
- **Cut lists drawn: holes 1, 2, 3, 4, 5, 6 and 7.** Cut hole by hole, that's 18 × 12 mm and 2 × 3.6 mm sheets, S$450.82.
- **All seven holes are settled (17 Dec), so the whole order is bought at once** and all of it can be cut now except hole 8's B7 and B8 (after its mock-up) and the three later cuts listed at the top.
- If the team prefers to cut hole by hole instead, the per-hole diagrams and the 18 + 2 order are in `for-the-carpenter/README.md`.

## What each started hole is (one line each)

- **1 Statue of Liberty (367 × 164; 2 × 12 mm + 1 × 3.6 mm, S$59.23):**
  - putt along a lane and up a plywood ramp onto a hollow 10 cm island;
  - a 60 cm 3D-printed statue stands in the middle on a PVC pipe bumper, with the cup 35 cm behind her;
  - water (blue felt) at floor level all round: +1 stroke, replay.
- **2 Bike wheels (122 × 487; 4 × 12 mm, S$94.96):**
  - a straight grass lane, 120 wide, on a deck 10 cm high (four modules);
  - four whole 16-inch wheels stand on the floor through slots, a quarter hidden, zigzagging across it, so there's no straight putt. Par 3.
- **3 Loop (≈ 61 × 332; 2 × 12 mm, S$47.48; settled 17 Dec):**
  - a painted New York street on a 10 cm deck, with a funnel into a 3D-printed PETG loop ≈ 42 across;
  - putt hard through it; the ball stops at a plywood taxi standing across the road (felt face); then putt past it and past a second taxi to the cup at the very end. Par 3, medium.
- **5 Arcade Board (253.5 × 82.4; 2 × 12 mm + 1 × 3.6 mm, S$59.23):**
  - putt up a 12° varnished-plywood ramp into one of six cups laid out as in the team's reference photo, with a gutter for overhits;
  - each hole scores 1 to 6 strokes: the top one 1, and the harder a hole, the lower its number;
  - a Coney Island boardwalk arcade sign, "BOARDWALK ROLL".
- **6 Pipes (settled 17 Dec, ≈ 252 × 252; 3 × 12 mm, S$71.22; picture: `holes/06-pipes/final.png`):**
  - an L, 60 wide: tee on a deck 24 off the floor, then a lidded box before the corner with three mouths;
  - crossing routes drop the ball at three exits round the corner: middle mouth toward the cup (best), left mouth past a wall but kicked left, right mouth behind the wall (costs about a stroke);
  - four play fixes (17 Dec): wedges funnel the ball into the mouths, the wall is 36 so the way out is 9.5, the wall, kicker and bank are fixed only after the test, the drop is checked in the pipe test;
  - the worst mouth costs about two strokes (the bank's back also blocks the cup); a sloped bank back would make it one (not decided).
- **7 Bridge (362.4 × 82.4; settled 17 Dec, no river 18 Dec):**
  - putt from a tee platform across a level Brooklyn Bridge, 180 × 20 cm, painted plywood, no rails, to a goal platform;
  - no river (18 Dec): the hole is one width, 82.4, and two side boards catch a ball that falls: +1, replay;
  - printed towers 46 cm above the deck; level the bridge at set-up.
- **10 Quarter pipe (≈ 302 × 122; round 1, a proposal):** a grass lane with a quarter pipe up one side and a giant hand in the way: thread the gap, or ride the wall round it.
- **4 Subway Car (settled 17 Dec; replaces Broadway):** an open-top NYC subway car seen from above, seats along the sides and poles down the middle, played by reaching in from outside. Decided 17 Dec: low walls, cup at the far end, printed floor, sharing hole 6's subway theme is fine. Settled 17 Dec: 60 × 360 inside (6 : 1 like a real car), three modules, six poles, 3 × 12 mm; seat covers 3D-printed; printed vinyl from the team's ChatGPT artwork. 18 Dec: 7 printed passengers as obstacles (the poles alone were too easy).
- **8 [Midnight Pinball](holes/08-midnight-pinball/README.md) (242.4 × 82.4; 2 × 12 mm, S$47.48; chosen 18 Dec):**
  - a level 240 × 80 lane in two bolted halves, grass 10 above the floor, rails 10 above that;
  - eight fixed 110 mm uPVC bumpers, a removable hump ramp (60 × 24, 5 high) in the middle with 28 wide side routes, four yellow wedges on the rails;
  - navy, yellow, lightning bolts and a skyline sign; every stroke counts;
  - drawings in cm like the other holes (`look.png`, `plan.png`, `build.png`, `hole-08-cutting.png`); five round 1 questions in its `working-sheet.md`. The big one: a putt aimed at the cup misses every bumper.
- **9 Hoops** remains an idea in the team deck.

## Decided for the whole course (by the team; the dated log is in `docs/project-brief.md`)

- **The event:**
  - a one-off countdown party on Thu 31 Dec 2026, one night;
  - temporary and movable, with no reuse;
  - mini golf is free, first come first served, alongside a cafe, a DJ, crafts, games and a photo booth (`docs/team-deck.md` §2).
- **Theme:** New York on countdown night (a Times Square feel).
  - Holes like the oversized-object and bike-wheel reference photos.
  - Glow lighting, but light enough to see.
  - Every hole interesting, robust, and part of one city.
- **How it's built (15 Dec):**
  - the factory route is dropped; the budget is about S$3–4k at most;
  - the team builds it from off-the-shelf and found objects plus plywood, 3D-prints the detailed parts, and uses a contractor only for big or precise cuts;
  - buy in person in Singapore;
  - the team's deck (`docs/team-deck.md`) is the plan.
- **The venue:** The Yard (TLR 1), the main room and the HeartTots Room (`venue/README.md`).
- **Players stand outside the holes,** never on them.
- **Holes:** 10 for now, probably cut to 8 (15 Dec).
- **Scoring:** strokes on every hole (16 Dec). On hole 5, each cup is worth 1 to 6 strokes.
- **Turn order:** everyone plays at once, shot by shot (16 Dec).
- **Deck height (16 Dec):** 10 cm stays for holes 1 and 2. For more "wow", every hole gets an LED glow strip under the deck's edge and painted or printed sides (agreed in principle; not designed yet).
- **The printer:** one Bambu Lab H2C. It prints pieces up to about 30 × 32 × 32 cm (`docs/printer-h2c.md`).

## Open questions for the whole course (the to-do list tracks the actions)

1. **The room layout.** Claude's proposal (17 Dec, not decided): `venue/floor-plan.png` (made by `tools/make_floorplan.py`). Holes 4 and 5 in the HeartTots Room, the rest in the main room, a 3 × 2.5 m space kept for hole 8, about 1 m round each hole, doors clear.
   - Rough footprints with standing room: hole 1 ≈ 3.6 × 1.6 m, hole 2 ≈ 6.1 × 2.8, hole 5 ≈ 3.5 × 2.8, hole 6 ≈ 2.5 × 2.5 (round 4), hole 7 ≈ 3.6 × 1.3 plus standing room.
   - The floor for golf is ≈ 150–170 m², and the room's depth is still an estimate (tape it).
2. **Course rules still open:**
   - a stroke cap;
   - one putter each, or shared;
   - proposed with the turn order but not confirmed: a coloured ball for each player, and a ball knocked by another goes back.
3. **Overlaps between holes:**
   - Hole 4's marquee and hole 5 were both "aim at holes for a score" (parked 16 Dec). Resolved 17 Dec: the subway car replaced Broadway, and sharing hole 6's subway theme is fine.
   - The deck's plan joins holes 5 and 6 across the HeartTots wall: what does that mean? (Parked: hole 5 first.)
4. **The venue:** when the team can set up; the fire rules for foam and turf; whether the External Meeting Room is in; whether other activities share the rooms.

## Who did what

- **Holes 1, 2 and 3:** this project's main sessions.
- **Holes 5, 6 and 7:** a second team member's sessions (branches `friendly-maxwell`, `bold-noether` and `funny-feynman`); hole 6's build came from branch `tender-noether`. All are merged into `main`.

## Where everything is

| Folder | What's in it |
|---|---|
| `STATUS.md` | This file: the source of truth, and the progress tracker |
| `for-the-carpenter/` | The plywood order and every cut. **Hand over `cutter-sheets/MiniGolf-Cut-List-by-Hole.pdf` only**; the rest is what it's made from |
| `for-the-printer/` | Every 3D print file in printing order, with settings, hardware and assembly (22 Dec). The statue's own files stay in `holes/01-statue-of-liberty/statue/` |
| `docs/building-manuals/` | A step-by-step building manual for each hole, and a sheet of build checks (PDFs) |
| `docs/review-2026-12-17.md` | Claude's course check of 17 Dec: progress, verdicts, savings, what's missing, rough budget |
| `docs/all-drawings.pdf` | Every hole's current drawings in one PDF (A3), with a contents page. Rebuild with `tools/make_all_drawings.py` |
| `docs/shopping-list.md` | What to buy for every hole: plywood sheets by thickness, and every other material, by hole and combined |
| Minimal slide deck (17 Dec, latest) | One slide per hole (the idea, why it's fun, a simple top and side view with measurements), a floor plan after the cover; each hole followed by a slide of what else it needs and the general build steps; hole 8 left blank and labelled; then the cutting sheets, plywood by hole and the prices (S$450.82 for holes 1–7, at listed prices). A Claude artifact, private until shared: https://claude.ai/artifact/7qnRESoSjgeuhHYfq2tMwH. The simple drawings: `holes/NN-*/plan-simple.png`, made by `tools/make_simple_plans.py` |
| Slide deck (17 Dec, earlier) | Every hole: drawing and materials, then its cutting diagram; last, plywood and cost by hole and the combined buy list. A Claude artifact, private to the account that made it until shared: https://claude.ai/artifact/5orCL6VFX368LeAx7gLYVC |
| `holes/NN-name/` | One folder per started hole: `README.md` (the current design, short), `working-sheet.md` (the full reasoning, rounds and answers) and drawings |
| `venue/` | The Yard to scale, and the team's measured sketch |
| `docs/` | The team's deck (`team-deck.md`), the printer (`printer-h2c.md`), the design rules every hole follows (`design-rules.md`), and the decision log (`project-brief.md`) |
| `reference/` | Inputs: the deck's slides, photos, the printer's spec sheet, the statue models, Kulnari stills |
| `tools/` | Scripts that draw every plan and cutting diagram from the numbers at their top. `tools/check.py` checks them: `--redraw` re-runs what changed, in order |
| `.claude/settings.json` | Claude's hooks and deny rules (20 Dec): sessions bring in `main`, redraw stale drawings and push to `main` before finishing; GitHub runs `tools/check.py` on every push |
| `archive/` | Everything from before the 15 Dec pivot (the factory route, the old auditorium, the old hole numbers). Not current |
