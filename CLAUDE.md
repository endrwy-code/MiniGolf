# Countdown party mini golf: project memory

Claude Code loads this file at the start of every session, so keep it short and put the detail in the files it points to. Cloud sessions start from a fresh clone, so anything not committed is lost. After a decision: update "Decided" below, add a dated row to the decision log at the end of `docs/project-brief.md`, then commit and push.

## Where things stand (16 Dec 2026)

- **The pivot (15 Dec, a team member, after the team sat down together):**
  - **The factory route is dropped.** A Taobao seller quoted ≈ S$12k, ≈ S$3k of it shipping from China.
  - **Budget: about S$3–4k at most.**
  - **The team builds it.** Off-the-shelf and found objects (skate ramps, kids' slides, rounded inflatables, bike wheels, PVC pipe, buckets, mini hoops, sand), cut and joined with wood or planks. 3D printing for parts that need precision or detail. A contractor only for big or precise cuts.
  - **Practical beats perfect.** "It's not a coding project": it must not look low quality, but uniform top quality everywhere isn't the goal.
  - **Buy in person in Singapore.** Speed matters more than the last dollar.
- **The working plan is the team's deck:** `docs/24-team-deck.md`, transcribed, with slide images in `reference/team-deck-2026-12-15/`. It has ten hole ideas, eight of them placed on a new floor plan. Nothing in it is fixed.
- **How we work now:** hole by hole, starting with hole 1, each in a working sheet in `holes/`. Hole 1 (`holes/hole-01-liberty.md`) is **settled (16 Dec)**. Hole 1's **version 2** (section 7, changes explained in section 8) is the team member's Liberty Island design:
  - the statue in the middle on a 160 mm PVC pipe bumper, the cup 35 cm straight behind her (no ace), water at floor level round a hollow 10 cm plywood island; the ramp stands on the floor (no step);
  - water: +1 stroke, replay from where you just played;
  - 359 × 164 cm;
  - plywood: two 12 mm sheets and one 3.6 mm sheet, S$59.23 at Sing Mah Hup Kee (Eunos); the team member is phoning them;
  - drawings `holes/hole-01-plan.png`, `holes/hole-01-plan-simple.png` (measurements only) and `holes/hole-01-cutting.png`, in cm;
  - the statue: **The Kracken's model at 60 cm** (decided 15 Dec, "the cleaner one"; CC BY 4.0, credit at the hole), three pieces on the H2C, ≈ 1 kg and ≈ 15–25 h (estimate). Files and a handoff for whoever prints it (`HANDOFF-printing-kracken-60cm.md`) in `holes/hole-01-statue/`, made by `tools/make_statue.py` (§8.7);
  - left to do: plywood (the call), printing, building; the stroke cap is now course-wide. Claude helps the team member refine their own mental model: asks questions, drills, fills gaps with checked facts, finds walk-in sources. Claude doesn't do all the thinking.
- **Hole 2 (Bike wheels, `holes/hole-02-bike-wheels.md`), 16 Dec:** the team member's answers: four half wheels facing the player, the ball always goes round, medium, buy the wheels, the New York touch later. Claude's proposal, waiting for confirmation: 122 × 487 cm, built as four modules on 6 cm ribs (the cup needs depth), 16-inch wheels (§6–7). Cut list: three 12 mm sheets, S$71.22 (§7.3, `holes/hole-02-cutting.png`); drawing `holes/hole-02-plan.png`; both from `tools/make_hole02_sheets.py`. Walk-in wheel sources §6.5.
  - open: the stroke cap (§8.5). Claude helps the team member refine their own mental model: asks questions, drills, fills gaps with checked facts, finds walk-in sources. Claude doesn't do all the thinking.
- **Hole 6, Pipes** (`holes/hole-06-pipes.md`), round 3 (16 Dec). The team member wants the L kept, and pipes that twist and surprise, with clear lucky and unlucky ones, short enough that no ball gets stuck. Claude's proposal, not decided (§6, `holes/hole-06-L-box.png`): a 14 cm raised deck under leg 1 and the corner; a 70 cm lidded box just after the corner; three 110 mm pipes, each 70 cm and downhill all the way. Express (lucky) goes to the cup line, Local (middle) beside the cup, and Wrong way (unlucky, the middle mouth) crosses over Local into a tray: back to the tee. Round 2's crossings clashed across the pipes' full width; `tools/make_hole06_sheets.py` now checks that. Open: §6.5.
- **Hole 7, the bridge (`holes/hole-07-bridge.md`), round 1 (16 Dec):** the team member asked for Claude's reading first, to correct. Drawn in `holes/hole-07-plan.png` (from `tools/make_hole07_sheet.py`). Claude's reading:
  - a level bridge with no walls, so line is the test; a ball off the edge falls into the river (blue felt at floor level), with hole 1's water rule;
  - Brooklyn Bridge rather than the slide's "golden state" (Golden Gate, San Francisco);
  - deck 25 × 180 cm, smooth metal on plywood; 360 × 132 cm overall;
  - questions in §4; nothing decided.
- **Printer:** one Bambu Lab H2C; pieces up to about 30 × 32 × 32 cm (spec sheet in `reference/printer/`); roughly 150–200 printer-hours for the whole course before 31 Dec (estimate). `docs/25-printer-h2c.md`.
- **Hole 5 (`holes/hole-05-ramp.md`) is on round 2 (16 Dec): the team member chose idea B, the Arcade Board.** Claude's design (section 9, a proposal):
  - putt up a 12° varnished-plywood ramp into six holes in a 3-2-1 pyramid (scores 3, 2, 1), with a gutter for overhits; adversarially reviewed 16 Dec, nine fixes made (§9.11);
  - "putt once more, +1" after a miss;
  - a Coney Island boardwalk arcade look;
  - 253.5 × 82.4 cm in two modules;
  - plywood: two 12 mm sheets and one 3.6 mm sheet, S$59.23; ≈ S$160–240 in all (estimate);
  - drawings `holes/hole-05-look.png`, `-plan.png` and `-cutting.png` (from `tools/make_hole05_build.py`); odds from `tools/hole05_board_sim.py`;
  - questions in section 9.10, including how hole 4 (same room, also aim-at-holes) should differ and what joining holes 5 and 6 means.
- **Everything before 15 Dec is backlog:** `docs/backlog.md` covers each earlier route, why it was parked, what's reusable, and the full 11 Dec memory, word for word. Old hole numbers (docs 10, 14, 22, 23) don't match the deck's.
- **Calendar:** event Thu 31 Dec; 16 days from 15 Dec, with Christmas between. It isn't known whether anything was built from the 11 Dec pilot plan (hole 8 Hot Dog Cart, doc 23). Ask.

**The venue (15 Dec, a team member): "The Yard (TLR 1)", not the auditorium.** Golf goes in the main room (with the stage) and the HeartTots Room to its left; the entrance area isn't used.
- **Measured:** main room 15 m across; HeartTots Room 4.5 m wide; Media Control Area 6.45 × 3 m; 6.7 m of the side taped.
- **Estimated:** both rooms ≈ 14 m deep (13–15 m), from the sketch's proportions.
- **Floor for golf:** ≈ 150–170 m² after the stage, the media area, the door paths and a strip in front of the stage, so ≈ 19–21 m² a hole for 8 holes (including standing room).
- Plan: `floorplan/yard/yard-plan.png` (from `tools/make_yard_sheets.py`); the team's sketch: `floorplan/yard/source-sketch-2026-12-15.png`. Every auditorium file in `floorplan/` is backlog.

**Open: ask before assuming.**
- The depth of both rooms (tape the rest of the side). Is the External Meeting Room in? Do other activities share these rooms?
- 10 holes for now, probably pruned to 8 (team member, 15 Dec).
- "10 min/team (4pax)": the team member answered "I think we need 1 per person". One putter each, or about a minute per person per hole (then a group takes 30–40 min for the course)? Ask again.
- Scoring: explained 15 Dec (strokes, points, or no scorecards); not chosen.
- Stroke cap for the whole course (e.g. 5, then pick up): raised on hole 1, where every splash costs a stroke; not chosen.
- Who builds, when, and where; which tools are owned (the team will work it out); the printer's combo and hotends.
- The venue's fire rules for foam (XPS burns) and turf.

## The event (team deck, 15 Dec)

- **Entry:** S$10 early bird, S$12 at the door (free pastry, a photo-booth strip and the event).
- **Mini golf:** free, first come first served.
- **Alongside it:** a Vinyl Concept Cafe, food, a DJ, pin making, a vision board, NYC cards, custom skateboards and shirts or beanies (paid), life-sized and talking board games, and a photo booth.

## Decided by the team

- 16–17 Nov: a one-off countdown party on 31 Dec 2026; one night; temporary and movable; no permanent install; no reuse. **10 holes** (16 Nov), though the 15 Dec deck places 8: confirm.
- 18 Nov: theme **New York on countdown night** (Times Square feel). Holes like reference photo 07 (oversized everyday objects, pun sign) and photo 08 (found objects: bike wheels). Glow lighting like photo 06, but light enough to see. Every hole interesting to play and look at, and robust. Holes read as one city, and the story works in any order.
- 26 Nov, after the team played Kulnari: keep New York (Statue of Liberty, pizza); take Kulnari's gimmicks as inspiration.
- 23 Nov: the team's only marketplace account is Taobao (it also signs in to Tmall and 1688).
- 11 Dec (a team member): pilot hole 8 Hot Dog Cart. **Overtaken by 15 Dec** unless the team says otherwise.
- 15 Dec (a team member, after a team discussion): factory route dropped; budget about S$3–4k at most; DIY with found objects; the deck is the plan; earlier work goes to the backlog.
- 16 Dec (a team member): hole 5 is **idea B, the Arcade Board**: a ramp with several scoring holes, played for aim and pace (`holes/hole-05-ramp.md` §9; the size, rules and look are Claude's proposal).
- 15 Dec (a team member): the venue is The Yard (TLR 1): the main room and the HeartTots Room, with the measurements above. Hole 1 statue: "life-sized" means in proportion to the hole (playable, printable, visible), not person-sized; players play from outside the holes rather than standing on them.
- 15 Dec (a team member): hole 1's statue is The Kracken's model at 60 cm ("the cleaner one"; Claude's reading, over the bronze scan).
- 16 Dec (a team member): **hole 1 is settled**: version 2 as in `holes/hole-01-liberty.md` §7–8.
- Auditorium facts (team, 18–20 Nov) are in `docs/backlog.md` §3; that room is no longer the venue.

## Lessons from earlier work that still apply

Checked in earlier work; sources in `docs/backlog.md` §2.
- **Cups:** flush with the surface, sleeved, 60–68 mm deep, soft bottom, or the ball bounces out (doc 13 §5.3). A 110 mm uPVC drainage offcut makes the sleeve; cut the hole with a 111 mm hole saw.
- **Pace:** congestion was Kulnari's top complaint. Keep every hole short and use a stroke cap.
- **Ball physics:**
  - To climb a height h, a rolling ball needs v ≥ √(10gh/7) before drag (15 cm needs 1.45 m/s). Carpet drag ≈ 0.6 m/s² (doc 14).
  - In the 3D model a 3° crest held a stopped ball, so slopes need to be ≥ 5° or hard-faced.
  - A rolling ball rebounds off a rail at a steeper angle than a mirror would.
  - A gap of about 24 mm between parts traps balls.
  - A loop only runs on a hard, smooth surface.
- **Found objects need adapting.** Skate kickers are steep and curve up to launch; a golf ramp wants a flat 5–10° slope, smooth joints and side rails.
- **Robustness:** every hole has a fallback for a miss; no loose props; nowhere a ball can stop out of reach; nothing to trip on; props fixed down; think about where players stand.
- **No real logos or trademarks.** The round numbered subway "bullet" is close to the transit authority's licensed symbols (doc 13 §5.8).
- **Buying:**
  - Sing Mah Hup Kee (1078 Eunos Ave 6, the team member's price list, 15 Dec, incl. GST, 122 × 244 cm sheets): 3 mm S$10.79, 3.6 mm S$11.75, 5 mm S$14.99, 9 mm S$18.58, 12 mm S$23.74, 18 mm S$31.17. Cutting service unconfirmed; Chip Seng Timber in the same estate is listed as cutting.
  - Give sizes in cm (the team member asked, 15 Dec).
  - Plywood merchants (Sungei Kadut, Defu) mostly serve the trade: phone first. Many close Saturday afternoon and Sunday. They cut straight lines on a panel saw.
  - 8 × 4 ft sheets don't fit in a car.
  - Walk-in sources so far: `pilot/hole8-step-by-step.md` B.1 and `holes/hole-01-liberty.md` §4 (grass and edging at Garden Group, Kallang Pudding).
- **Trip points:** holes and queues mustn't add trip hazards or block doors. (The old auditorium's overloaded circuits are in the backlog.)

## How the team wants Claude to work

- The team are not mini golf experts, and they say so. Logic-check and fact-check every idea and claim they bring, and never do something only because they said it. Give a verdict (right, partly right or wrong) with the reason, say what's good, and say what they missed. Doc 13 section 5 shows the expected style.
- 15 Dec: help the team member refine their own picture rather than hand over a finished design. Drill hole by hole with questions, fill the gaps with facts, and find where to buy things in person, quickly. Practical over perfect.
- First iterations should be ambitious ("don't hold back because it's the first iteration"). The team expects to iterate, so build on the latest doc rather than starting again.
- Agents and workflows are welcome when they improve quality, but the team's usage limit matters. On 26 Nov a 15-agent video run used about 2.3M tokens and returned nothing, because images are re-sent every turn and agents that hit the limit lose everything they haven't written to disk.
  - Use about 4 agents rather than 15.
  - Give video or image agents overview sheets, and cap each at about 30 image reads.
  - Have every agent write notes to a file as it goes.
  - Verify a design with an adversarial reviewer before presenting it. In iteration 1 the review caught physics errors in six holes.
- Read images cheaply: start from overview sheets (e.g. `reference/kulnari/overview-*.jpg`) and the small deck slides, not single stills.
- Keep this memory lean. Detail goes in docs, sheets and the backlog; this file holds what every session needs.

## Working rules

- Keep measured and estimated values clearly separate. Never present an estimate as measured.
- Recommendations are not decisions until the team confirms them.
- The Yard's plan uses metres, with x across the main room from the HeartTots wall and y from the stage-end wall toward the entrance. (The auditorium files in the backlog use the team's planning-tool axes.)

### HOGC AI use guidelines

- Keep this repo private. It holds Internal data (floorplan, plans, schedules).
- Never add credentials, passwords, network or system configs, personal details of members or volunteers, giving or HR data, or anything about minors. If a person must be mentioned, anonymise them ("Member A").
- A team member must read, edit and own any output before it is used.
- Questions go to the AI Governance & Security Team.

### HOGC tech stack (if this becomes code, e.g. the 3D model)

- Node 20+; new projects use Node 26. Check `node -v`, `.nvmrc` and `engines`.
- Before adding or upgrading packages, run `npm audit` (or pnpm/yarn) and `osv-scanner scan source -r .` if installed. On Critical or High findings, stop and list the CVEs and fixed versions. Never run `audit fix --force` without approval.
- New packages: exact name, not deprecated or archived, released in the last 12 months, no open advisories, version at least 14 days old. Flag install scripts.
- Pin versions and commit lockfiles. Never print or commit `.env` or secrets; flag any that are committed.
- Use the secure-by-default skill for new projects if it is available.

## Where things are

- `docs/24-team-deck.md`: the current plan: the event, the floor plan, the ten holes as the team describes them, and the course-wide questions.
- `holes/`: one working sheet per hole: idea, facts, questions, answers log, sourcing; plus drawings (`hole-01-plan.png`) and print files (`hole-01-statue/`; source models and credits in `reference/statue-models/`). `holes/plywood-cut-list.md` (and `.png`, from `tools/make_cut_list.py`) is the plywood order and every cut for all holes so far: keep it in step when a hole changes.
- `holes/`: one working sheet per hole: idea, facts, questions, answers log, sourcing; plus drawings (`hole-01-plan.png`, `hole-07-plan.png`) and print files (`hole-01-statue/`; source models and credits in `reference/statue-models/`).
- `docs/25-printer-h2c.md`: the team's 3D printer (Bambu Lab H2C): specs, and what they mean for printed parts.
- `floorplan/yard/`: The Yard to scale and the team's measured sketch. `tools/make_yard_sheets.py` draws the room and hole 1 from tables at its top: change a number there and re-run, and keep it in step with the hole sheet. `tools/make_hole07_sheet.py` does the same for hole 7.
- `docs/backlog.md`: the earlier routes, what's reusable, the auditorium in brief, old open questions, published pages, and the full 11 Dec memory.
- `README.md`: an index of every file. `docs/project-brief.md`: the original context and the **decision log**.
- `reference/team-deck-2026-12-15/`: the deck's slides 1–13 (slide 14, a skate-ramp product page showing a child, isn't saved).
- Kulnari videos live only on a team member's computer. Heavy video work is better done locally (`reference/kulnari/README.md`).
