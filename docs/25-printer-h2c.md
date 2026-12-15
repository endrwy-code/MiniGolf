# The team's 3D printer: Bambu Lab H2C

15 Dec. A team member said the team's printer is a Bambu Lab H2C. This note gives its spec sheet and what it means for the course.

**How these facts were checked:** the facts below come from web-search summaries of Bambu's own pages, read 15 Dec. Where noted, a reseller or a review is the source. The pages themselves couldn't be opened from Claude's session, so check anything critical against your machine or Bambu Studio.

## What it is

- **The printer:** an enclosed printer with two nozzles.
  - The left nozzle is a normal hotend.
  - The right nozzle is **Vortek**, a changer that holds several induction-heated hotends and swaps between them.
- **Why that matters:** a multi-colour or multi-material print changes hotend instead of flushing filament through one nozzle, so it wastes almost no plastic.

## The spec sheet

| | H2C | Source |
|---|---|---|
| Build volume, left nozzle | 325 × 320 × 320 mm | Bambu spec page |
| Build volume, right (Vortek) nozzle | 305 × 320 × 320 mm | Bambu spec page |
| Build volume, both nozzles in one print | 300 × 320 × 320 mm | Bambu spec page |
| Height | **320 mm** on the spec page; **325 mm** in Bambu's buying guide, launch blog and store page | They disagree: plan on 30 cm |
| Max toolhead speed / acceleration | 1000 mm/s; 20,000 mm/s² | Bambu spec page |
| Max flow | 40 mm³/s (high-flow hotend, ABS at 280 °C, on Bambu's test model) | Bambu spec page |
| Flow by hotend (Bambu PLA Basic) | 0.2 mm stainless: 2 mm³/s · 0.4 mm hardened: 25 · 0.6 mm: 30 · 0.8 mm: 30 · high-flow 0.4 / 0.6 / 0.8 mm: 40 | Bambu store, hotend pages |
| Nozzle sizes | 0.2, 0.4, 0.6, 0.8 mm; up to 350 °C | Bambu spec page |
| Mixing nozzle sizes in one print | **Not supported yet** (standard and high-flow of the same size can be mixed) | Bambu FAQ |
| Vortek | Hotend heats to PLA temperature in ≈ 8 s. No purge when a print uses fewer than 7 filaments; above that, "hotend mapping" reduces it | Bambu store, hotend page |
| Filaments in one print | Up to 7 materials with Vortek; up to 24 with AMS units | 3D Printing Industry |
| Heated chamber | Up to 65 °C | OC3D (not checked on Bambu's page) |
| Combos | AMS Combo (with an AMS 2 Pro); Laser Full Combo (adds a 10 W or 40 W laser, a cutting module, platforms and an emergency stop) | Reseller (Shop3D Universe) |
| In the box, AMS and Laser Full combos | Vortek: four 0.4 mm hardened hotends (one fitted), one 0.2 mm and one 0.6 mm. Left: two 0.4 mm hardened (one fitted) | Reseller list; other sellers' counts differ slightly: check your box |
| Real speed | Users say the heavier toolhead makes real prints slower than the 1000 mm/s headline | Bambu community forum |

## What it means for the course

- **Pieces up to about 30 × 30 × 30 cm in one print.** Anything bigger is printed in pieces with pegs and glued. Design props to split where a seam won't show (a waist, a hem, under a lid).
- **Colour without painting:**
  - **Simplest:** print a small part in its own colour as a separate piece and glue it on, like the statue's flame.
  - **With the AMS:** a print can also change colour mid-print with little waste, but every hotend in that print must be the same size.
- **Use the 0.6 mm hotend for big props.** It runs faster and thicker, so parts are tougher and print quicker, and the detail loss doesn't show at 1–3 m. Keep the 0.4 for small, detailed parts.
- **Printer-hours are the real limit (Claude's estimate):**
  - **The window:** from 16 Dec to about 29 Dec is 14 days. At up to about 20 hours a day, that's about 280 printer-hours at the very most.
  - **Realistically:** allow for failed prints, plates waiting to be cleared and nobody home. Plan on **about 150–200 printer-hours for the whole course.**
  - **Hole 1's share:** its statue takes about 8–26 h, depending on size and hotend (`holes/hole-01-liberty.md` §8.3).
  - **So:** list every hole's printed parts before committing to big ones, and print the longest items first.
- **Check times in Bambu Studio, not by guesswork.** Load the model, set the size and hotend, and slice: the time and grams are right there.

## Questions for the team

1. Which combo is yours: AMS or Laser Full Combo? Is there a 0.6 mm hotend in the box?
2. Where is the printer, and who can start a print and clear the plate each day? How many hours a day can it run?
3. Which filament do you already have (type, colours, kg)?

## Sources

All read through web-search summaries on 15 Dec 2026; the pages themselves were blocked from Claude's session.
- Bambu Lab: [H2C technical specifications](https://bambulab.com/en/h2c/specs) · [buying guide, H2C](https://bambulab.com/en-us/support/buying-guide?page=3) · [launch blog](https://blog.bambulab.com/bambu-lab-h2c-where-multi-material-vortek-system-meets-engineering-precision/) · [H2C induction hotend (right)](https://us.store.bambulab.com/products/h2c-induction-hotend-right) · [H2C hotend combo](https://jp.store.bambulab.com/en/products/h2c-hotend-combo) · [forum: H2C print speeds](https://forum.bambulab.com/t/h2c-print-speeds/259102)
- Press and reviews: [3D Printing Industry, launch and specs](https://3dprintingindustry.com/news/bambu-lab-launches-the-new-h2c-multi-material-3d-printer-technical-specifications-and-pricing-246509) · [Tom's Hardware review](https://tomshardware.com/3d-printing/bambu-lab-h2c-review) · [OC3D](https://overclock3d.net/?p=301685)
- Box contents: [Shop3D Universe, H2C AMS Combo](https://shop3duniverse.com/collections/bambu-lab-products/products/bambu-lab-h2c-ams-combo) (reseller)
