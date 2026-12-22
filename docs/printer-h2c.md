# The team's 3D printer: Bambu Lab H2C

15 Dec. A team member said the team's printer is a Bambu Lab H2C. This note gives its spec sheet and what it means for the course.

**How these facts were checked:**
- **Most of the table:** Bambu's spec sheet for the H2C, a PDF the team member supplied on 15 Dec, saved as `reference/printer/bambu-h2c-spec-sheet.pdf`. The sheet doesn't print the model's name, but its build volume (330 mm across for both nozzles) is the H2C's. The H2D, with no Vortek hardware on the right, is a little wider.
- **Not on the sheet:** the hotends, Vortek, the combos and what's in the box. Those come from web-search summaries of Bambu's store pages, a reseller and reviews, read 15 Dec; the pages themselves were blocked from Claude's session.

## What it is

- **The printer:** an enclosed printer with two nozzles.
  - The left nozzle is a normal hotend.
  - The right nozzle is **Vortek**, a changer that holds several induction-heated hotends and swaps between them.
- **Why that matters:** a multi-colour or multi-material print changes hotend instead of flushing filament through one nozzle, so it wastes almost no plastic.

## The spec sheet

| | H2C | Source |
|---|---|---|
| Build volume, one nozzle | **305 × 320 × 325 mm** (W × D × H) | Spec sheet |
| Build volume, both nozzles in one print | 300 × 320 × 325 mm | Spec sheet |
| Total volume the two nozzles reach | 330 × 320 × 325 mm | Spec sheet |
| Machine size and weight | 492 × 514 × 626 mm; 32.5 kg | Spec sheet |
| Max toolhead speed / acceleration | 1000 mm/s; 20,000 mm/s² | Spec sheet |
| Max flow | 40 mm³/s (a single outer wall on a 250 mm round model, Bambu ABS at 280 °C) | Spec sheet |
| Flow by hotend (Bambu PLA Basic) | 0.2 mm stainless: 2 mm³/s · 0.4 mm hardened: 25 · 0.6 mm: 30 · 0.8 mm: 30 · high-flow 0.4 / 0.6 / 0.8 mm: 40 | Bambu store, hotend pages |
| Nozzles | Hardened steel; 0.2, 0.4, 0.6 and 0.8 mm; up to 350 °C; 1.75 mm filament | Spec sheet |
| Mixing nozzle sizes in one print | **Not supported yet** (standard and high-flow of the same size can be mixed) | Bambu FAQ |
| Vortek | Hotend heats to PLA temperature in ≈ 8 s. No purge when a print uses fewer than 7 filaments; above that, "hotend mapping" reduces it | Bambu store, hotend page |
| Filaments in one print | Up to 7 materials with Vortek; up to 24 with AMS units | 3D Printing Industry |
| Supported filaments | PLA, PETG, TPU, PVA, BVOH, ABS, ASA, PC, PA, PET, PPS, and carbon- or glass-fibre versions of PLA, PETG, PA, PET, PC, ABS, ASA, PPA and PPS | Spec sheet |
| Bed | Textured PEI plate included (an Engineering Plate also fits); up to 120 °C | Spec sheet |
| Heated chamber and air | Up to 65 °C; H12 HEPA and activated-carbon filters | Spec sheet |
| Cameras and sensors | Live-view, nozzle, toolhead and BirdsEye cameras; door, run-out and tangle sensors; power-loss recovery | Spec sheet |
| Power | About 200 W while printing PLA with one nozzle; up to 1800 W at 220 V | Spec sheet |
| Room temperature | 10–30 °C | Spec sheet |
| Control and network | Touchscreen, phone app and PC app; Wi-Fi only (no Ethernet); Bambu Studio, or other slicers with some features missing | Spec sheet |
| Combos | AMS Combo (with an AMS 2 Pro); Laser Full Combo (adds a 10 W or 40 W laser, a cutting module, platforms and an emergency stop) | Reseller (Shop3D Universe) |
| In the box, AMS and Laser Full combos | Vortek: four 0.4 mm hardened hotends (one fitted), one 0.2 mm and one 0.6 mm. Left: two 0.4 mm hardened (one fitted) | Reseller list; other sellers' counts differ slightly: check your box |
| Real speed | Users say the heavier toolhead makes real prints slower than the 1000 mm/s headline | Bambu community forum |

## What it means for the course

- **22 Dec: every print file is made.** They're in [`for-the-printer/`](../for-the-printer/README.md), in the order to print them, with settings and test-sliced hours. Where that page and this note differ, that page is right.
- **Slicing showed the early guesses were partly wrong.** The towers take ≈ 32 h, not 16–24. The passengers take ≈ 16 h, not 27–39. The statue takes ≈ 18 h.
- **Each nozzle reaches only 305 of the bed's 330 mm.** So Claude's plates are at most 280 mm wide and centred at x = 175, where both should reach (worked out from the spec sheet, not tried).

