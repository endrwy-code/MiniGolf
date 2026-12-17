# Countdown party mini golf: instructions for Claude

A team is building a DIY indoor mini golf course for a one-night New York countdown party on **Thu 31 Dec 2026** at The Yard (TLR 1), on a budget of about S$3–4k.

**Read `STATUS.md` first.** It's the source of truth: what each hole is, what's done, what's not, and what to hand the carpenter. Cloud sessions start from a fresh clone of `main`, so anything not committed and pushed to `main` is lost (see Git, below).

## Git: everything goes to `main`, after every output (team rule, 16 Dec)

Two team members work in separate Claude sessions on separate accounts. `main` on GitHub is the one place both see each other's work, so **every session, on any account, keeps `main` up to date.** This is the team's standing permission to push to `main`, whatever branch the session was told to work on.

1. **At the start of a session, and before each piece of work:** `git fetch origin main` and merge it (`git merge origin/main`), so you build on the latest.
2. **After every output that changes a file** (a design, a drawing, a cut list, an answer logged, a status change):
   - update `STATUS.md` if anything in it changed;
   - commit;
   - push to `main` with `git push origin HEAD:main`, and to your session's own branch too if it has one.
   - Don't batch work up for the end of the session: a session can end at any time, and unpushed work is lost.
3. **If the push to `main` is rejected** because the other person pushed first:
   - `git fetch origin main && git merge origin/main`;
   - resolve any conflicts, keeping both people's work;
   - re-run the affected tools if drawings clash;
   - push again.
   - **Never force-push `main`,** and never rewrite its history.
   - If a conflict can't be resolved safely, stop and ask.
4. **Tell the user** what you pushed, in one line.

## Where things are

- `STATUS.md`: the per-hole status, course-wide open questions and next steps.
- `holes/NN-name/`:
  - `README.md`: the current design, short. Read this.
  - `working-sheet.md`: the full reasoning, every round and the answers log. Dig in only when needed.
  - drawings.
- `for-the-carpenter/`: the plywood order and every cut list and cutting diagram.
- `venue/`: The Yard to scale (measured vs estimated).
- `docs/`:
  - `design-rules.md`: **read before designing any hole** (physics, cups, reach, building, buying);
  - `team-deck.md`: the team's 15 Dec deck, the working plan;
  - `printer-h2c.md`: the team's Bambu Lab H2C;
  - `project-brief.md`: the original brief and **the decision log**.
- `tools/`: scripts that draw each hole's plan and cutting diagram from the numbers at their top. PNGs need node and Playwright (pre-installed in cloud sessions).
- `reference/`: inputs (deck slides, photos, printer spec, statue models, Kulnari stills). Kulnari videos live only on a team member's computer.
- `archive/`: everything before the 15 Dec pivot. Not current; `archive/README.md` says what's reusable.

## When a hole changes

1. Update the hole's `README.md` and `working-sheet.md` (add the answer to its answers log).
2. If sizes changed: change the numbers in its tool and re-run it.
3. If wood changed: update `for-the-carpenter/README.md` and re-run `tools/make_cut_list.py`.
4. Update `STATUS.md`: the progress board, the to-do list and the hole's one-line summary. For a team decision, add a dated row to the decision log in `docs/project-brief.md`.

**When someone reports real-world progress** (bought, cut, printed, built, tested, money spent), tick it on `STATUS.md`'s progress board and to-do list, add any spend to its Money table, update the countdown, and push. Real-world steps stay ⬜ until someone reports them.
5. Commit and push to `main` (see Git, above).

**A new hole:**
- create `holes/NN-name/` with a `README.md` and a `working-sheet.md`;
- write a tool `tools/make_holeNN_*.py` that draws into that folder, with its cutting diagram going to `for-the-carpenter/hole-NN-cutting.png`;
- add the hole to `tools/make_cut_list.py`.

## How the team wants Claude to work

- **Check everything.** The team aren't mini golf experts, and they say so. Logic-check and fact-check every idea they bring, and never do something only because they said it. Give a verdict (right, partly right or wrong) with the reason, what's good, and what they missed.
- **Help them refine their own picture,** rather than hand over a finished design. Drill hole by hole with questions, fill the gaps with checked facts, and find where to buy things **in person in Singapore**, quickly.
- **Practical over perfect:** "it's not a coding project". It mustn't look low quality, but uniform top quality isn't the goal.
- **First iterations should be ambitious.** Build on the latest doc rather than starting again.
- **Give sizes in cm.**
- **Agents** are welcome when they improve quality, but the team's usage limit matters:
  - use about 4, not 15;
  - give image agents overview sheets, and cap them at about 30 image reads;
  - have each agent write notes to a file as it goes;
  - verify a design with an adversarial reviewer before presenting it.
- **Read images cheaply:** overview sheets and small deck slides, not single stills.
- **Keep files lean.** This file holds rules, `STATUS.md` holds state, and hole folders hold detail.

## Working rules

- Keep measured and estimated values clearly separate. Never present an estimate as measured.
- Recommendations aren't decisions until the team confirms them.
- No real logos or trademarks.

### HOGC AI use guidelines

- Keep this repo private. It holds Internal data (floorplan, plans, schedules).
- Never add credentials, passwords, network or system configs, personal details of members or volunteers, giving or HR data, or anything about minors. If a person must be mentioned, anonymise them ("Member A").
- A team member must read, edit and own any output before it is used.
- Questions go to the AI Governance & Security Team.

### HOGC tech stack (if this becomes code)

- Node 20+; new projects use Node 26. Check `node -v`, `.nvmrc` and `engines`.
- Before adding or upgrading packages, run `npm audit` (or pnpm/yarn) and `osv-scanner scan source -r .` if installed. On Critical or High findings, stop and list the CVEs and fixed versions. Never run `audit fix --force` without approval.
- New packages: exact name, not deprecated or archived, released in the last 12 months, no open advisories, version at least 14 days old. Flag install scripts.
- Pin versions and commit lockfiles (Python: `tools/requirements-3d.txt`). Never print or commit `.env` or secrets; flag any that are committed.
- Use the secure-by-default skill for new projects if it is available.
