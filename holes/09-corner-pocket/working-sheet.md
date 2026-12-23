# Hole 9, Corner Pocket: working sheet

The short design is in `README.md`. This file keeps the reasoning, the model and the answers log.

## 1. The idea (team member, 23 Dec)

"Pool with minigolf", with a photo of a golf-pool table: an orange-railed green, six pockets, two putters and a triangle of numbered golf balls. "Design something similar in complexity to the stuff we have now." The photo isn't saved here (someone else's picture).

**Verdict: a good idea, partly right as pictured.**

- **Right:** it's a plain level box, so it's one of the easiest holes to build. Everyone knows pool, and it's the only hole where you hit another ball.
- **Wrong for us:** a full game with a triangle of 15. It would take far longer than 4 minutes and block the course, and golf balls on grass don't break apart like pool balls.
- **Missed:** hitting one ball into another multiplies your aiming error. From 60 away, 1° off with the putter sends the other ball about 14° off (60 ÷ 4.27). So the balls start near the pockets.

## 2. The model (`tools/hole09_pool_sim.py`)

An estimate, not a measurement. Its assumptions are at the top of the file; it uses hole 5's spreads for the three kinds of player. 400 players a cell, so the numbers can move by about 0.2. Each player always picks the easiest pot, and the model ignores balls that are awkward to reach at a rail, so real scores will be a bit higher.

Average score, groups of four sharing the table, cap 6 (assumed):

| Start | Grass: good / average / beginner | Carpet |
|---|---|---|
| **Five on spots, a potted ball goes back (the design)** | **1.6 / 2.8 / 3.8** | **1.6 / 2.6 / 3.7** |
| Five on spots, a potted ball stays out | 2.2 / 3.1 / 3.8 | 2.1 / 3.0 / 3.9 |
| Closer to the pockets, goes back | 1.7 / 2.8 / 3.8 | 1.6 / 2.8 / 3.8 |
| Five in a tight pack, goes back | 3.2 / 3.8 / 4.7 | 3.1 / 3.9 / 4.8 |

- **Why a potted ball goes back:** if it stays out, the first two players take the easy balls. On grass the average player going first scores 2.6 and the one going fourth 3.8. With the balls going back, all four score 2.7–3.0.
- An earlier run with the 8 ball alone: average player 4.0, and half the beginners reached the cap. Dropped.
- Balls 3 and 4 are the easy ones (side pockets). 1, 2 and 8 are for show-offs: from 145 away, 1° off with the putter becomes about 35° off.

## 3. Sizes

- **Pockets:** centres 7 from both rails. Closer, and the hole would meet the cross piece at the end. Side pockets are at 120, half way.
- **The joint is at 132,** not 120, because the side pockets are at 120 and two cross pieces stand at a joint.
- **Corner boards:** without them a ball can stop in the corner behind the pocket (its centre 6.9 from the pocket's centre, the hole's radius 5.4).
- **Spots** (from the tee-end rail, from the right rail): 1 at 200, 103; 2 at 200, 17; 3 at 101, 96.5; 4 at 101, 23.5; 8 at 160, 60. From the middle of the tee line, 1 to 4 are close to straight shots.
- **Checked by computer:** no two pieces overlap, the decks are held up, no pocket is over a cross piece. Nothing is built.
- **Not added to `tools/make_cut_list.py`:** that's the superseded 360-piece order. It's also not in the simple version's files, so the carpenter's copy stays at 163 pieces until the team decides.

## 4. Questions for the team

1. **In or out?** Swap it for hole 6 (Claude's recommendation), add it as a ninth hole, or leave it?
2. **Has a carpenter started on hole 6?** If so, the swap saves little.
3. **The rule:** pot any one ball and you're done, and the potted ball goes back on its spot. OK?
4. **A ball against the near rail:** the putter can't get behind it from outside. You said no to a "move it one putter-head" rule on hole 4. On this hole it matters more; allow it here?
5. **Look:** orange rails like the photo, or dark wood like an old New York pool hall?

## 5. Second review (23 Dec, a fresh-context check on paper)

No blockers: the sizes, the cut list and the model hold. Fixed since: a warning about screws near the pockets, marks and screw places for the corner boards, holes exactly to size (10.8 since 23 Dec), the potted ball going back on its spot, the deadline, and the grass saving (only true with carpet).

## 6. Answers log

Nothing yet.