- **Pieces up to about 30 × 32 × 32 cm in one print** (the sheet's 305 × 320 × 325 mm, less a margin). Anything bigger is printed in pieces with pegs and glued. Design props to split where a seam won't show (a waist, a hem, under a lid).
- **Keep it in an air-conditioned room.** Bambu rates it for 10–30 °C, and a closed store room in Singapore can go over 30 °C.
- **Long prints are less of a gamble than on older printers.** It recovers from a power cut, and you can watch a print on the phone app's camera. Still watch the first layers before leaving it overnight.
- **Colour without painting:**
  - **Simplest:** print a small part in its own colour as a separate piece and glue it on, like the statue's flame.
  - **With the AMS:** a print can also change colour mid-print with little waste, but every hotend in that print must be the same size.
- **Use the 0.6 mm hotend for big props.** It runs faster and thicker, so parts are tougher and print quicker, and the detail loss doesn't show at 1–3 m. Keep the 0.4 for small, detailed parts.
- **Printer-hours are the real limit (Claude's estimate of 15 Dec; the current figures are in `for-the-printer/`):**
  - **The window:** from 16 Dec to about 29 Dec is 14 days. At up to about 20 hours a day, that's about 280 printer-hours at the very most.
  - **Realistically:** allow for failed prints, plates waiting to be cleared and nobody home. Plan on **about 150–200 printer-hours for the whole course.**
  - **Hole 1's share:** its statue (The Kracken's model at 60 cm, decided 15 Dec) takes about 15–25 h on the 0.6 mm hotend. Those are estimates for the actual print files (`holes/01-statue-of-liberty/statue/`, sheet §8.7); slicing gives the real number.
  - **So:** list every hole's printed parts before committing to big ones, and print the longest items first.
- **Check times in Bambu Studio, not by guesswork.** Load the model, set the size and hotend, and slice: the time and grams are right there.

## Where the printed models come from (Claude's first pass, 15 Dec)

**The rule of thumb:**
- **Download** anything shaped like a person, animal or food. Sculpting a figure is an artist's skill, and Claude building one from code would look like a toy.
- **Make here** (Claude writes the model as code, then exports STL or 3MF) anything made of plain shapes, or that has to fit our own plywood, pipes or cups. These fit better than downloads, because the sizes come from our own drawings.
  - Claude has done this before: the 19 pilot parts in `archive/pilot/print/` (jigs, badges, a clock, a squeeze bottle).
- **The tool:** a free modelling tool installed in the cloud session (OpenSCAD, or a Python library), following the package rules in `CLAUDE.md`. No skill or connector is needed.
  - No 3D-generation connector turned up in the connector registry search (15 Dec).
  - AI text-to-3D services exist outside Claude, but for a famous statue a good download beats them.
- **Cost:**
  - Most models on MakerWorld, Printables and Thingiverse are free.
  - Paid ones (CGTrader, Cults3D) usually cost a few dollars (Claude's rough figure).
  - **The catch is the licence, not the price.** Many free models are for personal use only, and the event charges entry. Pick a licence that allows this use, or ask the designer, and credit them at the hole.

| Hole (deck) | Printed parts, as Claude reads the deck | Where from |
|---|---|---|
| 1 Statue of Liberty | The statue (two pieces), the flame, pins | Downloaded and made print-ready (`holes/01-statue-of-liberty/statue/`); she screws onto a plywood disc in the pipe, so no printed adapter is needed |
| 2 Bike wheels | Clamps to stand the half wheels upright | Make here |
| 3 Loop | Loop track pieces and joiners ("3D print parts of the loop") | Make here, to our sizes |
| 4 Broadway | Tower details, marquee letters, target-hole surrounds | Make here (the tower is boxes, setbacks and a spire); the tower itself is too big to print |
| 5 Wooden ramp | Target rings, number plates | Make here |
| 6 Pipes | Pipe entry funnels, end caps, joiners | Make here, to the pipe we buy |
| 7 Bridge | Bridge towers | Make here (arches and boxes) or download. **Check:** the deck says Golden Gate, which is in San Francisco. For New York, the Brooklyn Bridge fits the theme. Round 1 (`holes/07-bridge/working-sheet.md` §3.6): two towers 41 × 12 × 46 cm, about 4 pieces each, ≈ 16–24 h for both (estimate), or plywood faces with printed trim |
| 8 Sand | Maybe props (cacti in the reference photo) | Download, if used |
| 9 Hoops | Number badges | Make here; the hoops are bought |
| 10 Quarter pipe | The hand-shaped "fingers" obstacle | Download (a hand is organic) |

## Questions for the team

1. Which combo is yours: AMS or Laser Full Combo? Is there a 0.6 mm hotend in the box?
2. Where is the printer, and who can start a print and clear the plate each day? How many hours a day can it run?
3. Which filament do you already have (type, colours, kg)?

## Sources

- **Main source:** Bambu Lab's H2C spec sheet (PDF supplied by the team member, 15 Dec): `reference/printer/bambu-h2c-spec-sheet.pdf`
- **The rest:** read through web-search summaries on 15 Dec 2026; the pages themselves were blocked from Claude's session.
- Bambu Lab: [H2C technical specifications](https://bambulab.com/en/h2c/specs) · [buying guide, H2C](https://bambulab.com/en-us/support/buying-guide?page=3) · [launch blog](https://blog.bambulab.com/bambu-lab-h2c-where-multi-material-vortek-system-meets-engineering-precision/) · [H2C induction hotend (right)](https://us.store.bambulab.com/products/h2c-induction-hotend-right) · [H2C hotend combo](https://jp.store.bambulab.com/en/products/h2c-hotend-combo) · [forum: H2C print speeds](https://forum.bambulab.com/t/h2c-print-speeds/259102)
- Press and reviews: [3D Printing Industry, launch and specs](https://3dprintingindustry.com/news/bambu-lab-launches-the-new-h2c-multi-material-3d-printer-technical-specifications-and-pricing-246509) · [Tom's Hardware review](https://tomshardware.com/3d-printing/bambu-lab-h2c-review) · [OC3D](https://overclock3d.net/?p=301685)
- Box contents: [Shop3D Universe, H2C AMS Combo](https://shop3duniverse.com/collections/bambu-lab-products/products/bambu-lab-h2c-ams-combo) (reseller)
