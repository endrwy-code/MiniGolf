# Handoff: printing the Statue of Liberty for mini golf hole 1

> **30 Dec: no pipe, plywood disc or screws any more.** She is glued to a printed base: see [hole 1](../README.md). Skip the drilling and screw steps below.

**For:** the team member printing the statue on the team's Bambu Lab H2C, and their Claude. Load this file into your Claude chat along with the 3MF files.

**From:** Claude (Claude Code) for the team, 15 Dec 2026, updated 22 Dec with the smoothed files. A team member checks it before anyone relies on it.

**New on 22 Dec: these are smoothed files.** You said the first ones were too detailed and bumpy. The robe now has soft, broad folds, the crown's spikes are plain cones, and the little knobs are gone. **Delete the old files, and don't mix old and new pieces:** the cut moved 3 mm.

**Internal:** keep these files and this note within the team.

## 1. For Claude: read this first

You're helping a team member slice and print four ready-made files in Bambu Studio. They're for a one-night countdown party on Thu 31 Dec 2026.

**The files are final.** Don't rescale, mirror, re-cut, re-mesh or "repair" them:
- The dowel holes, the flame-pin hole and the screw holes are sized and placed to match each other, and to match a paper drilling template.
- If any piece is scaled or changed, they stop lining up.

**What you may change:**
- **Pieces:** turn them about the vertical axis and move them round the plate.
- **Slicer settings:** anything.

**Don't tip any piece over.** Each one stands on a flat face on purpose: her base, or a flat cut face.

**If the geometry seems to need changing,** stop and tell the team member. The files come from a script in the team's repo (`tools/make_statue.py`), and the team re-runs it, so every part still matches.

**What wins:**
- **Grams and hours:** the numbers below are Claude's rough estimates. Bambu Studio's slice is what counts.
- **The goal:** she's seen from 1–3 m away, so she should look good, not perfect. Practical beats perfect.

## 2. The project in brief

- **The event:** a countdown party with a New York theme. Mini golf is free for guests. The team is building the course themselves on a tight budget, with about two weeks to go.
- **Hole 1, "Liberty Island":**
  - You putt up a ramp onto an eight-sided island, 120 cm across and 16.5 cm high, with a ring of "water" round it.
  - The statue stands in the middle on a 10 cm piece of 160 mm PVC pipe (the "bumper"). Balls hit the pipe, not the statue.
  - The cup is 35 cm behind her.
  - Players stand outside the hole, so nobody touches the statue during play.
- **The statue model:** "The Statue of Liberty" by The Kracken, Printables model 31771, licensed CC BY 4.0 (commercial use allowed).
  - It's scaled to 60 cm from base to flame tip.
  - Of the original pedestal, only the top tier is kept, as her plinth.
  - She's cut into three pieces that fit the printer.
- **The plan:** drawings of the hole (top and side views, in cm) are in the same folder as these files.

## 3. The printer

