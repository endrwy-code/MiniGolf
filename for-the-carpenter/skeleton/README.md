# The eight wooden frames, as designed

Built and standing since 28 Dec. Keep these for repairs, set-up and any new part that has to fit.

| File | What |
|---|---|
| [`MiniGolf-Team-Copy.pdf`](MiniGolf-Team-Copy.pdf) | The team's building manual, 28 pages: how each box goes together, and what the team adds |
| [`MiniGolf-Bridge-and-Taxi-Plans.pdf`](MiniGolf-Bridge-and-Taxi-Plans.pdf) | Hole 7's bridge and ropes, hole 3's taxis, hole 6's pipes: 8 pages, cm |
| [`3d-viewer.html`](3d-viewer.html) | **Updated 30 Dec: the holes as they stand,** with what's still to come. Finished, standing now or wood only; together or exploded; tap a piece for its size. Download it and open it in any browser. When something arrives, change `NOW` and `TODO` in `tools/make_3d_viewer.py` and re-run it |
| [`pictures/overview.png`](pictures/overview.png) | All eight, with sizes |
| `skeleton-cut-list.csv`, `skeleton-parts.json` | Every piece as data |

**The standard box** (six of the eight holes): side boards 26.5 high stand on the floor and are leg and rail in one. Cross pieces 15.3 high carry the deck, at most 76 apart. The deck is 16.5 up. Holes 1 and 5 have a flat lane and a ramp instead.

**Outside sizes (cm):** 1: 345 × 120 · 2: 482.4 × 122.4 · 3: 332.4 × 62.4 · 4: 362.4 × 62.4 · 5: 254 × 82.4 · 6: an L, 252.4 × 242.4 · 7: 362.4 × 82.4 · 8: 362.4 × 82.4 with its middle box.

**Where the PDFs, pictures and data files differ from the hall** (the 3D viewer is right):
- Ball holes are 12 across; the files say 10.8.
- Hole 8 is drawn with two boxes; it's getting a third.
- Hole 7 has low side boards and full-width cross pieces; the 24 Dec design has neither.
- Hole 3's opening was cut the other way round (about 23 across, 53 along).
- The files still show hole 1's blue mat and hole 8's sign, both dropped.

**To change a size:** edit `tools/make_skeleton_model.py`, then run it, `tools/make_skeleton_pack.py`, `tools/make_bridge_taxi_plans.py` and `tools/make_3d_viewer.py`.
