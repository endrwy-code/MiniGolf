# Hole 4: working sheet

## Answers log

| Date | Who | What |
|---|---|---|
| 17 Dec | Team member | Replace the deck's Broadway hole (a marquee with three target holes worth 10/100/50) with an NYC subway car, seen from above: no roof, seats along both sides, grab poles down the middle, played from outside by reaching in "like a Sylvanian Families dollhouse". The sketch is `sketch-team-member.jpg`. They asked whether to print the colour work and paste it on the plywood instead of painting it. |
| 17 Dec | Team member | Round 1 answers: 3D-print the seats and poles? Would a high-fidelity interior make it more exciting? Both walls low. Can the floor be printed? Hole 6 sharing the subway theme is fine. Cup far at the end; "Mind the gap" dropped (not easy to build). Print, don't paint, detail: yes, course-wide. Claude's check: `README.md` round 2. |

## Round 1 (17 Dec): Claude's reading and check

Claude's first reading of the deck's Broadway hole, before the team member replaced it:
- a printed tower and marquee;
- three target holes worth 10/100/50;
- a red-carpet lane.

It clashed with:
- hole 5, also "aim at holes for a score";
- the course's stroke scoring.

The subway car fixes both. The check is in `README.md`.

### Reach over a wall

- A putter shaft leans at about 70° to the ground, so at a horizontal distance d from the ball it is about 2.75·d high.
- To clear a wall of height h, the ball must be at least h ÷ 2.75 inside it:

| Wall height | Ball at least this far in |
|---|---|
| 20 | 7 cm |
| 30 | 11 cm |
| 45 | 16 cm |
| 60 | 22 cm |

- The seats (about 10 deep) already keep the aisle about 10 cm off the wall, so walls up to about 30 suit the side you stand on.
- The design rules' 60 cm reach limit means a car up to about 70 wide is playable from one side.
- Check this with a real putter and a box before cutting.

### Scale

- A real car is about 3.05 m wide and about 15–18 m long (estimate from general knowledge, not measured).
- At 70 wide (about 1:4.4) a true-length car would be over 3.4 m, so shorten it to 250–300.
- Show one or two door sections.

## Round 2 (17 Dec): printer-hours for the seats

- Six benches ≈ 60 × 10 × 8 each, printed as 30 cm halves (12 pieces). A half with 2.4 mm walls and 10% infill is ≈ 500 cm³ ≈ 600 g; at a real 15–25 mm³/s on the 0.6 mm hotend, ≈ 6–9 h each, so ≈ 70–110 h in all. Too much: only ≈ 70–150 h are left for the course (`STATUS.md`).
- Thin seat covers (≈ 30 × 10 × 1, ≈ 60 g) are ≈ 1 h each, ≈ 12 h for twelve. All estimates; slicing gives the real numbers.