| | |
|---|---|
| Printer | Bambu Lab H2C |
| Build volume, one nozzle | 305 × 320 × 325 mm (Bambu's spec sheet) |
| Hotend | **0.6 mm if you have one**: faster, and makes tougher parts. 0.4 mm works too, at about 1.5 times the time. All hotends in one print must be the same size. The team hasn't confirmed which hotends it has |
| Room | Rated for 10–30 °C. Run it in an air-conditioned room |
| Power cut | The H2C resumes after a power loss (spec sheet). Still watch the first layers before leaving a long print |

## 4. The files

| File | Piece | Size (W × D × H, mm) | Stands on | Filament (estimate) | Time on 0.6 mm (estimate) |
|---|---|---|---|---|---|
| `liberty-kracken-60cm-1-bottom.3mf` | Plinth up to the hips: 3 screw pilot holes underneath, 2 dowel holes on top | 153 × 153 × 254 | Her plinth | ≈ 540 g | ≈ 9 h |
| `liberty-kracken-60cm-2-top.3mf` | Two objects. The top: hips up to the torch cup, with the tablet, the head and the raised arm: 2 dowel holes underneath, 1 pin hole on top of the torch cup. And the tablet's bottom corner, a small piece to glue on | 186 × 130 × 303, and 39 × 35 × 12 | Their flat cut faces | ≈ 440 g | ≈ 8.6 h |
| `liberty-kracken-60cm-3-flame.3mf` | The flame: a pin hole underneath | 21 × 38 × 40 | Its flat cut face | ≈ 6 g | ≈ 20 min |
| `liberty-kracken-60cm-4-pins.3mf` | 3 dowels, 8 × 39 mm (2 plus a spare), and 2 flame pins, 4 × 13 mm (1 plus a spare) | small | Lying flat (they have a small flat underneath) | a few g | minutes |
| `drill-template.pdf` | 1:1 A4 template for fixing her to the bumper (section 7) | | | | |
| `preview.png` | What she should look like, assembled and in pieces | | | | |

**In all:** ≈ 1 kg of filament and ≈ 18 h of printing on the 0.6 mm hotend. That's a test slice in PrusaSlicer with H2C-like limits, tree supports on the top piece only; Bambu Studio's slice is the real number. The first files took 23.7 h the same way.

**Check on import:**
- Each piece should come in at the sizes in the table.
- If Bambu Studio asks to convert units, say **No**: the files are in mm.
- If a size is far off, stop: don't rescale by eye.

**The joints, for reference:**

| Joint | Holes in the print | What goes in |
|---|---|---|
| The cut | 2 holes, 8.4 mm across and 20 mm deep in each piece | 8 mm dowels, 39 mm long |
| The flame | 4.4 mm across and 7 mm deep | 4 mm pin, 13 mm long |
| Under the plinth | 3 pilot holes, 3.4 mm across and 12 mm deep, on a 100 mm circle | 4 mm wood screws |

## 5. Slicing in Bambu Studio (suggested settings)

1. **Import** each file (drag it in, or File › Import). If Bambu Studio says the file isn't from Bambu Lab and loads only the geometry, that's expected: say yes.
2. **Plates:**

   | Plate | What goes on it | Filament |
   |---|---|---|
   | 1 | Bottom | Green |
   | 2 | Top, with the tablet's small corner beside it | Green |
   | 3 | Flame and pins together | Flame colour (the pins are hidden, so any colour works) |

3. **Filament:** PLA.
   - **The statue:** pale copper-green, the real statue's patina. Matte PLA hides layer lines best.
   - **The flame:** yellow or orange. Glow-in-the-dark PLA is an option, since the course has glow lighting.
4. **Process:** start from Bambu's standard profile for the nozzle you have, then:
   - **Wall loops:** 3 on the top piece, so the raised arm is sturdy; 2 elsewhere.
   - **Sparse infill:** 10–15%.
   - **Supports, bottom piece:** off (22 Dec). Smoothed, nothing on it hangs far enough to need them, and the robe stays clean.
   - **Supports, top piece:** on, type tree (auto).
     - Not "on build plate only": the underside of the tablet, the raised arm and torch, the chin and the crown spikes need supports that stand on the model itself.
     - In the preview, check that nothing is left floating.
   - **Brim:** on for the top piece, which is tall and stands on a small face; 8 mm on the flame and 5 mm on the pins, which are small (24 Dec). Auto on the bottom piece.
   - **Layer height:** the profile's default. A finer layer (about 0.2 mm on the 0.4 nozzle, 0.24 mm on the 0.6) gives a smoother face but takes longer: only if there's time.
5. **Slice each plate.** Note the time and grams (section 8).
6. **Print the bottom first.** It's the longest, so start it as an overnight print, and watch the first layers.

**If something goes wrong:**
- **The top piece wobbles or lets go of the plate:** clean the plate, widen the brim, or use glue stick.
- **Supports are hard to get off the face:** cut them away gently. From 1–3 m, small marks don't show.
- **The raised arm cracks or snaps after printing:** superglue it back.

## 6. After printing: check before gluing

- **Dry-fit everything first.**
- **If a dowel is tight,** open its hole by hand with an 8.5 mm drill bit. Do the same with a 4.5 mm bit for the flame pin.
- **Look over the raised arm and the torch** for cracks between layers.

## 7. Putting her together and fixing her down

The team may do this part. It's here so it all stays in one place.

1. **Dowels:** use the printed pins, or 8 mm wooden dowel from a hardware shop cut to 39 mm. Wood is stronger.
2. **Glue:**
   - **The cut:** two-part 5-minute epoxy.
   - **The flame, and the tablet's bottom corner:** superglue.
   - **Lining up:** check she's straight from the front and from the side, tape her, and leave her overnight before handling her hard.
3. **The seam:** it runs through the robe folds. Leave it, or fill it and touch it up with paint.
4. **Fixing her to the bumper** with `drill-template.pdf`. The bumper's top is a 12 mm plywood disc that fits inside the top of the pipe.
   1. Print the template at 100%, and check that its 100 mm bar measures 100 mm.
   2. Centre it on the disc with the arrow toward the tee. Prick through the 3 crosses and drill 4.5 mm.
   3. Stand her on the disc, lined up with the green shape on the template.
   4. Drive three 4 × 20 mm wood screws up through the disc into her plinth. The 3.4 mm pilot holes are already printed.
   5. Fit the disc into the top of the pipe, and screw it through the pipe wall.
   - **The order matters:** the screws go in from below, so screw her to the disc before the disc goes into the pipe.
5. **Her plinth** is about 15 cm square with cut corners. On the 160 mm pipe, the corners stick out a little past the pipe, which is fine.

## 8. What to send back to the team

- **For each plate:** the sliced time and grams, the nozzle size, and the filament (type and colour).
- **Warnings:** any that Bambu Studio showed (floating regions, objects off the plate and so on).
- **Photos:** a photo of each piece when it's done, and of any failed print.
- **Timing:** when you expect all three pieces to be done.

**Timeline:** the event is Thu 31 Dec. Aim to have her printed by about 27 Dec, which leaves time for gluing, curing and fixing her onto the hole.

## 9. Credit (the CC BY licence requires it)

The team puts a small sign at the hole:

> Statue model: "The Statue of Liberty" by The Kracken (Printables), CC BY 4.0, adapted for printing.

The 3MF files also carry the designer and licence in their metadata. Don't remove it.
