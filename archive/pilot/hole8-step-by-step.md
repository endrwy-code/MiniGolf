# Hole 8, Hot Dog Cart: step-by-step build instructions (pilot)

**Status:** written on Fri 11 Dec 2026, after a team member chose hole 8 as the pilot hole. This file is how to build it, step by step and in order. The drawings and cut patterns are in `archive/pilot/hole8-build-sheets.pdf` (sheet 1: drawings, sheet 2: cutting and shopping); `archive/pilot/hole8-cutlist.csv` lists every plywood part. Doc 23 (`archive/docs/23-pilot-hole.md`) explains why hole 8 and what the pilot is for. Where this file and doc 23 differ, **this file wins**: it has the corrected details (section A.5 lists what changed and why).

**Who reads it:** everyone on the build. The lead builder reads all of it before Saturday. Helpers read part A and the session they work in.

**How to use it:** work through the steps in order. Each step says who does it, what to use, the exact measurements, and a **Check** you must pass before going on. Tick each box as you go. Write the time each step took in the log at the end (part K).

## Contents

- A. Read this first: conventions, safety, people, the plan, what changed
- B. Buying the materials in Singapore: where, what to ask for, what it costs
- C. Friday evening: print the jigs, prepare the workshop
- D. Saturday (session 1): cut everything, build both decks, fix the rails
- E. Sunday afternoon (session 1b): paint, cut the lids, build the cart
- F. Monday evening (session 2): pads, joint, tee rail, carpet, cup, caps
- G. Tuesday evening (session 3): lids, cart, sign, prints, then the tests
- H. The ten tests
- I. Taking it apart, carrying and storing it
- J. If something goes wrong
- K. Time log and notes

---

## A. Read this first

### A.1 Conventions (these remove the ambiguity)

| Term | Means exactly |
|---|---|
| mm | All sizes are in millimetres. |
| M1, M2 | M1 is the tee module (2440 × 900). M2 is the cup module (1215 × 900). |
| Left, right | As you stand at the tee end and look toward the cup. |
| x | Distance along the hole. On M1, measured from M1's **tee-end edge** (the edge of the plywood top at the tee end; once the tee rail is on, its outside face is at the same place, x 0). On M2, measured from M2's **joint end** (the end that meets M1). The step always says which. |
| z | Distance across the hole, measured from the **left long edge** of the plywood top (which is also the inside face of the left rail once the rails are on). The lane is 900 wide, so the centreline is z 450. |
| R0 | The bottom edge of the ribs. Every height in this file is measured **up from R0**. While building, the modules stand directly on the floor, so R0 is the floor. In the end, 3 mm EVA pads go under the ribs, and everything rises 3 mm together. |
| Key heights | Plywood top surface: R0 + 67. Carpet top: R0 + 71. Rail top: R0 + 171 (100 above the carpet). Cap top: R0 + 183. |
| Part IDs | D1, R1, RL1 and so on: the IDs in the cut list and on sheet 2. Pencil each part's ID on it as it's cut, and don't rub it off until the part is fixed. |
| Glue | PVA wood glue, unless the step says otherwise. Spread a thin, continuous bead on one surface, press the parts together, and wipe the squeeze-out with a damp rag within 5 minutes. PVA does not stick to paint, so glue bare wood only. |
| Construction adhesive | Cartridge adhesive in a gun, for plastic to wood and anything painted. |
| Pilot hole | 2.5 mm drill for 3.5 mm screws, 3.0 mm for 4.0 mm screws. Drill every screw hole first: 12 mm plywood splits if you don't. |
| Countersink | Drill with a countersink bit until the screw head sits 0.5–1 mm below the surface. |
| Flush | Level within 0.5 mm. Check by running a fingertip across the joint: you shouldn't feel a step. |
| Square | Check with a try square. For a rectangle, also measure both diagonals; they must match within 2 mm. |
| The flat floor | The patch of workshop floor you build on. It must pass the check in step C.4. |
| Play face | Any surface the ball can touch: the inside faces of the rails, the bank boards and the channel walls, the cart's face, the carpet. **No screw head or screw tip may show on a play face.** |

**Screws used (buy a box of each):**

| Screw | Used for |
|---|---|
| 3.5 × 20 countersunk | Gluing two layers face to face, ledgers, splice plates, badge and clock |
| 3.5 × 30 countersunk | Deck tops into ribs, caps, lids, fascia, and cross pieces where stated |
| 3.5 × 40 countersunk | Rails into ribs, ribs into end ribs, toe-screws, the cart frame |
| 4.0 × 45 countersunk | Foot plates through the rails into the ribs (cart and sign post) |
| 3.5 × 70 countersunk | The tee rail down into the end rib (3 screws) |

### A.2 Safety (non-negotiable)

1. Only the lead builder uses the table saw, the mitre saw and the circular saw. The jigsaw may be used by a helper the lead builder has watched make one cut.
2. Use the blade guard and riving knife. Use a push stick for any rip narrower than 150 mm.
3. Everyone in the saw area wears safety glasses and ear protection. Wear a dust mask when sanding.
4. No loose sleeves, gloves or jewellery near a spinning blade.
5. Two people lift every module. Bend your knees.
6. Keep extension leads out of walkways, plugged into an RCD-protected socket. Never use a circuit production has flagged (ND18, ND21).
7. Keep a first-aid kit in the room, and know where the nearest exit is.

### A.3 People

| Role | Who (fill in) | Does |
|---|---|---|
| Lead builder (LB) | | Runs the saws, checks every Check, teaches |
| Helper 1 (H1) | | Saw helper (feeds and catches strips), then assembly |
| Helper 2 (H2) | | Assembly and paint |
| Helper 3 (H3) | | Paint and the time log (part K) |
| Art lead (AL) | | Cart artwork, sign artwork, the 11:59 clock and lid decoration |
| Printer owner (PO) | | 3D prints (part C) |

### A.4 The plan

| When | Session | People | Hours | Outcome |
|---|---|---|---|---|
| Fri 11 Dec, daytime | B: phone and buy | 1 | 2–3 | Materials ordered, collected or delivered by Sat morning |
| Fri 11 Dec, evening | C: prepare | 1–2 | 2 | Jigs printing; workshop and floor ready |
| Sat 12 Dec | D: session 1 | 4–5 | 8 | All parts cut; M1 and M2 decks built; rails on; cup hole cut; boards laminated |
| Sun 13 Dec, afternoon | E: session 1b | 2–3 | 3 | Painted; lids cut; cart built |
| Mon 14 Dec, evening | F: session 2 | 3–4 | 3 | Pads, joint, tee rail, bank boards, carpet, cup, caps |
| Tue 15 Dec, evening | G: session 3 | 4 | 3–4 | Lids, cart, sign, prints fitted; the ten tests |
| Wed 16 Dec | | LB | 1 | Write up the log; freeze the standard for the other nine holes |

If Sunday afternoon isn't possible, do part E on Monday, part F on Tuesday and part G on Wednesday. The test then moves to Wed 16, and the freeze to Thu 17.

### A.5 What changed from doc 22 and doc 23, and why

Working out every step for this file turned up five problems in the earlier design. They're fixed here and on the build sheets:

