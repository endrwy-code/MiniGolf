# Countdown party mini golf

A team is building a DIY indoor mini golf course for a one-night New York countdown party on Thu 31 Dec 2026 at The Yard (TLR 1), on a budget of about S$3–4k. `STATUS.md` is the source of truth for what each hole is and what's done; start there. Before designing a hole, read `docs/design-rules.md`. `archive/` is from before the 15 Dec pivot and isn't current. The Kulnari videos are only on a team member's computer; `reference/` has stills.

## Git: everything goes to `main` (team rule, 16 Dec)

Two team members work in separate Claude sessions on separate accounts, and `main` on GitHub is the only place they see each other's work. So after every output that changes a file, commit and push it to `main` (`git push origin HEAD:main`), and to the session's own branch if it has one. This is the team's standing permission to push to `main`, whatever branch the session was told to use. Cloud sessions start from a fresh clone, so unpushed work is lost.

The hooks in `.claude/settings.json` do the routine part: they bring in the other person's pushes at the start and with each message, and before you finish they redraw any drawing that no longer matches its tool and check that everything is committed and on `main`. If a push is rejected, merge `origin/main`, keeping both people's work (re-run the tools if drawings clash), and push again. If a conflict can't be resolved safely, stop and ask. Tell the user what you pushed, in one line.

## When a hole changes

Update the hole's `README.md` (the current design, short) and its `working-sheet.md` (add the answer to its answers log). If sizes changed, change the numbers in its tool and re-run it. If wood changed, update `for-the-carpenter/README.md`. Update `STATUS.md`: the progress board, the to-do list and the hole's one-line summary. A team decision also gets a dated row in the decision log in `docs/project-brief.md`.

When someone reports real-world progress (bought, cut, printed, built, tested, money spent), tick it on `STATUS.md`'s progress board and to-do list, add any spend to its Money table and update the countdown. Real-world steps stay unticked until someone reports them.

A new hole gets `holes/NN-name/` with a `README.md` and a `working-sheet.md`, and a tool `tools/make_holeNN_*.py` that draws into that folder, with its cutting diagram going to `for-the-carpenter/hole-NN-cutting.png`. Add it to `tools/make_cut_list.py`, and to `ORDER` in `tools/check.py` if it should run in a particular place.

## How the team wants Claude to work

- The team aren't mini golf experts, and they say so. Logic-check and fact-check every idea they bring rather than doing something only because they said it. Give a verdict (right, partly right or wrong) with the reason, what's good, and what they missed.
- Help them refine their own picture rather than hand over a finished design: drill hole by hole with questions, fill the gaps with checked facts, and find where to buy things in person in Singapore, quickly.
- Practical over perfect ("it's not a coding project"). It mustn't look low quality, but uniform top quality isn't the goal.
- First iterations should be ambitious. Build on the latest doc rather than starting again.
- Sizes in cm.
- Agents are welcome when they improve quality, but the team's usage limit matters: about 4, not 15. Give image agents overview sheets and cap them at about 30 image reads, and have each agent write notes to a file as it goes. Have an adversarial reviewer with a fresh context check a design before presenting it.
- Read images cheaply: overview sheets and small deck slides, not single stills.
- Keep files lean: this file holds rules, `STATUS.md` holds state, and hole folders hold detail.
- Keep measured and estimated values clearly separate; an estimate is never presented as measured.
- Recommendations aren't decisions until the team confirms them.
- No real logos or trademarks.

## HOGC AI use guidelines

- The repo stays private: it holds Internal data (floorplan, plans, schedules).
- Don't add credentials, passwords, network or system configs, personal details of members or volunteers, giving or HR data, or anything about minors. If a person must be mentioned, anonymise them ("Member A").
- A team member must read, edit and own any output before it is used.
- Questions go to the AI Governance & Security Team.
- If this becomes code: Node 20+ (new projects Node 26). Before adding or upgrading packages, run `npm audit` (or the pnpm/yarn equivalent) and `osv-scanner scan source -r .` if installed; on Critical or High findings, stop and list the CVEs and fixed versions, and don't run `audit fix --force` without approval. New packages: the exact name, not deprecated or archived, released in the last 12 months, no open advisories, the version at least 14 days old; flag install scripts. Pin versions and commit lockfiles (Python: `tools/requirements-3d.txt`). Use the secure-by-default skill for new projects if it's available.
