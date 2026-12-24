# The course colours (team, 23 Dec)

![The eight holes in our colours](colours.png)

**To print: [`MiniGolf-Colour-Guide.pdf`](MiniGolf-Colour-Guide.pdf)** (3 pages: the paint list for the shop, then every hole). Turn them round in 3D: [`3d-viewer.html`](../../for-the-carpenter/skeleton/3d-viewer.html) (download it, open it in a browser). All eight together: [`all-8.png`](all-8.png).

| Colour | Nippon Paint code | On screen | Goes on (hole number first) | m², at most | Litres, 2 coats (estimate) |
|---|---|---|---|---|---|
| Talk Of The Town | NP AC 2070 A | `#CF3E43` | **5** side boards and back board; **6** middle tunnel; **7** both towers, the bridge's edges and its supports | 4.8 | 1.0 |
| Deep Marigolds | NP AC 2054 A | `#FFBA00` | **3** both taxis; **4** two headlights; **6** right tunnel; **8** four wedges | 0.6 | 0.1 |
| Puritan Black | NP N 1982 D | `#636770` | **3** the road; **4** windows | 3.1 | 0.6 |
| Tremont Blue | NP PB 1519 A | `#224B89` | **4** seats and the stripe; **6** left tunnel; **7** both platforms' sides and ends, the open end too; **8** side and end boards, centre ramp | 8.0 | 1.6 |
| Wooden Door | NP N 3136 A | `#6D4B3F` | **1** side boards, ramp sides, island edge and frame; **2** side and end boards; **6** side and end boards, angled board, wall, kicker, bank, wedges | 16.8 | 3.4 |
| Jumbo Elephant | NP N 3107 P | `#ACB1B5` | **3** side and end boards, funnel boards; **4** floor, walls and bench fronts; **7** both decks and the top of the bridge; **8** the whole lane | 18.5 | 3.7 |
| White | no chip chosen | `#FFFFFF` | **3** road markings; **4** doors | 1.0 | 0.2 |

- **Grass, not paint:** holes 1, 2 and 6 (cutting plan: [`grass-cutting.png`](../grass-cutting.png)). The models show a typical turf green: with a photo of the team's rolls Claude can match it.
- **Bare wood, not paint:** hole 5's lane and ramp, about 2 m², with 2 or 3 coats of clear varnish (≈ 1 L). It stays on show, so keep the better face up, and no pencil marks or filler on it. The model shows a typical plywood; the real colour depends on the sheets.
- **Not paint, but the same colours:** hole 1, bought mat: on the floor round the island; hole 3, 3D print: the loop, in the nearest red filament; hole 7, Rope: the main ropes and the hangers.
- **Litres are an estimate:** areas come from the model, on the high side (both faces of every upright board), at an assumed 10 m² a litre a coat. Read the tin. Bare plywood drinks the first coat, so prime it first: about 5 litres of primer for everything. Bright red and yellow often need a third coat.
- **The screen colours were read off the team's pictures of the colour chart.** A screen only comes close, so check a real chip in the shop before the tins are mixed.
- **To change a colour:** edit `tools/paint.py`, then run `make_skeleton_pack.py`, `make_3d_viewer.py`, `make_colour_sheet.py` (it writes this page) and `make_poster.py` (the studio pictures in `docs/poster/`; needs Blender), all in `tools/`.
