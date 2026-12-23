# The simple version (22 Dec): wooden frames only

**This replaces every earlier cutting list and manual.** The carpenter builds 163 plain pieces instead of 360, all 12 mm plywood, 20 sheets. The team fits everything else.

## A4 print copies

- [Carpenter, 18 pages](print/Mini-Golf-Carpenter.pdf) — Print page 1 separately, then pages 2–18 double-sided so Cut faces Build.
- [Team, 26 pages](print/Mini-Golf-Team.pdf) — Print pages 1–2 together, then each three-page hole as a separate double-sided job.

Dry-fit the ramp supports on holes 1, 5 and 6. (23 Dec: a first print warned that four of hole 4's Ø21 mm holes run into the benches. That was a misreading: they clear them by 11 cm. If you printed pages 9–10 of the carpenter's copy, or 12–14 of the team's, before this, print them again.)

## See it in 3D

[`3d-viewer.html`](3d-viewer.html): download it and open it in any browser, phone included. Every hole finished, as bare wood, or pulled apart with its letters; plus the real 3D-print models. Tap a piece for its size. Made by `tools/make_3d_viewer.py`.

Run `python tools/make_print_manuals.py` from the repository root on Windows to rebuild and verify both PDFs. The generator uses `skeleton-parts.json` and the original `MiniGolf-Team-Copy.pdf` in this folder.

## Source files

| For | File |
|---|---|
| **The carpenter** | [`MiniGolf-Carpenter-Copy.pdf`](MiniGolf-Carpenter-Copy.pdf): wood only, in mm. Two pages a hole: cut, then build |
| **The team** | [`MiniGolf-Team-Copy.pdf`](MiniGolf-Team-Copy.pdf): the same pages, plus a page a hole, in cm, of what we add and what changed |
| **GPT-6.3 Astra** | [`ASTRA-PROMPT.md`](ASTRA-PROMPT.md): a prompt to paste, and which files to attach |
| A spreadsheet | [`skeleton-cut-list.csv`](skeleton-cut-list.csv) |
| 3D data | [`skeleton-parts.json`](skeleton-parts.json): every piece's size, cut-outs and position |

**The idea:** one standard box, used in six of the eight holes. Side boards 20 high stand on the floor and are leg and rail in one. Cross pieces 8.8 high stand between them and carry the deck, at most 76 apart. Holes 1 and 5 swap in a flat lane and a ramp.

**What went:** lengthwise ribs, end caps, splice plates, cleats, wheel guides, the island's skirt, formers, 3.6 mm skins, cup boxes, pole feet, separate seats, door boards, pipes, funnel wedges, spacers, and all of hole 8's posts, ramp and sign.

**Checked by computer, not built:** no two pieces overlap, every deck is held up, and no cup, slot or pole hole is over a cross piece.

**Checked again on 23 Dec, by a separate method:** every pair of the 163 pieces tested as solids (no overlaps); all 69 size rows in each PDF match the model; the ramp supports sit 0–0.9 mm under the ramps; at least 4 mm between pieces on every sheet. No wrong sizes found. On paper only.

**Why some widths are 600 and some 624** (hole 1; 800 and 824 on hole 5): the ball always gets 600. Side boards are 12 thick. On the flat lane they stand *on top of* the base, so the base is 12 + 600 + 12 = 624. On the ramp and every deck they stand *outside*, so the board is 600. Both come out 624 outside, and the side boards line up.

**To change a size:** edit `tools/make_skeleton_model.py`, then run it and `tools/make_skeleton_pack.py`.
