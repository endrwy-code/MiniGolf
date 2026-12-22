# The simple version (22 Dec): wooden frames only

**This replaces every earlier cutting list and manual.** The carpenter builds 163 plain pieces instead of 360, all 12 mm plywood, 20 sheets. The team fits everything else.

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

**To change a size:** edit `tools/make_skeleton_model.py`, then run it and `tools/make_skeleton_pack.py`.