1. **The carpet is laid inside the rails, not wrapped down the deck edge.** A wrapped carpet sits between the rail and the rib at the bottom of the rail only, so it tilts the rail outward by more than 10 mm at the top. Laid after the rails and knife-trimmed against them, the carpet fits tightly, and the rail is glued to the rib over its full height.
2. **The bank boards are 104 high, not 100.** They stand on bare plywood, not on carpet, so they need the carpet's 4 mm extra to stand 100 above the carpet like every other wall. The lids then sit flush with the caps.
3. **The cart is 900 high, with no umbrella, and fixed to the rails through foot plates.** A 1.1 m cart in drop-in sockets would lever its screws out when a child leans on it. The foot plates spread the screws 250 mm apart along the rail. The cart still lifts off for transport: 8 screws.
4. **The cup sits on a 120 × 120 square of 3 mm plywood, not a disc,** and goes into the deck from below. A disc can't pass up through the hole, and a square is easier to cut.
5. **The bank boards are held by glue and toe-screws from their hidden back faces,** so the module doesn't have to be tipped over with loose boards on it.

**Kept from doc 23:**
- the half module at 1215 (two come out of one strip)
- the bank boards' rail end fitted to the rail (here: scribed in place)
- the flush-rim cup (here chosen, with doc 22's folded flaps as the fallback in part J)
- EVA pads at the rib crossings

---

## B. Buying the materials in Singapore

### B.1 Can it all be bought locally, and quickly? Yes

**Plywood and timber.** Sungei Kadut, in the north-west, is Singapore's timber district. Several plywood merchants are there:

| Merchant | Address | What's known (from listings, 11 Dec) |
|---|---|---|
| Thiam Peng Plywood Trading | Sungei Kadut Way | Plywood merchant since 1978; began at Defu Lane 10 ([archify](https://www.archify.com/sg/product/thiam-peng-singapore)) |
| Teckching Timber | 56 Sungei Kadut Street 1 | Describes itself as one of the largest timber and plywood suppliers ([ExportHub](https://www.exporthub.com/teckching-timber-pte-ltd/)) |
| Wason Industries | 1 Sungei Kadut Street 6 | Plywood supplier ([RecordOwl](https://recordowl.com/company/wason-industries-pte-ltd)) |
| Sen Wan Timber | Sungei Kadut Industrial Estate, tel. 6286 3388 | Importer, 250+ panel products; mainly trade customers ([JTC](https://www.jtc.gov.sg/about-jtc/news-and-stories/feature-stories/blending-technology-with-the-community-the-industry-40-formula-companies-should-know), [odoo](https://www.odoo.com/customers/sen-wan-timber-s-pte-ltd-938441)) |
| Timber Actually | 31 Sungei Kadut Street 4 | Listed as cutting wood to order (search listing) |
| Hock Chuan Seng | 16 Defu Lane 1, Defu Industrial Park | Building materials; listed 12 mm WBP plywood at **S$36** a sheet on 28 Nov, sold out then (doc 22, [archify](https://www.archify.com/sg/product/mapei-sg/contact)) |

**Carpet.** Needle-punch exhibition carpet comes from:
- **The Mill International.** Its "Basics" needle-punch carpet comes in 30 × 2 m rolls in 42 colours, listed on eezee.sg with a 2 m² minimum; enquiries go to enquiry@themill-int.com ([eezee](https://eezee.sg/product/basics-needle-punched-carpet-100-polypropylene-30m-x-2m-07ab372735)).
- **Sunyau Expo,** which has done exhibition carpet since 1979 ([listing](https://www.expostandzone.com/sunyau-expo-1)).
- Lazada sellers who cut event carpet from 2 m rolls.

**Pipe, hole saw, glue, screws, paint.** Any hardware or plumbing shop. Hardware City lists Nippon Vinilex 5000 at S$73 for 5 L and planed kapur 2"×2" at S$20 per 8 ft (doc 22, 28 Nov). A wholesale distributor at 95 Pasir Panjang Road lists PVC pipe in all sizes ([Carousell](https://www.carousell.sg/everything-else/pvc-pipe/q-16/)).

**EVA foam and filament.**
- EVA foam: a Carousell seller in Buangkok lists high-density EVA at S$4.50 (3 mm) and S$8 (10 mm) per 0.5 m ([Carousell](https://www.carousell.sg/foam-craft/q/)).
- PETG filament: about S$14–16 a kg as Bambu refills on Carousell, or S$56–70 a kg from RS Singapore ([RS](https://sg.rs-online.com/web/p/3d-printing-materials/2020383)).

**Honest caveats:**
- None of the Sungei Kadut merchants publishes prices, and most sell mainly to the trade. Phone first (B.2).
- I couldn't open their websites from here, so every address above comes from a directory or listing. Check it on Google Maps before driving.
- Many timber merchants close on Saturday afternoon and Sunday, so plan the trip for Friday afternoon or Saturday morning, and confirm the hours when you phone.
- **8 × 4 ft sheets don't fit in a car or a normal lift.** Uncut sheets, and strips 2440 long, need the merchant's delivery or a lorry with a load bed of at least 2.5 m (a 10 or 14 ft lorry; S$88–150 a trip, doc 22).

### B.2 Phone the merchants (Friday morning)

The lead builder or the project lead phones two or three merchants and says this:

> "Hello, I'd like to buy plywood for a small one-off project. I need four sheets of 12 mm plywood, 8 by 4 feet, commercial grade or WBP, not MDF, and one sheet of 3 mm plywood. Do you sell to walk-in customers? What's the price per sheet, with GST? Do you have them in stock today or tomorrow morning?
>
> Can you also rip the four 12 mm sheets into strips on your panel saw? It's about 40 straight cuts along the 8-foot length; I can send you the cut sheet by WhatsApp. What would that cost, and how accurate is your saw?
>
> Do you also sell planed kapur 2 by 2 inch, 8 feet long? I need two. Can you deliver to [address] by Saturday morning, and what does delivery cost? What are your Saturday hours?"

Write the answers in this table:

| Merchant | 12 mm price / sheet (GST?) | 3 mm price | In stock by Sat am? | Will rip? Price? | 2"×2" kapur? | Delivery cost | Sat hours |
|---|---|---|---|---|---|---|---|
| | | | | | | | |
| | | | | | | | |
| | | | | | | | |

**Choose with these rules:**
1. Take the merchant that has the plywood in stock by Saturday morning **and** will rip it. If the ripping costs S$150 or less, accept it: it's faster and straighter than doing it ourselves.
2. If nobody will rip, take the cheapest merchant with stock and delivery; the lead builder rips the strips on the table saw (step D.2).
3. If 12 mm commercial or WBP isn't available, any 12 mm plywood will do, but not MDF, chipboard or blockboard. Do not change the thickness: every size in this file assumes 12 mm.
4. If the 12 mm plywood costs more than S$55 a sheet, buy it anyway for the pilot, but tell the project lead, because the full course needs about 37 sheets.

**If the merchant rips the sheets, send them sheet 2** of `archive/pilot/hole8-build-sheets.pdf` (the four cut patterns) and this list:

| Sheet | Strips, in this order across the 1220 width |
|---|---|
| P1 | 900, then five strips of 55 |
| P2 | 900, then five strips of 55 |
| P3 | four of 171, three of 104, three of 45 |
| P4 | four of 60, five of 55, two of 30, one of 45, one of 150, one of 317 |

Ask them to keep every strip the full 2440 long, and to rip each width at one setting, all in one go. Ask for a tolerance of ±0.5 mm on the 55 strips.

### B.3 The shopping list

Prices are in S$. "Found" means seen on a Singapore listing (dates in B.1); "estimate" means Claude's figure. Confirm every price when you buy. Total: **about S$680–1,200, typically about S$850.** About half of that carries on to the other nine holes: paint, the rest of the carpet roll, the pipe, the hole saw, glue and PPE.

| # | Item, exactly as to ask for it | Qty | Where | S$ | Price basis |
|---|---|---|---|---|---|
| 1 | 12 mm plywood, 2440 × 1220 (8 × 4 ft), commercial grade or WBP | 4 sheets | Sungei Kadut or Defu merchant | 144–220 | Found S$36 (one listing); up to S$55 estimate |
| 2 | Ripping the four sheets to the widths in B.2 | about 40 cuts | Same merchant | 0–200 | Estimate; worth it up to about S$150 |
| 3 | 3 mm plywood, 2440 × 1220 | 1 sheet | Same merchant | 10–20 | Estimate |
| 4 | Planed kapur 2" × 2" (about 45 × 45), 8 ft | 2 | Same merchant, or Hardware City | 40 | Found S$20 each |
| 5 | Green needle-punch exhibition carpet, 2 m wide, about 4 mm thick, with a fire-test certificate if they have one | 3 m length (6 m²); or the 30 m roll for the whole course | The Mill International, Sunyau Expo, or Lazada | 15–40 (roll 150–300) | Estimate |
| 6 | 4-inch (100 mm) uPVC drainage pipe, **110 mm outside diameter** | at least 300 mm; an offcut is fine | Hardware or plumbing shop | 10–30 | Estimate |
| 7 | Hole saw 111 mm (or 110 mm), with arbor and pilot drill | 1 | Hardware shop | 35–60 | Estimate |
| 8 | EVA foam, high density: 3 mm and 10 mm | 0.5 m of each | Carousell (Buangkok) or a craft shop | 13 | Found |
| 9 | PVA wood glue, 1 kg tubs | 2 | Hardware shop | 15–20 | Estimate |
| 10 | Construction adhesive, 1 cartridge, plus a cartridge gun | 1 + 1 | Hardware shop | 15–20 | Estimate |
| 11 | Contact adhesive, small tin (for the EVA pads) | 1 | Hardware shop | 5–10 | Estimate |
| 12 | Countersunk wood screws: 3.5 × 20, 3.5 × 30, 3.5 × 40, 4.0 × 45, 3.5 × 70 | a box (100–200) of each | Hardware shop | 45 | Found S$9 a box |
| 13 | Hardwood dowels, 10 mm diameter: a 1 m rod, or a pack of 10 × 40 | 1 | Hardware shop | 5 | Estimate |
| 14 | Staples for the staple gun, 10 mm (T50 type or whatever fits your gun) | 1 box | Hardware shop | 5 | Estimate |
| 15 | Double-sided carpet tape, 48–50 mm wide | 2 rolls of 10 m | Hardware shop | 20 | Estimate |
| 16 | Nippon Vinilex 5000, 5 L, tinted **dark charcoal grey** | 1 | Hardware shop with a tinting machine | 73 | Found |
| 17 | Nippon Vinilex 5000, 5 L, **white** | 1 | Hardware shop | 73 | Found |
| 18 | Acrylic emulsion, 1 L each: light golden-brown (bun), mustard yellow, tomato red | 3 | Hardware shop | 45–75 | Estimate |
| 19 | Mini rollers (100 mm) with 2 trays, brushes 25 and 50 mm, masking tape, sandpaper 80/120/180, wood filler | 1 lot | Hardware shop | 40 | Estimate |
| 20 | PPE: safety glasses ×4, ear defenders ×2, dust masks ×10, work gloves ×4 | 1 lot | Hardware shop | 40 | Estimate |
| 21 | Filament: 1 kg white PETG, 1 kg PLA (any colour), sized for your printer | 2 spools | Carousell, Lazada or RS | 30–140 | Found range |
| 22 | A3 colour print of the sign, laminated | 1 | Print shop | 6 | Estimate |

### B.4 Borrow these tools

| Tool | Notes |
|---|---|
| Table saw with a rip fence, and a fine plywood blade (60+ teeth) | Only needed if the merchant doesn't rip the sheets |
| Mitre saw (sliding if possible) | For every cross-cut and the 14° mitres |
| Jigsaw, with fine wood blades | Cart face, lids, cap notches, scribing |
| 3–4 cordless drill-drivers, with spare batteries | Drill bits 2.5, 3.0 and 10 mm; a countersink bit; a Phillips/Pozi driver bit |
| Random-orbit sander | |
| 8 clamps, 300 mm or longer | |
| 2 m straightedge (an aluminium level is fine), a try square, 2 tape measures, a pencil, a utility knife with spare blades | |
| Staple gun | Takes the staples in B.3 #14 |
| Vernier calipers | To check the strip gauges and measure the carpet |
| A luggage scale | For test 8 |
| A phone that films slow motion (240 fps) | For test 6 |
| Two trestles and a long board (the paint bench) | |
| A 3D printer and slicer (PrusaSlicer, Bambu Studio, Cura or similar) | Bed at least 220 × 220 mm |

---

## C. Friday evening: prepare

### C.1 Print the jigs (PO, start tonight)

1. Install OpenSCAD (free, openscad.org) if you'll change any part. The ready STL files are in `archive/pilot/print/stl/`.
2. Print in this order. Settings: 0.2 mm layers, 3 walls, 15% infill, unless stated. Lay each part flat on the bed the way the STL comes; no supports are needed.
   - [ ] `strip_gauge_55.stl`, `strip_gauge_60.stl`, `strip_gauge_104.stl`, `strip_gauge_171.stl`, `strip_gauge_45.stl` (PLA)
   - [ ] `dowel_guide_L.stl` and `dowel_guide_R.stl` (PETG, 4 walls, 30% infill)
   - [ ] `mitre_square_14.stl` (PLA)
   - [ ] `stimp_ramp.stl` (PLA, 10% infill; overnight)
   - [ ] `cup_bridge.stl` and `cup_rod.stl` (PLA)
   - [ ] `tee_knife_ring.stl` (PLA)
3. **Check:** measure each strip gauge's two slot widths with calipers. For the 55 gauge, the mouth must be 55.4–55.6 and the inner slot 54.4–54.6. If a slot is too narrow, sand it; if too wide, reprint at 99.5% scale.
4. After the carpet arrives, measure its thickness (C.3), then print the course parts in PETG (white for boots and covers): `tee_insert.stl`, `tee_insert_J.stl`, 2 × `rail_end_boot.stl`, 2 × `corner_cover.stl`. Print `clock_1159.stl` (black, changing to white at 3 mm height) and `number_badge_8.stl` (same colour change).

### C.2 The workshop

You need:
- a covered room with at least 6 × 4 m of clear, flat floor
- a 3 × 2 m saw area with space for 2.5 m strips on both sides of the saw
- the paint bench
- power on an RCD
- ventilation for paint

### C.3 Measure the carpet (as soon as you have a piece)

1. Cut a 100 × 100 sample. Press it lightly between the calipers' jaws and read the thickness: ____ mm (expected 3–5).
2. If it isn't 4.0, open `archive/pilot/print/pilot-parts.scad`, set `carpet = ` to your reading, and re-export the two tee inserts (`python3 archive/tools/make_pilot_prints.py`).
3. Write the reading here, because it sets the cup sleeve length in step F.6. Sleeve length = 66 + carpet thickness = ____ mm.

### C.4 Check the flat floor (LB)

1. Choose a patch about 3 × 2 m where the modules will be built.
2. Lay the 2 m straightedge on the floor in six positions: three along, three across, and corner to corner.
3. **Check:** nowhere may you slide a 2 mm drill bit under the straightedge. If you can, choose another patch. The rails are set from this floor (step D.8), so a hump here becomes a hump in the rail.
4. Mark the patch with masking tape. Build every module on this patch, and nowhere else.

---

## D. Saturday: session 1

### D.1 Unload and sort (everyone, 15 min)

1. Lay the plywood, or the strips if the merchant ripped them, flat on bearers (offcuts across the floor every 600 mm). Never stand strips on edge: they bow.
2. If the merchant ripped them, check every strip with its gauge now (step D.2, point 6). Set aside any that fail; ask the merchant to replace them, or use them for the shortest parts.

### D.2 Rip the strips (LB and H1, only if the merchant didn't; about 3 hours)

1. Fit the fine plywood blade. Set the blade to stick out 10 mm above the plywood.
2. Rip in this order, so each fence setting is used once: **900** (the D1 and D2 deck strips from P1 and P2), then **55**, **171**, **104**, **60**, **45**, **30**, **150**, **317**. Sheet 2 shows which sheet each strip comes from.
3. A full sheet needs two people: LB pushes, and H1 supports the outfeed side at the same height (roller stands or a second table). Rip the 900 strips with the 900 piece on the outside of the blade and the narrow offcut between the blade and the fence, or with a circular saw and a clamped straight-edge guide if your fence won't reach.
4. For each width: set the fence, rip a 300 mm offcut, check it with the gauge, adjust, check again, then rip every strip of that width before changing the fence.
5. Pencil the width on each strip as it comes off.
6. **Check:** test every 55, 60, 104, 171 and 45 strip with its gauge at both ends and in the middle. Each must enter the wide mouth and stop at the step. Set aside any strip that fails anywhere.
7. Log the time per sheet.

### D.3 Cross-cut to length (LB, about 1.5 hours)

1. Set a stop block on the mitre saw for each length, and cut every piece of that length in one go. The lengths and quantities are in `archive/pilot/hole8-cutlist.csv` and on sheet 2.
2. Cut square ends on everything except the bank boards and channel walls (step D.6). Leave the LID blank (from P2) as a 1215 × 900 rectangle.
3. Rip TF (924 long, from a 171 strip) down to **67** wide.
4. Pencil the part ID on each piece, and stack the pieces by part.
5. **Check:** count the pieces against the cut list (34 lines). Measure one piece of each length: within ±1 mm.

### D.4 Make the jig J1 story stick (H2, 10 min)

1. Take J1 (55 × 2440). On one face, measured from one end, mark **18, 813, 1627, 2422** and label the face "M1". 813 and 1627 are the cross-rib centres; 18 and 2422 are the screw lines over the end ribs.
2. On the other face, mark **18, 606, 1197** and label it "M2".
3. On a 900 offcut, mark **6, 18, 300, 600, 882, 894** from one end and label it "long ribs". 300 and 600 are the single long ribs' centres; 6, 18, 882 and 894 are the centres of each layer of the doubled edge ribs.

### D.5 Double up the edge and end ribs (H2 and H3, 30 min)

1. **Edge rib pairs.** For each module, glue two long ribs face to face (M1: two pairs of R1; M2: two pairs of R2). Align the ends and both long edges flush. Screw them together from one face with 3.5 × 20 every 300, all **30 from the bottom edge** (the rail screws in D.10 go in at 15 and 45, so they miss these). Mark the screwed face "OUT".
2. **End rib pairs.** Make four pairs of E (900): glue face to face and screw from one face with 3.5 × 20 at 50, 250, 450, 650 and 850 along the rib, all **40 from the bottom edge**. **Don't screw at 150 or 750**: the dowels go there. Mark the screwed face "OUT".
3. **Check:** each pair is 24 thick (±0.5), and its two layers are flush along the bottom edge. The bottom edge becomes R0, so a step there means a step in the deck.

### D.6 Laminate the bank boards, channel walls and tee rail (H3, 30 min, then leave them)

1. **Bank boards.** Glue two B1 (747) face to face, and screw from one face with 3.5 × 20 every 150, alternating 25 and 80 from the bottom edge. Mark that face "BACK". Make 2 bank boards.
2. **Channel walls.** The same with two B2 (555). Make 2 channel walls.
3. **Tee rail.** Glue two T (900) face to face and clamp every 150. No screws: both faces show. Leave it clamped until Sunday.
4. **Check:** on all five pieces, the bottom edges are flush (lay them on the flat floor: no rocking).

### D.7 Build the M1 deck (LB and H2, about 1.5 hours)

1. **Lay out the frame** on the flat floor, every rib standing on its 12 mm edge:
   - End rib pairs across both ends of a 2440 × 900 rectangle, "OUT" faces outward.
   - Edge rib pairs (R1 pairs) between the end rib pairs, along both long sides, "OUT" faces outward.
   - The two single R1 between the end ribs, centred at z 300 and z 600 (use the "long ribs" offcut to mark the positions on both end ribs).
2. **Fix the long ribs to the end ribs.** For each long-rib end: glue the end, drill a 2.5 mm pilot through the end rib pair into the long rib's end, 27 above R0 on the rib's centre, and drive a 3.5 × 40. For each edge pair, drive two screws, one into each layer (at z 6 and z 18; at the right edge, z 882 and z 894).
3. **Check:** the frame is 2440 × 900 outside (±1). Both diagonals measure 2600 and match within 2 mm. Push the frame square if they don't.
4. **Cross pieces.** Using J1's "M1" face, mark the cross-rib centres 813 and 1627 on all four long ribs. Fit X1 (270) in the outer bays (between the edge pair and the z 300 rib, and between the z 600 rib and the right edge pair) and X2 (288) in the middle bay, centred on the marks. Glue both ends, then drive one 3.5 × 40 through the neighbouring long rib into each end of each cross piece, 27 above R0.
5. **Glue the top on.** Run a bead of glue along the top edge of every rib. Lay D1 on top, **best face up**, and push it until all four edges are flush with the frame's outside faces. Check the flushness with a fingertip all round.
6. **Mark the screw lines on the top** with a pencil and the straightedge:
   - Along the length, at z **18, 300, 600, 882**.
   - Across the width, at x **18, 813, 1627, 2422**.
   - The 18 and 882 lines fall on the inner layer of each doubled rib. Never screw into the glue line between the two layers: it splits them apart.
7. **Screw the top down:** 3.5 × 30 on every line, every 200, starting 50 from each end. Drill each pilot through the top into the rib, centred on the line, then countersink. Where two lines cross, use one screw.
8. **Check:** lay the 2 m straightedge along the deck in three places and across it in four places. No gap may be over 1 mm. If a joint stands proud, sand it with 80 grit until the straightedge sits flat. Wipe off all glue squeeze-out.
9. Pencil "M1, TEE END" on the tee-end edge and "M1, JOINT END" on the other end.

### D.8 Build the M2 deck (H1 and H2, about 1 hour)

Repeat D.7 with M2's parts:
- the frame is 1215 × 900; its diagonals measure 1517
- the long ribs are R2 (1167)
- one cross-rib line at x 606 (centre), with two X1 and one X2
- the screw lines across are at x **18, 606, 1197**, and along the length at z 18, 300, 600 and 882 as on M1
- pencil "M2, JOINT END" and "M2, FAR END"

### D.9 Cut the cup hole in M2 (LB, 15 min)

1. On M2's top, mark the cup centre: **970 from the joint-end edge, 450 from the left edge**. Check it: it must be 245 from the far-end edge.
2. First test the hole saw on a 12 mm offcut. The pipe must push into the test hole by hand or with light taps. If it's loose, the adhesive will fill a gap of up to 1 mm. If it's too tight, sand the hole later.
3. Drill M2's hole from the top, keeping the drill vertical; H1 watches from two sides. The hole saw exits into an empty bay (no rib under it).
4. **Check:** the hole is clear of all ribs. Look underneath: there's no rib within 30 mm of the hole's edge.

### D.10 Fix the rails (LB and H1, about 1.5 hours)

The modules stand **directly on the flat floor** for this step: no pads yet. Each rail stands on the floor while it's fixed, so the rail's bottom is the rib's bottom. That's what makes every rail top exactly R0 + 171.

1. **M1 side rails (RL1, 2440).**
   - Stand a rail on the floor against M1's left long side, its inside face against the edge rib pair and the edge of the plywood top. Its ends must be flush with both module ends: check with a block held across each end.
   - Take it away. Run a glue bead on the edge rib pair's outside face, and a thin bead on the plywood top's edge. Put the rail back.
   - Drill pilots through the rail into the rib pair and drive 3.5 × 40 screws in **two rows, 15 and 45 above the floor**, each row every 200, the rows staggered so there's a screw every 100. Start 50 from each end. Countersink.
   - Repeat on the right side.
2. **M1 tee-end fascia (TF, 924 × 67).** Stand it on the floor across the tee end, covering the end rib pair and the ends of both side rails; its ends are flush with the side rails' outside faces. Glue it to the end rib pair, and screw with 3.5 × 30 every 200, starting 50 from one end, **15 above the floor** (this misses the rib screws at 27 and 40).
   - **Check:** the fascia's top edge is flush with the plywood top's surface. If it stands proud, plane or sand it.
3. **M2 side rails (RL2, 1215).** The same as M1: ends flush with both module ends.
4. **M2 end rail (RE, 924).** Stand it across the far end, covering the end rib pair and the side rails' ends; its ends are flush with the side rails' outside faces. Glue and screw in two rows as in point 1.
5. **Check, on every rail:**
   - The top is R0 + 171 everywhere (measure at the ends and in the middle; ±1).
   - The rail stands vertical (try square on the deck).
   - No screw tip comes through anywhere.
   - Fill the screw holes on the outside faces with wood filler.

### D.11 Sand everything that will be painted (H2 and H3)

1. With 120 grit, sand the outside faces, top edges and ends of all rails, the fascia, all caps (C1, C2, CE, CB), the bank boards and channel walls (play face and top edge only), the foot plates FP, the sign backing SB, and the 2"×2" uprights and post.
2. Round every exposed edge and corner to about 2 mm radius with the sander.
3. Sand the filler flush.
4. **Check:** no splinter catches a cotton rag drawn along any sanded edge.

### D.12 Paint, first coats (H2 and H3)

Thin the first coat of each colour with 10% water; use the second coat straight.

1. Caps C1, C2, CE, CB on the paint bench: **white**, all faces.
2. Rails, the fascia and the end rail on the modules: **charcoal** on the outside faces, top edges and ends, and on the inside faces above the plywood. Wipe any drips off the plywood top at once, because the carpet tape must stick there.
3. Foot plates FP, sign backing SB, the 2"×2" uprights and post, splice plates SP: **charcoal**, all faces.
4. Recoat after 2 hours, or as the tin says, if the session still has time; otherwise on Sunday.

**Freeze point 1 (end of Saturday).** The LB writes in the log whether the strip widths, the rib height and the deck method all passed their checks. If they did, a second crew may start ripping and painting strips for the other nine holes on Monday.

---

## E. Sunday afternoon: session 1b

### E.1 Second coats (H3, 30 min)

1. Second coat on everything painted in D.12. Caps get a third coat if the plywood grain still shows through.

### E.2 Fix the bank boards and channel walls on M2 (LB and H1, about 1 hour)

1. **Mark the play-face lines** on M2's plywood top in pencil, with a tape and the straightedge. All x values are from M2's joint-end edge; z from the left rail's inside face.
   - Left: from (x 0, z 0) to (x 660, z 350), then straight on to (x 1215, z 350).
   - Right: from (x 0, z 900) to (x 660, z 550), then straight on to (x 1215, z 550).
   - Hatch the rail side of each line: that's where the boards stand.
2. **Cut the kink mitres.** Set the mitre saw to **14°**. On one end of each bank board and one end of each channel wall, cut the mitre so that the face marked **BACK is 6 mm shorter** than the play face at that end. Check the cut with the printed 14° mitre square.
3. **Scribe the bank boards' rail ends.**
   - Stand each bank board on its line, play face exactly on the line and its mitred end at the kink point (660, 350). Its square end then overlaps the rail.
   - Pencil along the rail's inside face onto the board's top and bottom edges.
   - Cut on the waste side with the jigsaw and sand to the line. The board then fits against the rail with no gap.
4. **Square the channel walls' far ends.** Check that each wall reaches from the kink to the end rail's inside face. Its play face should be 555 long; trim the square end if needed.
5. **Fix the left bank board.**
   - Glue its bottom edge, its rail end and its mitre face. Stand it on its line, play face on the line, then check it's vertical with the try square.
   - Drill 2.5 mm pilots and drive 3.5 × 40 **toe-screws** from the BACK face, entering 15 above the plywood and angled 45° down toward the play face, every 150, starting 40 from each end.
   - Fix the left channel wall the same way, glued to the bank board at the mitre. Drive one 3.5 × 40 across the mitre from the back.
   - Repeat on the right.
6. **Check:** each play face is exactly on its line. Measured at the kink and at the far end, the channel is 200 (±1) between the two play faces. Nothing rocks when you push the top of a board.
7. **Lid supports (LS).**
   - Stand the two 326 pieces at x 940, square to the rail, one on each side, spanning from the rail's inside face to the channel wall's back.
   - Stand the two 210 pieces at x 460, from the rail to the bank board's back.
   - Glue their bottom edges and the ends that touch the rail, and drive two toe-screws (3.5 × 40) into each.
   - **Check:** each support's top is flush with the rail top (straightedge across).
8. **Ledgers (LG).**
   - Glue a ledger to each side rail's inside face in the lid zone: from where the bank board meets the rail to the end rail, top edge **flush with the rail top**. Cut it to fit (about 1160).
   - Glue one to the end rail's inside face on each side, from the side ledger to the channel wall's back (about 315).
   - Screw each with 3.5 × 20 every 200. These screws can't come through the rail: 12 + 12 = 24 is more than 20.
9. Paint the play faces and top edges of the bank boards and channel walls **bun brown**. Leave the backs, supports and ledgers bare.

### E.3 Cut the lids (H2, 30 min)

1. On the LID blank (1215 × 900), mark the same two lines as on M2's top: x from one short edge, z from one long edge, the same numbers as E.2.1. Mark that short edge "JOINT END".
2. Cut along both lines with the jigsaw, on the funnel side of each line, so the line stays on the lid. The two outside pieces are the lids; keep the middle piece as the carpet template (F.5).
3. Cut each lid's pointed tip off square at x 60.
4. Dry-fit each lid on M2. It rests on the ledgers, the supports and the board tops. Its funnel edge must line up with the board's play face, with no overhang into the funnel. Plane or sand to fit. Mark each lid "L" or "R".
5. Sand the lids, then paint the top and edges **bun brown** (two coats). On Tuesday the AL adds a mustard-yellow zigzag along each lid.

### E.4 Build the cart (H1, H2 and AL, about 1.5 hours)

All cart heights are measured **from the bottom end of the uprights**, called U0. When the cart is in place, U0 is at the same level as R0.

1. **Draw the face** on the 3 mm sheet. It's one piece, 1038 wide × 900 tall. Measure heights from the bottom edge and widths from the left edge:
   - Bottom-left notch: 69 wide × 120 high. Bottom-right notch: the same.
   - Opening: from 259 to 479 across, 120 high from the bottom edge.
   - Body: full width up to 650.
   - Top band 650–900: the AL draws a hot dog (bun and sausage) inside the 1038 width, reaching no higher than 900.
2. **Cut the face** with the jigsaw and a fine blade, cutting slowly over masking tape stuck on the line (it stops splinters).
3. **Mark the uprights.** On each 970 upright, mark the bottom edges of the four cross members, measured from the bottom end: **192, 450, 677, 900**.
4. **Frame.**
   - Lay the two uprights on the floor, parallel, with their outside faces **1038 apart** and their bottom ends level (check with the try square).
   - Lay the four FC strips (1038) across both uprights at the marks, with their ends flush with the uprights' outside faces. Glue each crossing and drive two 3.5 × 40 screws.
   - **Check:** the diagonals of the frame match within 2 mm.
5. **Fix the face.** Run glue along the four FCs. Lay the face on them, with its side edges flush with the uprights' outside faces and **its bottom edge 72 above the uprights' bottom ends**. Then the notch tops line up with FC1's bottom edge. Staple through the face into the FCs every 100.
6. **Small strips on the back of the face.** Turn the cart face down onto cardboard. Glue these to the back of the face, in the same layer as the FCs, and weigh them down for 30 minutes. Positions are measured across the face from its left edge (as seen from the front), and up from its bottom edge:
   - Opening sides FO (120 long, standing upright): from 214 to 259 and from 479 to 524 across; each runs from the face's bottom edge up to FC1.
   - Bottom members FB (lying along the bottom edge): the 145 piece from 69 to 214 across, and the 445 piece from 524 to 969 across, their bottom edges flush with the face's bottom edge.

   Turn the cart face up and staple through the face into each strip every 50.
7. **Foot plates.** Each upright gets a 300 FP on its **side that faces the middle of the cart**. That's the side that will face the rail when the cart is in place.
   - The plate stands upright, its 300 length running front to back (along the hole). It's centred on the upright, so about 128 sticks out in front of the upright (toward the tee, through the face's bottom notch) and about 127 behind it. Its bottom edge is flush with the upright's bottom end.
   - Glue it, then screw from the plate's outer side into the upright with four 3.5 × 40, two above two, inside the 45 mm where plate and upright overlap. Countersink them flush, because this side sits flat against the rail.
   - The face's bottom notches leave room for the plates.
8. **Paint.** AL: white base coat on the face's front, then the artwork: "HOT DOGS", the pun sign "Relish the Moment", mustard and ketchup. No real brand names or logos. Paint the back of the face and the frame charcoal; players walking round the hole see it.
9. **Sign post.** Glue and screw the 250 FP to the 1300 post the same way: plate upright, its 250 length along the hole, bottom edges flush. The plate isn't centred here: one end sticks out 100 beyond the post. That end goes at the tee end, so the post sits at x 100–145 when the plate's end lines up with the rail's tee end.

---

## F. Monday evening: session 2

### F.1 EVA pads (H2 and H3, 30 min)

1. Cut 3 mm EVA pads 25 × 50: 30 for M1 and 22 for M2, plus 3 for the cart uprights and the sign post.
2. Turn M1 upside down onto cardboard (two people). It rests on the rail tops.
3. With contact adhesive (both surfaces, wait until touch-dry, then press), fix a pad on the bottom of:
   - every crossing of the long ribs with the end and cross ribs (16)
   - the edge rib pairs midway between crossings (6)
   - the end rib pairs at z 150, 450 and 750 (6)
4. Repeat on M2: the 12 crossings, the edge pairs at x 300 and 900 (4), and the end rib pairs at z 150, 450 and 750 (6).
5. Glue one pad under each cart upright and under the sign post.
6. Turn both modules back onto the flat floor.
7. **Check:** each module stands without rocking: press each corner in turn.

### F.2 Drill the joint (LB, 30 min)

1. Stand M1 and M2 on their pads on the flat floor, with their joint ends facing each other about 1 m apart.
2. At M1's joint end:
   - Put a dowel guide against the end ribs at the left rail: base flat on the floor, lip hooked round the **outside face** of the rail. Only one of the two printed guides fits this way at each rail.
   - Put a tape flag on the 10 mm drill bit **57 mm** from its tip. Drill through the guide into the end rib until the flag touches the guide.
   - Repeat at the right rail with the other guide.
3. Repeat both holes at M2's joint end.
4. Glue two 10 × 40 dowels into M1's holes: tap each in until it bottoms (18 should stick out), then wipe off the glue. Round the dowel tips with sandpaper. **Put no glue in M2's holes.**
5. **Check (once the glue has set, about 30 min):**
   - Slide M2 onto the dowels until the ends meet. There must be no gap at the joint.
   - The plywood tops are flush (fingertip) and the rail tops are flush.
   - If the tops are out by more than 0.5 mm, a hole is off. Plug it with a glued dowel, sand it flush, and re-drill with the guide.

### F.3 Splice plates (H1, 15 min)

1. With the modules joined, hold an SP (300 × 104) on the outside face of each rail, centred on the joint, its bottom edge flush with the rail bottom.
2. Glue it to M1's rail only. Screw two 3.5 × 20 into M1's rail, 100 from the joint at 30 and 75 above R0. Screw two more into M2's rail at the same positions, **without glue**.
3. **Check:** the plate is flat against both rails, and no screw tip shows on the rails' inside faces.

### F.4 Tee rail (H1, 20 min)

1. Unclamp the tee rail. Sand both top edges round (about 6 mm radius) and paint it white (two coats; if you're short of time, before Sunday's session ends).
2. Stand it on M1's plywood top across the tee end, over the end rib pair, exactly x 0 to 24. It fits between the side rails' inside faces. Glue the bottom edge.
3. Drill 2.5 mm pilots and drive three 3.5 × 70 screws vertically down through the tee rail into the end rib's inner layer, at **x 18**, and z 150, 450 and 750. Countersink deep, fill and touch up with white.
4. **Check:** the tee rail doesn't move when kicked, and its ends touch the side rails.

### F.5 Carpet (LB and H2, about 1 hour)

The paint on the rails and boards must be dry (Saturday's or Sunday's coats are).

1. Vacuum both plywood tops. The tape won't stick to dust.
2. Cut from the roll: piece A, 940 × 2450 (for M1), and piece B, 940 × 1240 (for M2). Both are oversize on purpose.
3. **M1 tape.** Stick double-sided carpet tape on the plywood:
   - along both rails, 5 mm from the rail
   - along the tee rail
   - along the joint end, 5 mm from the edge
   - across the full width at x 800 and x 1600

   Leave the backing paper on.
4. **M1 carpet.**
   - Lay piece A on M1, butted against the tee rail, overlapping the rails and the joint end.
   - Peel the backing from the tee-rail tape and press the carpet down. Working toward the joint end, peel the rest and smooth the carpet flat with your palms from the centre outward.
   - **Trim** along each rail: hold the knife vertical against the rail face, blade down, and cut in one long stroke. Trim the joint end flush with the plywood edge, cutting against the straightedge laid on top.
5. **M2 carpet.**
   - Lay the funnel template (the middle piece from E.3) on piece B and trace round it with chalk **20 mm outside** the template. Cut on the chalk line.
   - Stick tape along the boards' and channel walls' play faces (5 mm off), along the end rail inside the channel, along the joint end, across at x 300, and in a ring of short pieces 20 mm round the cup hole.
   - Lay the carpet, press it into each corner against the boards, and trim along each board, wall and rail as in point 4.
6. **Check:**
   - No wrinkles or bubbles: lay the 2 m straightedge on the carpet; nothing should lift it.
   - The carpet edges touch the rails and boards all round, with no gap wider than 1 mm.
   - At the joint, with the modules together, the two carpet edges meet with no gap or ridge.

### F.6 The cup (LB, 30 min, then 24 hours to set)

1. **Cut the sleeve.** Mark the pipe at the sleeve length from step C.3 (66 + carpet thickness, normally **70**) by wrapping a strip of paper round the pipe as a square guide. Cut on the mitre saw, slowly, or with a hacksaw. Sand both ends flat and remove the burrs.
   - **Check:** measure the length in three places round the pipe: all within ±0.5 of the target.
2. **Base.** Cut a 120 × 120 square of 3 mm plywood. Glue one end of the sleeve onto its centre with construction adhesive. Let it set for 30 min.
3. **Foam.** Draw round the outside of the pipe on the 10 mm EVA. Cut 3–4 mm inside the line with scissors, so the disc is about 103 across. Push it down inside the sleeve onto the base.
4. **Open the carpet.** From above, feel for the hole through the carpet. Push the knife tip through at the centre and cut a cross. Then run the blade round the inside edge of the plywood hole, holding the blade against the plywood edge. Lift out the carpet disc.
5. **Dry fit.**
   - With two people, tip M2 onto its long side. From underneath, push the sleeve about 10 mm up into the hole.
   - Stand M2 back on its pads on the flat floor. The base square lands on the floor, and the deck slides down over the sleeve until the pads touch the floor.
   - **Check:** the sleeve's rim is **0.5–1.5 mm below the carpet top**. Lay the straightedge across the hole: it mustn't touch the rim, and a fingernail just catches the rim. If the rim is too high, sand the sleeve's bottom shorter (take the base off first) and try again. If it's too low, glue a layer of 1 mm card under the base.
6. **Glue.** Tip M2 again. From underneath, run a bead of construction adhesive round the sleeve where it meets the underside of the plywood top, so none reaches the carpet. Stand M2 back on the floor and don't move it for 24 hours.
7. **Check (with the printed cup gauge):** lay the bridge across the cup, drop the rod through onto the foam, and look at the bridge's top face: it must sit between the rod's two rings (depth 60–68).

### F.7 Caps (H1 and H3, about 45 min)

1. **Notch the C1 caps (M1) before fixing them.** The cart uprights pass through the notches.
   - On **both** C1: cut a notch starting **1610** from the cap's tee end, as long as the upright's actual width plus 4 (normally 49), and **37** deep from the cap's outer edge (the 60 mm cap keeps 23 over the lane side).
   - On the **left** C1 only, cut a second notch starting **98** from the tee end, as long as the sign post's width plus 4, and 37 deep, for the sign post.
   - Cut with the jigsaw and touch up the cut edges with white.
2. **Fix the caps.**
   - M1: C1 from the tee end (x 0) to x 2290.
   - M2: C2 from 150 from the joint end to the far end.
   - M2's far end: CE (1020) across the end rail, its ends flush with the side caps' outer edges; the side caps' ends butt against its inside edge.

   For every cap:
   - Run a bead of construction adhesive along the rail top.
   - Lay the cap on with **its inside edge flush with the rail's inside face**; hold a flat offcut against the inside face to check.
   - Drill pilots 6 from the cap's inside edge, which puts them over the centre of the rail, every 300, starting 50 from each end. Drive 3.5 × 30, countersunk 1 mm below the surface.
   - Fill the holes, sand them flush and touch up with white.
3. **Check:**
   - Every cap's inside edge is flush with its rail (fingertip).
   - The cap tops are level with each other at the joint and the corners.
   - Each notch sits exactly over the place where the upright or post will pass.

**Freeze point 2 (end of Monday).** Carpet, rails, caps, cup and joint are proven if every Check passed. From Tuesday or Wednesday, the plain modules of holes 4, 3, 2 and 5 may be built by the station owners.

---

## G. Tuesday evening: session 3

### G.1 Lids (H2, 30 min)

1. The AL paints the mustard zigzag on each lid (masking tape for clean edges) and leaves it to dry for 30 min.
2. Lay each lid on M2. Drill pilots and drive 3.5 × 30, countersunk:
   - into the board tops, 12 from the lid's funnel edge, every 200
   - into the ledgers, 6 from the lid's outer edges, every 200
   - into each support, one screw

   Fill the holes and touch up the paint.
3. **Check:** the lid's funnel edge is flush with the board's play face, with no lip and no gap. The lid top is flush with the caps. Pressing hard on the middle of each lid, nothing moves.

### G.2 Mount the cart (LB and H1, 20 min)

1. With M1 on its pads, lower the cart in from above, face toward the tee, so the uprights pass down through the cap notches. Each foot plate then sits flat against a rail's outside face, and each upright stands on its pad on the floor.
2. **Check:** the face's bottom edge inside the lane sits **about 1 mm above the carpet**: a 1 mm drill bit slides under it, a 3 mm one doesn't. If it touches, sand the face's bottom edge. If the gap is over 3 mm, add a second EVA pad under each upright.
3. With 3 mm pilots, drive four 4.0 × 45 screws through each foot plate and the rail into the edge rib, at **25 from each end of the plate and 15 and 45 above R0**. If a pilot hits an existing rail screw, move it 20 along.
4. Fix the 11:59 clock on the cart's face over FC2, with two 3.5 × 20 through its holes.
5. The squeeze bottles are optional decor and can wait: the AL decides where they go, glued to the face standing on a small 45 × 12 offcut shelf screwed through the face into FC2.

### G.3 Mount the sign (H3, 20 min)

1. Stick the laminated A3 sign on the sign backing (SB 440 × 317) with construction adhesive dots, centred, with 10 mm of charcoal border showing.
2. Screw the backing to the outside face of the sign post (the face toward the walkway) with two 3.5 × 40, centred on the post, its bottom edge **850 above the post's bottom end**.
3. Lower the post through the left cap notch at the tee end and fix its foot plate to the rail like the cart's: four 4.0 × 45 at x 25 and x 225, 15 and 45 above R0.
4. Fix the number badge on the post's outside face, centred 1235 above the post's bottom end, with two 3.5 × 20.

### G.4 Printed parts (H2, 20 min)

1. **Tee inserts.**
   - Mark the adult tee centre at **x 300, z 450**, measured from the tee rail's outside face and the left rail's inside face. Mark the junior tee centre at **x 1100, z 300**.
   - Centre the knife ring on each mark, cut round its inside edge through the carpet, and lift out the disc.
   - Glue the insert to the plywood with a thin layer of construction adhesive, J on the junior one.
   - **Check:** each insert is flush with the carpet top (fingertip; ±0.5).
2. **Rail end boots.** Slip one over the tee-end end of each side rail and cap, and glue it with construction adhesive.
3. **Corner covers.** At each far-end corner, glue a cover over the joint between the side cap and the end cap (construction adhesive). Hold it with masking tape until it sets.

### G.5 The bridging caps (H1, 10 min)

1. With the modules joined, lay a CB (300) on each rail across the joint, inside edge flush. Screw two 3.5 × 30 into each module's rail top (four per cap), countersunk. These come off at pack-down.

Then do the ten tests (part H).

---

## H. The ten tests (Tuesday night, about 1.5 hours)

Write every result in the log. A test that fails gets a fix and a re-test before the freeze.

| # | Test | How, exactly | Pass |
|---|---|---|---|
| 1 | Flat | 2 m straightedge on the carpet: three positions along each module, four across. Then roll a ball slowly (it should take about 5 s) down the middle of each module. | No gap over 1 mm; the ball runs straight, drifting less than 50 mm over M1 |
| 2 | Stand | An adult walks the full length of the deck, stepping everywhere. | No creak, no visible dip |
| 3 | Kick | A firm kick (shoe side, not toe) at the top of each rail, each bank board and the cart's face. | Nothing moves; no cap or screw loosens |
| 4 | Joint | Run a fingernail across the joint at three places. Roll a slow ball across it. | Nothing catches; the ball doesn't hop or turn |
| 5 | Cup | (a) Cup gauge. (b) Place a ball touching the rim's edge. (c) Putt straight over the cup at about 1.2 m/s (a ball that would roll about 1.2 m past it). (d) Lift a ball out. | (a) 60–68; (b) it stays in; (c) it drops; (d) easy with fingers |
| 6 | Speed | Put the printed Stimp ramp on M1's carpet at x 400, pointing toward the cart. Put tape marks on the carpet **200 and 400** from the ramp's exit. Hold a card in the slot, set a ball above it, and pull the card straight up. Film the run at 240 fps. Do it 10 times. For each run, find from the video the time *t* (s) between the marks, then measure the total roll-out *D* (m) from the exit. | Speed at 300: *v* = 0.2 ÷ *t*. Drag = *v*² ÷ (2 × (*D* − 0.3)) m/s². Average the 10 runs and compare with doc 22's 0.6. If the average is under 0.45, the carpet is fast: report it before hole 9 is built (doc 23 section 6) |
| 7 | Bank rebound | Lift M2's left lid. From the joint end, launch balls from the Stimp ramp at the left bank board at three angles. Mark on the carpet with chalk where each ball leaves. | Note the real exit angles against a mirror bounce (angle in = angle out); holes 5 and 2 are aimed from this |
| 8 | Cart | Hook the luggage scale on the top of the cart's face and pull toward the cup until it reads **15 kg**. Then roll 10 balls at the foot of the cart away from the opening. | The top moves less than 10 mm and springs back, with no creak at the foot plates; no ball goes under the cart or sticks in the opening |
| 9 | Pace | Three groups of four players, one with children, each play the hole; time each group from the first putt to the last ball out. | Each group finishes within 2.5 min; children use the junior tee and get through the opening within 3 putts |
| 10 | Carry | Undo the 4 splice-plate screws into M2 and the bridging caps; slide M2 off. Two people carry each module 20 m. Lift the cart out (8 screws) and back in. | Comfortable; the modules stack rail on rail without touching the carpet; the cart drops back in and sits square |

Also walk round the hole and write down everything that looks messy: carpet edges, paint runs, gaps at caps, filler marks. The fix list goes in part K.

---

## I. Taking it apart, carrying and storing it

1. Undo, in order:
   - the two bridging caps (4 screws each)
   - the splice-plate screws into M2 (2 each side)
   - the cart (8 foot-plate screws; lift it out)
   - the sign post (4 screws)
2. Slide M2 off the dowels.
3. Carry each module with two people, holding the rails, never the caps. Stack modules rail on rail with an offcut between the caps. Never stack anything on the carpet.
4. Carry the cart upright or face up; never lean anything on its face.
5. Store everything flat, indoors, off the floor.
6. Put the screws in a labelled bag taped to M1's underside.

## J. If something goes wrong

| Problem | Do this |
|---|---|
| A strip fails its gauge | Use it for the shortest parts of that width (X1, X2, FO), or re-rip it narrower for another part. Never use it for a long rib |
| The deck has a step over 1 mm | Sand it down with 80 grit until the straightedge sits flat. If a rib is too low, slip a glued veneer shim under the top at that rib before screwing |
| A screw splits the plywood | Take it out, glue the split, clamp it 30 min, then drive the screw 30 mm away with a pilot hole |
| A screw tip comes through a play face | Take it out, use the next shorter screw, and fill the hole |
| The flush-rim cup won't sit right, or the carpet edge frays at the rim | Use doc 22's folded flaps: a sleeve 66 long glued flush with the plywood top, the carpet star-cut and its flaps folded down inside the sleeve, then the EVA disc pressed on top of the flaps |
| The carpet bubbles | Lift that part, add a strip of tape under it, and press it back down |
| The cart rocks (test 8 fails) | Add a second row of foot-plate screws, or a 12 mm plywood gusset (150 × 150) between each upright and FC1 on the back |
| A ball goes under the cart | Lower the face: take the upright pads out, or glue a 3 mm strip along the face's bottom edge |
| The carpet is much faster than 0.6 (test 6) | Tell the LB before hole 9: doc 22's ramp rises (60) may need to drop to 40 |
| No 3D printer | Use doc 22's plywood jigs (J4 for the dowels: an offcut with two holes), a tape measure for the strips, painted tee spots, and sanded cap ends. The prints are polish, not structure |

## K. Time log and notes

The logger fills in one row per step. This log is what turns the pilot into experience for the other nine holes: compare it with doc 22's hours on Wednesday.

| Step | Who | Start | End | Minutes | What went wrong, and the fix |
|---|---|---|---|---|---|
| D.2 rip | | | | | |
| D.3 cross-cut | | | | | |
| D.5 doubling | | | | | |
| D.7 M1 deck | | | | | |
| D.8 M2 deck | | | | | |
| D.10 rails | | | | | |
| D.11–12 sand and paint | | | | | |
| E.2 boards | | | | | |
| E.3 lids | | | | | |
| E.4 cart | | | | | |
| F.1 pads | | | | | |
| F.2–3 joint | | | | | |
| F.5 carpet | | | | | |
| F.6 cup | | | | | |
| F.7 caps | | | | | |
| G.1–5 finishing | | | | | |
| H tests | | | | | |

**Settings that worked** (fence settings, blade, glue time, carpet tape brand, cup sleeve length, Stimp drag):

**Fix list** (from the walk-round after the tests):

**What to change in the standard for the other nine holes:**
