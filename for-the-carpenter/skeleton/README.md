# The simple version (22 Dec): wooden frames only

**This replaces every earlier cutting list and manual.** The carpenter builds 188 pieces instead of 360, all 12 mm plywood, 20 sheets. The team fits everything else.

## 24 Dec, issue 3: the current issue (it says so at the foot of every page)

| For | File |
|---|---|
| **Cutting** | [`MiniGolf-Woodcut-Sheets.pdf`](MiniGolf-Woodcut-Sheets.pdf): 11 pages, mm. Page 1 says what's new |
| **Cutting, if they already have earlier 24 Dec sheets** | [`MiniGolf-Extra-Boards.pdf`](MiniGolf-Extra-Boards.pdf): 1 page, what was added since. **Instead of** the new set, not with it |
| **The carpenter, if they also build** | [`MiniGolf-Carpenter-Copy.pdf`](MiniGolf-Carpenter-Copy.pdf): 20 pages, the same cutting pages plus the build steps |
| **The team's building manual** | [`MiniGolf-Team-Copy.pdf`](MiniGolf-Team-Copy.pdf): 28 pages, everything |
| **Plans for the bridge, the taxis and hole 6's pipes** | [`MiniGolf-Bridge-and-Taxi-Plans.pdf`](MiniGolf-Bridge-and-Taxi-Plans.pdf): 7 pages, cm |

- **New pieces:** hole 3's four taxi boards (G), hole 6's exit board (S) and the seven boards for its crossing pipes (T to Z), and hole 7's San Francisco bridge (L, N and P).
- **Nothing already cut from the 23 Dec or first 24 Dec pages is wrong,** and no letter moved. Not needed any more: hole 6's E and L; hole 7's D, J, K and M, four H and two N.
- **Hole 7 is platform, bridge, platform.** The bridge is one light piece, 180 × 25 × 75. Screw it to both platforms at the venue: alone it tips over.
- **Checked:** no two pieces overlap, the bridge's supports are as wide as it is and at most 30 apart, and both towers stand on the floor against its edges. A fresh reviewer checked every count, layout, screw and rope length, and its fixes are in (the box floor lifts out, no posts under the exit board). The bridge without ribs or side boards (issue 3) came after that review: checked by computer only. On paper only: nothing is built or load-tested.

## 23 Dec: decks 16.5 high, ball holes 10.8

- **All eight on one picture, sizes in cm:** [`pictures/overview.png`](pictures/overview.png).
- **Changed:** cross pieces 153 high (were 88), side boards 265 (were 200), so the rails are still 100 above the deck. Hole 4's walls 415. Hole 6 rises as a whole by 65. Every ball hole 108 (was 111). Hole 1's ramp keeps its 750 run, so it's steeper: 11.5° (was 6.7°).
- **Not changed:** every deck's size, slots, notches and hole positions; hole 5's heights (its lane lies on the floor and the ramp already climbs to 27); hole 7's two long side boards (200). 163 pieces and 20 sheets that day.
- **Some letters moved then** (for example hole 1's H and J). Never mix 22 Dec pages with later ones.
- **Assumed, to confirm:** 16.5 is the height of the wood the ball rolls on. If the carpenter measured something else, change `LEG` in `tools/make_skeleton_model.py`.
- **The nicer-looking print copies are out of date** and moved to [`superseded-10cm-decks/`](superseded-10cm-decks/). They still show decks 10 high and holes 11.1.

## See it in 3D

[`3d-viewer.html`](3d-viewer.html): download it and open it in any browser, phone included. **In the team's paint colours since 23 Dec** ([codes and amounts](../../docs/colours/README.md)). All eight side by side or one at a time: finished, as bare wood, or pulled apart with its letters; plus the real 3D-print models. Tap a piece for its size and paint. Made by `tools/make_3d_viewer.py`. "Pull apart" works on the finished view too (23 Dec). Also a Claude artifact, private to the account that made it until shared: [Mini golf in 3D](https://claude.ai/artifact/Kq2wbFZESjnrgoaRnWjSjs); update it whenever this file is rebuilt.


## Other files

| For | File |
|---|---|
| **GPT-6.3 Astra** | [`ASTRA-PROMPT.md`](ASTRA-PROMPT.md): a prompt to paste, and which files to attach |
| A spreadsheet | [`skeleton-cut-list.csv`](skeleton-cut-list.csv) |
| 3D data | [`skeleton-parts.json`](skeleton-parts.json): every piece's size, cut-outs and position |

**The idea:** one standard box, used in six of the eight holes. Side boards 26.5 high stand on the floor and are leg and rail in one. Cross pieces 15.3 high stand between them and carry the deck, at most 76 apart. Holes 1 and 5 swap in a flat lane and a ramp.

**What went:** lengthwise ribs, end caps, splice plates, cleats, wheel guides, the island's skirt, formers, 3.6 mm skins, cup boxes, pole feet, separate seats, door boards, pipes, funnel wedges, spacers, and all of hole 8's posts, ramp and sign.

**Checked by computer, not built:** no two pieces overlap, every deck is held up, and no cup, slot or pole hole is over a cross piece.

**Checked again on 23 Dec, by a separate method:** every pair of the 163 pieces tested as solids (no overlaps); all 69 size rows in each PDF match the model; the ramp supports sit 0–0.9 mm under the ramps; at least 4 mm between pieces on every sheet. No wrong sizes found. On paper only.

**Why some widths are 600 and some 624** (hole 1; 800 and 824 on hole 5): the ball always gets 600. Side boards are 12 thick. On the flat lane they stand *on top of* the base, so the base is 12 + 600 + 12 = 624. On the ramp and every deck they stand *outside*, so the board is 600. Both come out 624 outside, and the side boards line up.

**To change a size:** edit `tools/make_skeleton_model.py`, then run it, `tools/make_skeleton_pack.py` and `tools/make_bridge_taxi_plans.py`. Raise `ISSUE` in the pack tool when a size or a letter changes.
