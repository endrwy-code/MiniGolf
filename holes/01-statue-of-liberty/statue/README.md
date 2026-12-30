# Hole 1: the statue's print files (15 Dec; smoothed 22 Dec)

> **30 Dec: print her from [`for-the-printer/hole-01-statue/`](../../../for-the-printer/hole-01-statue/preview.png), not from here.** Those files have a base and twist-lock joints. The 60 cm files here are what they're made from; only the flame and pins are still printed from here. Skip the dowel, drilling and screw steps below.

**22 Dec: The Kracken's files are now smooth.** The team member printing it said the model was too detailed, with too many bumps. They were right:
- **Part of it was the download:** a faceted surface and deep, narrow robe folds.
- **Part of it was Claude's tool:** it left tiny stair-steps, and small knobs where it had thickened thin spots (the crown's spikes, the elbow, the tablet's corners).
- **What changed:** soft, broad folds on the robe; lighter smoothing on the face, crown and hand, so she's still recognisable; plain cones for the crown's spikes; a crisp, flat-sided plinth. The bottom corner of her tablet is now a small glue-on piece, so the bottom piece no longer has a fragile sliver that needs a tall support.
- **What didn't:** her height, plinth, screw holes and dowel sizes. A drilling template printed before still works.
- **Time:** 18.7 h now against 23.7 h before, sliced the same way (PrusaSlicer with H2C-like limits, 0.6 mm hotend; Bambu Studio's slice is the real number). The bottom piece no longer needs supports, which brings it to ≈ 18 h.
- **Don't mix old and new pieces:** the cut moved 3 mm (254 mm up, was 257). If a piece of the old version is already printed, tell Claude.
- **Smoother or sharper still?** Change `SMOOTH` at the top of `tools/make_statue.py` and re-run.

The bronze model is not smoothed.

These are ready-to-print files for the Statue of Liberty on hole 1:
- **Two models:** the bronze scan and The Kracken's figure, both downloaded by the team member.
- **Two sizes each:** 45 and 60 cm, measured from the base to the flame tip.

`tools/make_statue.py` made them from the downloads in `reference/statue-models/`.

**Decided 15 Dec: The Kracken's model at 60 cm** (`kracken-60cm/`). Printing: `for-the-printer/README.md`, written so their Claude can pick it up too. The other three folders are kept as alternatives. Grams and hours are Claude's estimates; slicing in Bambu Studio gives the real numbers.

## Which one

**The team chose The Kracken's at 60 cm (15 Dec, "the cleaner one").** Claude had suggested the bronze scan at 60 cm, for the reasons below. Both are kept.
- **The bronze looks better.** It's a scan of a real 19th-century bronze statuette, so the face, robe folds and crown are sculpted, not modelled. The Kracken's robe is a little faceted, and its flame is bigger and blockier.
- **Either licence is fine.** Both are CC BY 4.0, which allows a ticketed event as long as there's a credit at the hole.
- **The Kracken is the backup.** It's about 15% lighter and quicker to print.

| Folder | Height | Pieces (W × D × H, mm) | Filament (estimate) | Time on the 0.6 mm hotend (estimate) |
|---|---|---|---|---|
| `bronze-45cm` | 449 mm | bottom 119 × 119 × 135 · top 151 × 116 × 299 · flame 20 × 19 × 16 | ≈ 570 g | ≈ 8–14 h |
| `bronze-60cm` | 599 mm | bottom 187 × 159 × 263 · top 202 × 155 × 315 · flame 27 × 25 × 21 | ≈ 1.2 kg | ≈ 18–29 h |
| `kracken-45cm` | 449 mm | bottom 115 × 114 × 134 · top 139 × 97 × 283 · flame 16 × 29 × 30 | ≈ 460 g | ≈ 7–11 h |
| `kracken-60cm` | 598 mm | bottom 153 × 153 × 254 · top 186 × 130 × 303 · flame 21 × 38 × 40 | ≈ 1.0 kg (test slice) | ≈ 18 h (test slice) |

**About the numbers:**
- **The estimates assume:** 2 walls, 10% infill, about 20% extra for supports, and an average flow of 9–15 mm³/s.
- **With the 0.4 mm hotend,** allow about 1.5 times as long.
- **Every piece fits the H2C** (305 × 320 × 325 mm). The tallest, the 60 cm bronze's top piece, is 315 mm.

**Where the cut is:**
- **At 45 cm,** about knee height. At 60 cm, just below the hips: any lower and the top piece would be too tall for the printer.
- **The 60 cm cut clips the bottom corner of her tablet.** On The Kracken's files that corner is a small separate piece (39 × 35 × 12 mm), printed beside the top piece and superglued on. On the bronze it's still a sliver on the bottom piece.

## What's in each folder

| File | What it is | How it sits on the plate |
|---|---|---|
| `liberty-…-1-bottom.3mf` | Her base up to the cut, with two dowel holes on top and three screw pilot holes underneath | Standing on her base |
| `liberty-…-2-top.3mf` | The cut up to the torch cup, with two dowel holes underneath and a pin hole for the flame. The Kracken's 60 cm file also holds the tablet's small bottom corner | Standing on its flat cut face |
| `liberty-…-3-flame.3mf` | The flame, printed in yellow, with a pin hole underneath | Standing on its flat cut face |
| `liberty-…-4-pins.3mf` | 3 dowels (2 plus a spare) and 2 flame pins (1 plus a spare) | Lying flat, so they don't snap along a layer |
| `drill-template.pdf` | A 1:1 A4 template for drilling the bumper's top disc to match her screw holes, marked with which way she faces | |
| `preview.png` | Front, side, back and three-quarter views, and the pieces apart | |
| `summary.json` | Every measurement: the cut heights, the dowel positions and the hole sizes | |
| `silhouettes.json` | Her outline from the side and from above, which `tools/make_yard_sheets.py` uses to draw her on the hole 1 plans | |

**The joints:**

| | 45 cm | 60 cm |
|---|---|---|
| Dowels | 6 mm × 31 mm (holes 6.4 mm, 16 mm deep each side) | 8 mm × 39 mm (holes 8.4 mm, 20 mm deep each side) |
| Flame pin | 3 mm × 11 mm | 4 mm × 13 mm |
| Screw pilot holes | 3, 3.4 mm, 10 mm deep | 3, 3.4 mm, 12 mm deep |

## How to print (Bambu Studio)

1. **Open one file per plate.**
   - The files are already in mm and already to size: don't scale them.
   - If Bambu Studio says the file isn't from Bambu Lab and loads only the geometry, that's expected.
   - The flame and the pins are small, so put them on one plate together.
2. **Hotend:** 0.6 mm if you have one; it's faster and makes tougher parts. 0.4 mm works too.
3. **Settings,** starting from Bambu's standard profile for that hotend:
   - **Supports:** on the top piece, tree (auto): the raised arm, the tablet, the chin and the crown spikes need them. The smoothed bottom piece prints without any.
   - **Walls:** 3 on the top piece, so the raised arm is sturdy; 2 elsewhere.
   - **Infill:** 10–15%.
   - **Brim:** on for the top piece, which is tall and stands on a small cut face.
4. **Slice each plate and note the time and grams.** Tell Claude, and the course's printer budget can be updated (`docs/printer-h2c.md`).
5. **Order:** print the longest piece first (the bottom at 60 cm; the top at 45 cm), as an overnight job. Watch the first layers before leaving it.
6. **Filament:**
   - **The statue:** a pale copper-green PLA, the colour of the real statue's patina.
   - **The flame:** yellow or orange. A glow-in-the-dark PLA would suit the theme.
   - **No LED:** the flame is only 2–3 cm across, too small to light from inside.

## How to put her together

1. **Dry-fit first.**
   - Printed holes come out slightly small. If a pin is tight, open the hole by hand with a 6.5 mm drill bit (45 cm) or an 8.5 mm bit (60 cm).
   - The 3.4 mm flame-pin and screw holes rarely need it.
2. **Dowels:** use the printed pins, or wooden dowel rod from a hardware shop (6 mm or 8 mm), cut to 31 or 39 mm. Wood is stronger.
3. **Glue:**
   - **The joint at the cut:** two-part 5-minute epoxy. It fills gaps and gives you time to line her up.
   - **The flame:** superglue.
   - **Lining up:** check she's straight from the front and the side, and tape her until the glue sets.
4. **The seam:** the cut runs through the robe folds. From 1–3 m it hardly shows, so leave it, or fill it and touch it up with green paint.
5. **Fixing her to the bumper** (use `drill-template.pdf`):
   1. Print the template at 100%, and check its 100 mm bar measures 100 mm.
   2. Centre it on the top disc with the arrow toward the tee. Prick through the three crosses and drill 4.5 mm through the disc.
   3. Stand her on the disc. Drive three 4 mm × 20 mm wood screws up through the disc into her base.
   4. Fit the disc into the top of the pipe, and screw it through the pipe wall.
   - **The order matters:** the screws go in from below, so screw her to the disc before the disc goes into the pipe.

## Credit at the hole (CC BY requires it)

Put a small sign at the hole, for example:
- **The bronze:** "Statue model: 'Statue Of Liberty Bronze Model' by jerryfisher (Sketchfab), CC BY 4.0, adapted for printing."
- **The Kracken:** "Statue model: 'The Statue of Liberty' by The Kracken (Printables), CC BY 4.0, adapted for printing."

Every 3MF also carries the designer and licence in its metadata.

## Remaking the files

```
pip install -r tools/requirements-3d.txt
python3 tools/make_statue.py                 # both models at 45 and 60 cm (about 4 minutes)
python3 tools/make_statue.py bronze 60       # one model, one size
```

To change the sizes, joints or screw holes, edit the tables at the top of `tools/make_statue.py` and re-run.

**What the script does:**
1. Rebuilds each download as one closed solid. Scans and downloads are often several overlapping shells, or have holes.
2. The Kracken: smooths it (`SMOOTH`). The bronze: thickens anything under 3.2 mm.
3. Cuts her where a horizontal cut gives one solid section.
4. Cuts the flame off above the torch cup.
5. Checks that every piece is closed and fits the printer.

**The "reworked with base" 3MF isn't used.** The team member also downloaded it: a smoothed version of The Kracken's figure. Its file names no designer or licence, so it waits until we know where it came from (`reference/statue-models/README.md`).
