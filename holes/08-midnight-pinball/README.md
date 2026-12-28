# Hole 8 — Midnight Pinball

> **28 Dec (team): it's too short, so a third box goes in the middle: 360 long inside, 362.4 outside (was 240 and 242.4).** The same box as the other two: deck 120 × 80, two side boards 120 × 26.5, three cross pieces 80 × 15.3, one 12 mm sheet. [How to make it](middle-box.png). The ramp moves to the middle of the new box (starts 150 from the tee end); the cylinders and triangles keep their places on the old boxes. Loose until a test. Drawings from before today show 242.
>
> **28 Dec (team): the ramp is wood, the eight cylinders are 3D printed.** Ramp (page 5) and four wedges (page 6): [`MiniGolf-New-Wood.pdf`](../../for-the-carpenter/new-wood/MiniGolf-New-Wood.pdf). It looks curved, but only its 3 mm top bends; the ribs are straight cuts. The sign isn't being made by anyone yet.
>
> **25 Dec, trying it all in wood (team):** eight-sided timber bumpers 9 across, a ramp with two straight slopes, wedges from two boards and a lid, and a 3 mm plywood skyline. Manual: [`Hole-8-Pinball-in-wood.pdf`](../../docs/wood-version/Hole-8-Pinball-in-wood.pdf). No printing. Bumpers in red, yellow, blue and white, from the tins already on the list.
>
> **23 Dec, the colours are chosen** ([picture](../../docs/colours/hole-08.png), [every colour](../../docs/colours/README.md)): Tremont Blue (NP PB 1519 A): side and end boards, centre ramp; Jumbo Elephant (NP N 3107 P): the whole lane; Deep Marigolds (NP AC 2054 A): four wedges. **No grass (team, 23 Dec):** balls run much further on paint, so test the layout on the painted deck. The centre ramp is blue too. The eight obstacles are now 3D-printed cylinders (11 across, 15.8 tall) in the four colours drawn so far. **The print file is ready since 24 Dec** (`for-the-printer/hole-08-cylinders/`, ≈ 17 h for all eight); the leftover of hole 6's 110 mm pipe does the same job without printing.
>
> **23 Dec: the deck is 16.5 high (was 10) and the ball holes 10.8.** 
>
> **22 Dec, the simple version is what the carpenter builds now** ([all sizes and pictures](../../for-the-carpenter/skeleton/README.md)). 14 pieces (was 27). Only the frame and the cup hole. The bumpers, ramp, wedges and sign are the team's, so the frame no longer waits for the mock-up. Deck top 10 (was 9.2). The wood sizes, ribs and cut lists further down are the earlier version, kept for reference.

**Chosen 18 Dec 2026.** The concept is approved. Rev 08 provides proposed positions and cuts. Physical testing and release to the shop remain open.

Putt between four colourful fixed PVC bumpers, choose the centre ramp or a flat lane on either side, then negotiate four more bumpers to reach the cup. Four triangular wedges on the rails redirect shots into play. Count every stroke. All eight bumpers score alike.

Use navy rails, yellow edging, lightning graphics and a New York skyline backboard carrying the Midnight Pinball name.

## Prototype dimensions in cm

- Level turf lane 240 × 80, built in two 120 sections. Start with 12 mm plywood, 8 mm turf and rails 10 above the turf.
- Eight 11 diameter bumpers standing 15 above the turf. Colours are decorative.
- Removable centre ramp 60 × 24, rise 5. Keep both transitions flush and the crest smooth. This leaves 28 on each side before obstacles.
- Four wedges, two per side, approximately 20 along the rail × 10 inward × 8 high. Round the tips.

## Before cutting

Mock up both groups of four. The earlier flat Pinball Run positions conflict with the new ramp. Check putter access, slow rolls and firm shots over the ramp and down both sides. Confirm the ramp can be secured across the module joint and removed for transport. Check for trapped or airborne balls.

## Drawings (18 Dec, in cm, as for holes 1–7)

- `look.png`: how it looks, from behind the tee, and the four home-made parts.
- `plan.png`: how it plays: the routes, the bumper table, a cut along the centre line, and Claude's reading with its open questions.
- `build.png`: how it's built: the frame without grass, a cut across the ramp, the formers' heights, the steps.
- `plan-simple.png`: measurements only.
- Cutting: `for-the-carpenter/hole-08-cutting.png`: B7 and B8 exactly as Rev 08 lays them out.

All are made by `tools/make_hole08_build.py` and `tools/make_hole08_pinball_look.py` from the numbers at the top of the first. Change a size there and re-run both, then `tools/make_cut_list.py`. Rev 08's own mm drawings below stay the shop's copy. If a size changes, redraw them too: the tool doesn't make the PDFs.

## Rev 08 workshop package

[Four workshop drawings](Midnight-Pinball-Rev08.pdf) · [Top view](layout.png) · [Full cutter order](../../for-the-carpenter/cutter-sheets/MiniGolf-1-8-Cutter-Rev08.pdf)

All drawing measurements are in mm. B7 and B8 are two independent 2440 × 1220 × 12 sheets. Add them once. Allow S$47.48 for plywood at the reference prices. The frame measures 2424 × 824 outside before the removable sign. Each half measures 1212 × 824 outside.

1. Verify actual sheet thickness, squareness, usable size, 4 mm kerf and 8 mm finished turf. Use the formulas on B8 if thickness differs.
2. Cut six rectangles from B7 and 21 pieces from B8, including the workshop blanks. Retain the E1 trim. Leave cup and mounting holes undrilled.
3. Build the two frames and clamp their joint level. Dry-fit turf and removable obstacles. Check screw and rib clearances from underneath. Keep people off the deck.
4. Test both bypasses and the central ramp with slow and firm putts. Check putter access, trapped balls, flush transitions and cap retention before drilling or trimming turf.
5. Fit the removable graphics panel. Label each half. Remove the posts, ramp, sign and turf before splitting the frame.

Allow for continuous turf with trimming margin, 1500 of 110 OD PVC, soft cup liner, 630 × 240 × 1.5 flexible polycarbonate, compatible adhesives, removable tape, fixings, edge sealer and graphics. Confirm bore, bend rating and actual stock before shaping.

Detail, the checks made on Rev 08 and the answers log: [`working-sheet.md`](working-sheet.md).
