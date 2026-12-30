# Countdown party mini golf

A team is building a DIY indoor mini golf course for a one-night New York countdown party on Thu 31 Dec 2026 at The Yard (TLR 1), on a budget of about S$3–4k. `STATUS.md` is the source of truth for what each hole is and what's done; start there. Each hole has one page, `holes/NN-name/README.md`. Before designing or changing a hole, read `docs/design-rules.md`; for why something is the way it is, `docs/decisions.md`. The repo was cut down on 30 Dec: anything older is in commit `e01d16a` (`git show e01d16a:PATH`), and isn't current. The Kulnari videos are only on a team member's computer; `reference/` has stills.

## Git: everything goes to `main` (team rule, 16 Dec)

Two team members work in separate Claude sessions on separate accounts, and `main` on GitHub is the only place they see each other's work. So after every output that changes a file, commit and push it to `main` (`git push origin HEAD:main`), and to the session's own branch if it has one. This is the team's standing permission to push to `main`, whatever branch the session was told to use. Cloud sessions start from a fresh clone, so unpushed work is lost.

The hooks in `.claude/settings.json` do the routine part: they bring in the other person's pushes at the start and with each message, and before you finish they redraw any drawing that no longer matches its tool and check that everything is committed and on `main`. If a push is rejected, merge `origin/main`, keeping both people's work (re-run the tools if drawings clash), and push again. If a conflict can't be resolved safely, stop and ask. Tell the user what you pushed, in one line.

## When a hole changes

Update the hole's `README.md`: the current design, plus one line on why, with the date, and what was rejected. Replace what's out of date rather than adding below it. If sizes changed, change the numbers in its tool and re-run it. If wood changed, update `for-the-carpenter/README.md`. Update `STATUS.md`: the board and the to-do list. A decision for the whole course also gets a dated row in `docs/decisions.md`.

When someone reports real-world progress (bought, cut, printed, built, tested, money spent), update `STATUS.md`'s board, to-do list and Money, and strike bought things off `docs/shopping-list.md`. Real-world steps count as not done until someone reports them.

Delete superseded files instead of keeping them beside the new ones: Git history has them. A new drawing tool goes in `ORDER` or `NOT_RERUN` in `tools/check.py`.

## How the team wants Claude to work

- The team aren't mini golf experts, and they say so. Logic-check and fact-check every idea they bring rather than doing something only because they said it. Give a verdict (right, partly right or wrong) with the reason, what's good, and what they missed.
- Help them refine their own picture rather than hand over a finished design: drill hole by hole with questions, fill the gaps with checked facts, and find where to buy things in person in Singapore, quickly.
- Practical over perfect ("it's not a coding project"). It mustn't look low quality, but uniform top quality isn't the goal.
- First iterations should be ambitious. Build on the latest doc rather than starting again.
- Sizes in cm.
- Agents are welcome when they improve quality, but the team's usage limit matters: about 4, not 15. Give image agents overview sheets and cap them at about 30 image reads, and have each agent write notes to a file as it goes. Have an adversarial reviewer with a fresh context check a design before presenting it.
- Read images cheaply: overview sheets and small deck slides, not single stills.
- Keep files lean: this file holds rules, `STATUS.md` holds state (about 1,000 words at most), and hole pages hold detail (about 1,200 words at most). When condensing, check the new text against the old line by line: the team wants it lean but with all nuance kept.
- Keep measured and estimated values clearly separate; an estimate is never presented as measured.
- Recommendations aren't decisions until the team confirms them.
- No real logos or trademarks.

## HOGC AI use guidelines

- The repo stays private: it holds Internal data (floorplan, plans, schedules).
- Don't add credentials, passwords, network or system configs, personal details of members or volunteers, giving or HR data, or anything about minors. If a person must be mentioned, anonymise them ("Member A").
- A team member must read, edit and own any output before it is used.
- Questions go to the AI Governance & Security Team.
- If this becomes code: Node 20+ (new projects Node 26). Before adding or upgrading packages, run `npm audit` (or the pnpm/yarn equivalent) and `osv-scanner scan source -r .` if installed; on Critical or High findings, stop and list the CVEs and fixed versions, and don't run `audit fix --force` without approval. New packages: the exact name, not deprecated or archived, released in the last 12 months, no open advisories, the version at least 14 days old; flag install scripts. Pin versions and commit lockfiles (Python: `tools/requirements-3d.txt`). Use the secure-by-default skill for new projects if it's available.
