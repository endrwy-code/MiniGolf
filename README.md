# MiniGolf: countdown party course

An indoor mini golf course for the HOGC countdown party on **Thu 31 Dec 2026**. It's a one-off event. **Since 15 Dec** the team is building it themselves from off-the-shelf and found objects on about **S$3–4k**, following the team's own slide deck; the venue on the deck's plan may not be the auditorium used in the earlier plans (to confirm).

> Private repo. Internal data only. Don't add personal details, credentials or system configs. Anything AI-drafted here must be read, edited and owned by a team member before it's used.

## Start here

**Latest (15 Dec): the team's DIY plan.** [The team's deck, transcribed](docs/24-team-deck.md) (the event, a new floor plan, ten hole ideas, the questions for the whole course; slides in [`reference/team-deck-2026-12-15/`](reference/team-deck-2026-12-15/)), and the hole-by-hole working sheets in [`holes/`](holes/), starting with [hole 1, Statue of Liberty](holes/hole-01-liberty.md). The other docs below are **backlog**: earlier routes, summarised with what's still reusable in [the backlog](docs/backlog.md). `CLAUDE.md` opens with where things stand.

Earlier (backlog): 11 Dec [the pilot hole](docs/23-pilot-hole.md) and [`pilot/hole8-step-by-step.md`](pilot/hole8-step-by-step.md) (its Singapore sourcing section is still useful); 28 Nov [a DIY course on about S$3k](docs/22-diy-3k-build.md); 27 Nov the [Kulnari benchmark](docs/13-kulnari-benchmark.md) and [New York iteration 1](docs/14-new-york-iteration-1.md).

1. **[How to think about this](docs/01-how-to-think-about-this.md)**: the constraints, seven truths to align on, and the decision order.
2. **[Sourcing: Huadong Play and the alternatives](docs/04-sourcing.md)**: who to buy, rent or build from, and why.
3. **[Timeline and critical path](docs/05-timeline-and-critical-path.md)**: gates from now to install.

## Everything else

