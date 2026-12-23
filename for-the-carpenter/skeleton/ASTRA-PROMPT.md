# Prompt for GPT-6.3 Astra: draw the two manuals

> **Out of date since 24 Dec:** holes 3, 6 and 7 have new pieces (now 20, 30 and 45). Use the woodcut sheets and the Carpenter Copy instead.

**How to use it:** open a new Astra chat, attach the files below, and paste everything under the line. Nothing here has been run in Astra: Claude can't reach it from this session.

**Attach** (all in this folder):
1. `skeleton-parts.json`: every piece with its true size, cut-outs and place in 3D. This is the source of truth.
2. `skeleton-cut-list.csv`: the same pieces as a table.
3. `MiniGolf-Carpenter-Copy.pdf` and `MiniGolf-Team-Copy.pdf`: the finished content to follow. Both already work as manuals if Astra's version isn't better.

**Before you use what comes back,** check three things against `MiniGolf-Carpenter-Copy.pdf`: the number of pieces in each hole (15, 26, 16, 32, 11, 29, 20, 14: 163 in all), the sizes in each table, and that no drawing shows an extra rib or a decoration. If an image and the cut list disagree, the cut list is right.

---

You are making two printed A4 manuals for a mini golf course of eight plywood frames: a **carpenter's copy** and a **team copy**. The carpenter has very little time and turned down earlier versions for being too complicated. Simple beats complete.

**Use only the attached data.** Every size, count and position is in `skeleton-parts.json`. Don't invent, round, add or remove a piece. If something looks wrong or is missing, ask me. Don't guess.

**Draw from the coordinates, not from imagination.** Write code that reads the JSON and renders it. Don't use a generated picture for any drawing that shows wood. Each piece is a flat 12 mm board: `point(u, v, n) = origin + u·U + v·V + n·N`, with `outline` in (u, v), `cutouts` in (u, v) and n from 0 to 12. Units are mm. For an exploded view, lift the decks up and slide the side boards outward. Don't move anything else.

**The carpenter's copy (18 pages or fewer, mm):**
- Page 1: eight small pictures of the finished frames, each with its piece count and sheet count.
- Page 2: how one standard box goes together, in four pictures. Holes 2, 3, 4, 6, 7 and 8 repeat it.
- Then two facing pages a hole. Left, **Cut**: a table (letter, piece, how many, size, shape), then a flat drawing of each piece that isn't a plain rectangle, then the sheet layouts. Right, **Build**: one exploded picture with the letters on it, at most five short steps, and the finished frame.
- Wood only. No statue, wheels, loop, poles, pipes, bumpers, signs, grass, paint or 3D prints, in words or pictures. The slots and holes for them stay.

**The team copy (cm on the team's own pages):** the same pages, plus one page before each hole showing the frame with our add-ons in colour, a table of what we fit ourselves, and what changed. Take the wording and sizes from `MiniGolf-Team-Copy.pdf`.

**Style:** black line drawings on white with light grey shading, one viewing angle throughout, letters in white circles, big bold step numbers. Short plain sentences: the reader may not have English as a first language. Every letter matches the cut list. No logos or trademarks.

**Before you hand it over,** count the pieces drawn for each hole and compare them with the table. Tell me the result hole by hole, and list anything you weren't sure of.
