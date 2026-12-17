# Hole 4: print artwork brief and ChatGPT prompts (17 Dec)

**How to make it:** use ChatGPT for the *pictures* (windows, doors, ads, the cab, the floor texture). Then lay each panel out at full size in a design app such as Canva, and add all the *text* there.

**Why not one AI image per panel:**
- ChatGPT makes images of about 1536 × 1024 px at most, in square, 3:2 or 2:3 shapes. A 120 × 35 panel is 3.4 : 1, and printing it sharp needs about 4800 × 1400 px.
- AI images also garble words and slip in real logos.

**Printing:**
- At 100 dpi at full size (enough when viewed from 1 m or more), a 120 cm panel is 4724 px long.
- Export each panel as a PDF at its real size, plus 2 cm of bleed on every edge (the margin that wraps round or is trimmed off).
- Ask the shop which file format and resolution they want.

**No real logos (design rules):**
- No MTA logo, no coloured line circles with letters or numbers, no real ad brands.
- Use a made-up line: **"The Countdown Line"**, with a clock-face emblem instead of a bullet.
- Destination: **"TIMES SQ · 2027"**.
- Ads: made-up Broadway shows (the nod to the old hole 4).

## The panels (cm, before bleed)

| # | Panel | Size | Qty | What's on it |
|---|---|---|---|---|
| 1 | Outer wall, module 1 | 121.2 × 35 | 2 (left, right) | Bottom 10: wheels and running gear. Above: brushed steel body, a coloured band, windows, doors at 31.2 (25 wide) and a half door at the far end (108.7–121.2) |
| 2 | Outer wall, module 2 | 120 × 35 | 2 | Half doors at both ends (0–12.5 and 107.5–120), windows between |
| 3 | Outer wall, module 3 | 121.2 × 35 | 2 | A half door at the start (0–12.5), a door at 77.5–102.5, windows |
| 4 | Inner wall, each module | 120 × 25 | 6 | Window band, ad cards above the windows, a line map over one door; doors at the same places as outside (less the 1.2 end wall on modules 1 and 3); the bottom 10 hides behind the seats and door boards |
| 5 | Car floor, each module | 120 × 60 | 3 | Speckled grey non-slip floor; yellow edge strips at the doors. Module 3: the shop prints it whole; the cup hole is cut at home, centred 90 from its tee-end edge |
| 6 | Tee-end wall, inside | 60 × 25 | 1 | The end door to the next car, a small window, a "NO RIDING BETWEEN CARS" plate |
| 7 | Cab-end wall, inside | 60 × 25 | 1 | The driver's cab door, a small window |
| 8 | End walls, outside | 62.4 × 35 | 2 | The car's front: headlights, the destination sign "TIMES SQ · 2027", the clock emblem. Bottom 10: running gear |

- Mirror panels 1–3 for the right side, so the doors line up across the car.
- **Total ≈ 7.2 m², ≈ 8 m² with bleed.**
- The seat fronts and door boards are painted (stainless grey), not printed. The seat tops are 3D-printed (team, 17 Dec).

## The prompts

**Run prompt 0 first, then add "in the same style as before" to each of the others.**

**0. Style anchor**
> Flat vector illustration style for a New York City subway car model, seen straight on, no perspective. Brushed stainless steel body, one horizontal band in deep blue, black rubber window seals, warm interior light. Clean shapes, crisp edges, limited palette: steel grey, deep blue, black, warm yellow, a touch of red. Retro-modern, slightly playful, as for a premium mini golf course. No text, no logos, no letters, no numbers, no real transit agency symbols. Show it as a style sheet: a window, a door pair and a wheel truck, on white.

**1. Window, outside**
> Same style. One subway car side window, seen straight on from outside, 3:2 landscape, filling the frame. Through the glass: a lit interior with a grab pole and the shapes of a few seated passengers in silhouette. The steel body around the window has rivets and a thin blue band below. No text, no logos.

**2. Door pair, outside**
> Same style. A closed pair of subway car sliding doors, seen straight on, 2:3 portrait, filling the frame. Brushed steel, a narrow window in each door, black rubber edges where they meet, a small orange door light above. No text, no logos.