| Doc | What it's for |
|---|---|
| **[The team's deck](docs/24-team-deck.md)** | **15 Dec, current: the factory route dropped (quote ≈ S$12k, ≈ S$3k of it shipping), budget about S$3–4k, a DIY build from found objects. The event programme, the new floor plan (8 holes placed), ten hole ideas, and the questions for the whole course** |
| **[Hole working sheets](holes/)** | **15 Dec, current: one per hole, worked through one at a time. [Hole 1, Statue of Liberty](holes/hole-01-liberty.md), **settled 16 Dec**: the facts behind the idea (print time, ramp physics, where players stand, rails, grass, cup), the team's answers, the ramp fix, the statue on the team's printer and its print files, and walk-in sources in Singapore. [Hole 2, Bike wheels](holes/hole-02-bike-wheels.md), started 16 Dec: the team member's answers and version 2 (122 × 488 cm, four 16-inch half wheels), drawn in [`hole-02-plan.png`](holes/hole-02-plan.png), with the [cutting diagram](holes/hole-02-cutting.png) (three 12 mm sheets) and walk-in sources for the wheels. **[Plywood cut list for every hole so far](holes/plywood-cut-list.md)** ([as one picture](holes/plywood-cut-list.png)): the order (seven 12 mm and two 3.6 mm sheets, S$189.68, for holes 1, 2 and 5) and every cut** |
| **[Hole working sheets](holes/)** | **15 Dec, current: one per hole, worked through one at a time. [Hole 6, Pipes](holes/hole-06-pipes.md), round 3 (16 Dec): the L kept, with a box of three short pipes after the corner, one lucky and one unlucky ([drawing](holes/hole-06-L-box.png); earlier: [round 2's twist box](holes/hole-06-twist-box.png), whose crossings clash, and round 1's [reading of the slide](holes/hole-06-reading.png)). [Hole 1, Statue of Liberty](holes/hole-01-liberty.md), round 4: the facts behind the idea (print time, ramp physics, where players stand, rails, grass, cup), the team's answers, the ramp fix, the statue on the team's printer and its print files, and walk-in sources in Singapore** |
| **[The 3D printer](docs/25-printer-h2c.md)** | **15 Dec: the team's Bambu Lab H2C. Spec sheet (Bambu's PDF in [`reference/printer/`](reference/printer/bambu-h2c-spec-sheet.pdf); pieces up to about 30 × 32 × 32 cm, hotends, flow, Vortek), what it means for printed props, and a rough printer-hours budget for the course** |
| **[Hole 5, the Arcade Board](holes/hole-05-ramp.md)** · [how it looks](holes/hole-05-look.png) · [plan](holes/hole-05-plan.png) · [cutting](holes/hole-05-cutting.png) · [round 1 ideas](holes/hole-05-ideas.png) | **16 Dec, round 2: the team member chose idea B. Claude's design: putt up a 12° plywood ramp into six holes in a 3-2-1 pyramid, with a gutter and a Coney Island arcade sign; 253.5 × 82.4 cm in two modules; two 12 mm and one 3.6 mm sheet (S$59.23), ≈ S$160–240 in all; model odds and the build order. Drawn by `tools/make_hole05_build.py`; odds by `tools/hole05_board_sim.py`. Proposal, not decided** |
| **[The Yard, to scale](floorplan/yard/yard-plan.png)** · [the team's measured sketch](floorplan/yard/source-sketch-2026-12-15.png) | **15 Dec, current: the new venue. Main room 15 m across and HeartTots Room 4.5 m wide (measured); both ≈ 14 m deep (estimated); ≈ 150–170 m² for golf. Drawn by `tools/make_yard_sheets.py`** |
| **[Hole 7, the bridge](holes/hole-07-bridge.md)** · [drawing](holes/hole-07-plan.png) | **16 Dec, round 1: Claude's reading of the slide, for the team to correct. A level bridge with no walls over a felt river, so line is the test; Brooklyn Bridge rather than the slide's Golden Gate; deck width against how many putts stay on; why patterned metal planks don't roll; the towers on the H2C; cables that don't act as rails. Drawn by `tools/make_hole07_sheet.py`** |
| **[Hole 1 drawing](holes/hole-01-plan.png)** · [measurements only](holes/hole-01-plan-simple.png) · [cutting diagram](holes/hole-01-cutting.png) | **15 Dec, version 2 (round 4): Liberty Island with the statue in the middle on a PVC pipe bumper and the cup behind her; a hollow plywood island; the ramp standing on the floor; 359 × 164 cm, from above and the side; and where every piece comes from on two 12 mm sheets and one 3.6 mm sheet (S$59.23), all in cm** |
| **[Hole 1 statue print files](holes/hole-01-statue/README.md)** · [printing handoff](holes/hole-01-statue/HANDOFF-printing-kracken-60cm.md) · [model credits](reference/statue-models/README.md) | **15 Dec: the Statue of Liberty ready to print on the H2C, for two downloaded CC BY models (a bronze scan and The Kracken's) at 45 and 60 cm. Each is three pieces plus pins, with previews, a 1:1 drilling template for the bumper disc, and estimates. Made by `tools/make_statue.py`. Decided 15 Dec: The Kracken's model at 60 cm; the handoff tells whoever prints it (and their Claude) the files, settings and what to send back** |
| **[Backlog](docs/backlog.md)** | **15 Dec: every earlier route, why it was parked, what's reusable, the auditorium in brief, and the full project memory as of 11 Dec. Every row below this one is backlog** |
| [Reference decoder](docs/02-reference-decoder.md) | What each inspiration photo really is, and what to copy |
| [10-hole spec sheet](docs/03-hole-spec-sheet.md) | Build standard plus the 10 holes, for the builder and turf supplier |
| **[Kulnari benchmark](docs/13-kulnari-benchmark.md)** | **The team's visit to Kulnari Mystery Golf (24 Nov; written 26 Nov). A library of 14 of its 18 holes with stills and a footage index ([`reference/kulnari/`](reference/kulnari/README.md)), ten lessons, a logic check of the team's observations, and a gimmick catalogue** |
| **[The pilot hole](docs/23-pilot-hole.md)** · [build sheets](pilot/hole8-build-sheets.pdf) · [3D prints](pilot/print/preview.png) | **11 Dec: go deep on one hole first. The plan logic-checked; the ten holes ranked for a first build; hole 8 Hot Dog Cart recommended over Times Square; four build sessions with freeze points, ten tests, a cut list for four plywood sheets, a S$790 shopping list and 3D-printed jigs and parts; the rest in a learning order, and a calendar gap of about 100 volunteer-hours. Proposal, not decided** |
| **[A DIY course on about S$3k](docs/22-diy-3k-build.md)** | **28 Nov: a team member asked for a DIY build on S$3k that looks clean and sturdy. ChatGPT's materials list fact-checked (partly right: plywood and putters undercounted about 3×, the wrong surface and rails, transport and contingency missing); one-sheet plywood deck modules with fascia rails and wrapped carpet; ten simplified New York holes; a costed list (S$3k only just, S$3.5k realistic, S$4k with LED glow); volunteer hours, schedule and risks. Proposal, not decided** |
| **[New York iteration 1](docs/14-new-york-iteration-1.md)** | **27 Nov: ten redesigned New York holes after Kulnari (terraces, curling, a cup in a bun, a rally-hill bridge, a banked wave, curves, left-in-right-out subway tubes, an elliptical bank, plinko), adversarially reviewed. About S$12–13.5k after cuts, S$2.1–3.7k more than route C like for like, and 19 carpenter-days. Proposal, not decided** |
| [Working papers](docs/working-papers/README.md) | 26–27 Nov: the raw agent outputs behind docs 13 and 14 (full hole library, research with sources, designs A and B, the full review). The docs win where they differ |
| **[New York Countdown](docs/10-new-york-concept.md)** | **18 Nov (later): the ten New York holes, how each is built and why it holds up, the LED glow, layout v3 and decisions for G1** |
| **[Layout v3](floorplan/layout-v3-nyc.png)** | **The ten holes inside the golf zone, two districts and one hub, with every clearance checked** |
| [The city concept](docs/09-city-concept.md) | 18 Nov: the city brief, logic-checked. Its look is superseded by New York Countdown; play order and capacity still apply |
| **[How to message the suppliers](docs/17-how-to-contact-suppliers.md)** · [lane sheet to attach](docs/17-lane-sizes-for-suppliers.png) | **24 Nov: step by step for each channel (1688 chat, WhatsApp, email, WeChat, Alibaba, Taobao), who to contact today and who not to, the messages in English and Chinese, a follow-up, useful replies, red flags, and the Singapore suppliers. Corrects the GL025 area to 102.5 m² of lane rectangles** |
| **[China factories for custom lanes](docs/21-china-factory-contacts.md)** · [contact list (CSV)](docs/21-china-factory-contacts.csv) | **22 Nov: the browsing agent's results, checked. One product fits: the PGM GL025 modular putting green (5 cm interlocking tiles, a 3 cm lip, putting turf; ≈ S$4.5–5k for our 83 m² before freight). It's a deck, not a rail, so the rails stay local. Shortlist, gaps, a GL025 message in English and Chinese, and next steps for Tue 24 Nov. Nothing contacted** |
| **[Round-2 brief for a browsing agent](docs/16-sourcing-agent-brief-round-2.md)** | **23 Nov: hand this to a new agent. Same method as round 1, done thoroughly: find a lane maker independent of PGM, look for lanes with a real rail, trace and verify every factory, and log every search so the coverage shows. Results due end of Tue 24 Nov** |
| [Brief for a browsing agent](docs/15-sourcing-agent-brief.md) | 21 Nov: the brief the agent worked from (Taobao, 1688, Pinduoduo, Alibaba; research only). Its handback is in [supplier evidence](reference/supplier-evidence/2026-11-22-sourcing-agent/) and merged into the China factories note |
| **[The auditorium from photos](docs/20-auditorium-from-photos.md)** | **19 Nov, revised 20 Nov: the back wall is now estimated ≈ 20 m past the golf limit (the team's sense of the room and the old cable plan; the photos said ≈ 10 m); the delay screen is two screens, one over each runway edge. Heights of the ceiling, trusses and screens, wall finishes, exits, and what that makes more and less possible. Five quick measurements to settle it** |
| **[Auditorium plan v2](floorplan/auditorium-simplified.png)** | **18 Nov: the team's tape measurements and the golf zone (stage side of a line 27 m from the stage front). Not-measured items are dashed** |
| [Zone options](floorplan/zone-options.png) · [Plaza layout v2](floorplan/layout-draft-plaza.png) | Superseded by the golf zone (18 Nov), and drawn on the old cable-plan geometry: 10 holes as two districts at the runway tip |
| [Draft layout v1](floorplan/layout-draft-zone-a.png) | Superseded: 10 holes in a line in Zone A |
| **Concept renders** (predate the city concept) | What the course looks like: [holes, Neon](concepts/holes-neon.png) · [course, Neon](concepts/course-neon.png) · [holes, Carnival](concepts/holes-carnival.png) · [course, Carnival](concepts/course-carnival.png) |
| [Scale and budget](docs/08-budget-model.md) | Movable formats, quantities, person-days, four cost scenarios, levers |
| **[Route C: carpenter + volunteers](docs/11-route-c-carpenter-build.md)** | **18 Nov: how to do New York for S$6–10k: what changes, hole by hole, a costed plan (≈ S$10.9k, ≈ S$9.8k with cuts), who does what, the cut list, schedule and risks** |
| **[Carpenter's pack](carpenter-pack/countdown-golf-carpenter-pack.pdf)** · [what a carpenter needs](docs/12-carpenter-pack.md) | **18 Nov: 16 A3 drawing sheets for route C (details, every hole, materials), plus a plain-English guide to what a carpenter needs and how to read the drawings** |
| [Singapore benchmark visits](docs/18-singapore-benchmark-visits.md) | 22 Nov: the three mini golf courses open in Singapore (Kulnari indoor, Dino Putt, UltraGolf), what to study at each, and a scorecard for team visits |
| [Rental options](docs/19-rental-options.md) | 18 Nov: what can be rented (only single carnival putting lanes locally), how good and how customisable it is, how to book it, and asking builders for a hire-basis price |
| [Quote-request templates](docs/06-rfq-templates.md) | Messages for builders, turf suppliers, rental companies, factories and a freelance carpenter |
| [Operations and safety](docs/07-operations-and-safety.md) | Throughput, staffing, kit and safety checklist |
| **[3D model, iteration 1](status/countdown-golf-3d-iter1.html)** | **27 Nov: the ten iteration-1 holes (doc 14) at true size on layout v4, reviewed against doc 14. Published privately as an Artifact; offline copy in `status/standalone/`** |
| [Status page](status/countdown-golf-status.html) | 18 Nov: one visual page with the gates, what's decided, today's changes, the plaza layout, capacity and cost. Published privately as an Artifact |
| [3D view](status/countdown-golf-3d.html) | The New York holes on layout v3, to scale, inside the auditorium as the photos show it (19 Nov: black walls and ceiling, stage screens, trusses, exits, console), with three lighting set-ups, a tee view of each hole, full screen, and a walk mode at human scale (child, average adult or tall adult). Published privately as an Artifact |
| [Project brief](docs/project-brief.md) | Original context, floorplan decode, earlier research and the **decision log** |
| [`CLAUDE.md`](CLAUDE.md) | Project memory for Claude Code sessions |

## Status (15 Dec 2026)

See the top of [`CLAUDE.md`](CLAUDE.md): the pivot, the open questions (venue, 8 or 10 holes, 10 minutes a team, scoring) and the decisions so far. The decision log is at the end of the [project brief](docs/project-brief.md).

## Folder map

```
docs/          planning documents; 24-team-deck.md and 25-printer-h2c.md are current, backlog.md summarises the rest; working-papers/ holds raw agent outputs
holes/         one working sheet per hole of the team's deck (15 Dec onward); hole-01-statue/ holds the statue's print files
floorplan/     auditorium plan v2, dimensions JSON (v2; v1 kept), draft layouts, source sketch and screenshots
reference/     inspiration photos and video stills; team-deck-2026-12-15/ is the team's deck; statue-models/ the downloaded statue models and credits; printer/ the H2C spec sheet; kulnari/ is the benchmark footage index and stills
concepts/      isometric concept renders of the holes and the whole course (two art directions)
pilot/         the pilot hole's build pack (hole 8): build sheets PDF/PNG, cut list, print/ (OpenSCAD parts, STLs)
tools/         requirements-3d.txt (pinned libraries for printable models) · make_statue.py (hole 1 statue print files) · make_yard_sheets.py (The Yard plan and hole 1 drawing) · make_hole02_sheets.py (hole 2 drawing and cutting diagram) · make_cut_list.py (the all-holes plywood cut list) · make_hole05_sheets.py (hole 5 round 1 ideas) · make_hole05_build.py (hole 5 look, plan, cut list) · hole05_board_sim.py (hole 5 putting model) · make_pilot_hole.py and make_pilot_prints.py (pilot pack) · video_sheets.py (frames and overview sheets from clips) · make_floorplan.py (plan v2) · make_layout_nyc.py (layout v3, checks, 3D data) · make_layout_svg.py (layout v1) · make_zone_options.py (zones, layout v2) · flow_sim.py (capacity) · make_concepts.py (renders) · make_standalone.py (offline copies)
tools/         requirements-3d.txt (pinned libraries for printable models) · make_statue.py (hole 1 statue print files) · make_yard_sheets.py (The Yard plan and hole 1 drawing) · make_hole06_sheets.py (hole 6 drawings) · make_pilot_hole.py and make_pilot_prints.py (pilot pack) · video_sheets.py (frames and overview sheets from clips) · make_floorplan.py (plan v2) · make_layout_nyc.py (layout v3, checks, 3D data) · make_layout_svg.py (layout v1) · make_zone_options.py (zones, layout v2) · flow_sim.py (capacity) · make_concepts.py (renders) · make_standalone.py (offline copies)
```

Redraw the auditorium plan after editing `floorplan/auditorium-dimensions.json`:

```bash
python3 tools/make_floorplan.py floorplan/auditorium-dimensions.json floorplan --png
```

Regenerate layout v3 and the 3D page's hole data after moving a hole (the script fails if a clearance breaks), then rebuild the offline copies:

```bash
python3 tools/make_layout_nyc.py floorplan/auditorium-dimensions.json floorplan --png --inject status/countdown-golf-3d.html
```

```bash
python3 tools/make_standalone.py
```

Regenerate the old v1 layout (v1 geometry) after editing its dimensions or hole plan:

```bash
python3 tools/make_layout_svg.py floorplan/auditorium-dimensions-v1-cable-plan.json floorplan/layout-draft-zone-a.svg
```