**3. Running gear strip**
> Same style. The underside of a subway car seen from the side: two bogies (wheel trucks) with two wheels each, springs, a third-rail shoe and dark equipment boxes between them, on a dark shadowed background. 3:2 landscape. Make the left and right edges blend into plain dark grey so it can repeat. No text.

**4. Inside: window band**
> Same style. The inside wall of a subway car seen straight on, 3:2 landscape: two windows showing a dark tunnel with streaks of light, a horizontal steel strip below them, and an empty ad frame above them (a long white rectangle). No passengers, no text, no logos.

**5. Ad cards (make 6, one show each)**
> Same style. A subway car advertising card, 3:1 wide, for a made-up Broadway musical called "[NAME]". Bold theatrical poster design: [IDEA]. Leave a clear space at the left for the title; do not draw any letters (the title will be added later). No real shows, brands or logos.

Made-up shows to use:
- "Midnight on 42nd": a top hat and confetti.
- "The Ball Drop": a glowing ball on a pole.
- "Hole in One!": a golf ball in a spotlight.
- "Uptown Express": a train in neon.
- "Lady Liberty Sings": a torch and stars.
- "The Last Train Home": a clock at 11:59.

**6. Floor texture (seamless)**
> A seamless, tileable texture of a subway car floor seen from directly above: grey rubber with small light and dark speckles, very slightly worn. Even lighting, no shadows, no objects, no text. Square.

**7. Cab front (outside end)**
> Same style. The front end of a subway car seen straight on, 2:3 portrait: a flat steel face, two headlights, a front window with a dark cab behind it, an empty destination sign box at the top (a black rectangle with nothing in it), and an empty white circle under it where an emblem will go. No text, no letters, no logos.

**8. Inside end doors**
> Same style. The inside end wall of a subway car seen straight on, 3:2 landscape, with a single narrow steel door in the middle and a small window in it, grab rails either side. No text.

**9. Clock emblem**
> Same style. A simple round emblem: a clock face showing 11:59, steel-blue on white, bold and graphic, for a made-up subway line. No letters or numbers anywhere. Square, plain white background.

### Then in Canva (or similar), per panel

1. Make a custom size at the panel's size plus 2 cm on each edge, e.g. 125.2 × 39 cm for panel 1.
2. Place the pieces at the positions in the table: doors at the door positions, windows between them, the running gear along the bottom 10.
3. Add the text yourself:
   - show titles on the ads;
   - "TIMES SQ · 2027" on the destination sign;
   - "The Countdown Line" by the doors;
   - a car number such as "1231".
4. Export as PDF, print quality.

## Where to print (near Paya Lebar; found by web search 17 Dec, not visited or phoned)

| Shop | Where | Why | Check |
|---|---|---|---|
| The One Inkjet | Citipoint, 152 Paya Lebar Rd | Large format and exhibition printing; a sticker product up to 150 × 300 cm | Walk-in? Matte laminate, anti-slip floor laminate, price per m², lead time |
| Magic Print SG | 140 Paya Lebar Rd, #08-09 | Lists floor sticker printing | Walk-in, the anti-slip rating, price |
| PrintCity | Ubi Techpark (+65 3129 8057) | Anti-slip laminated floor graphics, matte or gloss; self-collection | Price, lead time |
| Rainforest Gift Services | 1085 Eunos Ave 7A, #03-18 (about 8 min walk from Paya Lebar MRT) | Walk-in sticker and decal shop since 2002 | Do they do large-format custom prints? |

- One printer elsewhere quotes **3–5 working days** after the artwork is confirmed. Christmas is a public holiday, so **send the artwork by Mon 21 or Tue 22 Dec.**
- **Ask for an A4 sample of the floor laminate first,** and roll a golf ball on it stuck to plywood. Anti-slip laminates are rated R9 (smoothest) to R11, and a rougher one may make the ball roll unevenly. Ask for the smoothest anti-slip they have.
- Sources:
  - https://www.oneinkjet.com/mobile/prod/ultra-clear-pvc-sticker-uv-print
  - https://josaimaging.com/blog/paya-lebar-printing-shops-singapore
  - https://www.magicprint.com.sg/sticker-printing/floor/
  - https://www.printcity.com.sg/floor-sticker-printing
  - https://rainforestgift.com.sg/
  - https://landmarkprint.sg/product/floor-sticker-printing-with-floor-lamination/
  - https://creativesign.sg/vinyl-sticker-printing-singapore/
