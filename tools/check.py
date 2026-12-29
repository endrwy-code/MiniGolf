#!/usr/bin/env python3
"""The repo's pass/fail checks. Claude Code's hooks (.claude/settings.json) and GitHub (.github/workflows) run them,
so the team rules hold without relying on anyone remembering them.

Usage:
  python3 tools/check.py                 fast checks: links in the live docs, tools compile, no secrets (CI runs this)
  python3 tools/check.py --redraw        also re-run every tool changed since origin/main (and the tools that import
                                         it); fails if a committed drawing no longer matches its numbers
  python3 tools/check.py --redraw --all  re-run every drawing tool (about 8 minutes)
  python3 tools/check.py --file PATH     one file: a .py compiles, a .md's links work (- = read the hook's JSON)
  python3 tools/check.py --hook start|prompt|stop   what the hooks call

Exit 0 = pass, 1 = fail. In --hook stop, exit 2 sends Claude back to fix it (once; a second failure warns the user).
Checks only what can come back as pass or fail. Design quality stays with the team's review.
"""
import argparse, hashlib, json, os, re, subprocess, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOLS = os.path.join(ROOT, "tools")

# Drawing tools in the order they must run (hole tools first, then what combines them). A new tool not listed here
# runs before make_floorplan. Not re-run by the check: make_statue and the make_holeNN_print tools (they need
# tools/requirements-3d.txt, and are slow: re-run them by hand when their hole's sizes change),
# make_3d_viewer (needs tools/requirements-3d.txt too), make_print_manuals (needs Windows fonts),
# video_sheets (needs the Kulnari videos), hole05_board_sim (a 3-minute simulation, no drawing) and
# make_colour_sheet (photographs the 3D viewer), make_poster and make_wood_manuals
# (need Blender; the second one's parts are checked by running wood_parts.py), make_new_wood and make_wood_to_build (need manifold3d) and
# make_all_drawings (prints today's date, so it never matches; re-run it by hand before printing the bundle).
ORDER = ["make_yard_sheets", "make_hole02_sheets", "make_hole02_fit", "make_hole03_sheet", "make_hole04_build", "make_hole04_people", "make_hole04_foam", "make_hole04_foam_print",
         "make_hole05_build", "make_hole05_sheets", "make_hole06_sheets", "make_hole06_build", "make_hole07_sheet",
         "make_hole07_build", "make_hole07_look", "make_hole08_build", "make_hole08_look", "make_hole08_pinball_look", "make_hole09_pool",
         "make_hole10_sheet", "make_hole10_template",
         "make_floorplan", "make_combined_cut_list", "make_skeleton_model", "make_skeleton_pack", "make_bridge_taxi_plans", "make_colour_order", "make_cutter_sheets", "make_cutter_shapes",
         "make_cut_list_by_hole", "make_rev10_pdf", "make_cut_list", "make_simple_plans", "make_all_drawings"]
NOT_RERUN = {"make_statue", "make_hole02_print", "make_hole03_print", "make_hole04_print", "make_hole06_print", "make_hole07_print", "make_hole08_print", "make_hole08_ramp_print", "make_print_zip", "make_3d_viewer", "make_print_manuals", "video_sheets", "hole05_board_sim", "hole09_pool_sim", "make_all_drawings", "check", "paint", "make_colour_sheet", "make_poster", "make_wood_manuals", "make_wood_carpenter", "make_new_wood", "make_wood_to_build", "wood_carpenter_pages", "wood_pages", "wood_parts", "wood_pictures", "hole03_wood_loop_sim"}
# Tools that read other tools' output files rather than importing them: re-run them after those.
READS_OUTPUT_OF = {"make_rev10_pdf": {"make_combined_cut_list", "make_cutter_sheets", "make_cutter_shapes"},
                   "make_cut_list_by_hole": {"make_combined_cut_list", "make_colour_order", "make_cutter_shapes"}}

# Markdown files whose links must work: everything live. archive/ is history and reference/ is raw input.
LINK_SKIP = ("archive/", "reference/")
SECRET_PATTERNS = [
    (r"-----BEGIN [A-Z ]*PRIVATE KEY-----", "a private key"),
    (r"\bgh[pousr]_[A-Za-z0-9]{30,}", "a GitHub token"),
    (r"\bsk-ant-[A-Za-z0-9_-]{20,}", "an Anthropic API key"),
    (r"\bsk-[A-Za-z0-9]{32,}", "an API key"),
    (r"\bAKIA[0-9A-Z]{16}\b", "an AWS key"),
    (r"\bAIza[0-9A-Za-z_-]{35}\b", "a Google API key"),
    (r"\bxox[baprs]-[A-Za-z0-9-]{10,}", "a Slack token"),
]
TEXT_EXT = (".md", ".py", ".json", ".txt", ".csv", ".yml", ".yaml", ".sh", ".js", ".html", ".svg", ".toml", ".cfg")
PDF_DATES = re.compile(rb"/(CreationDate|ModDate)\s*\(D:[^)]*\)|/ID\s*\[[^\]]*\]")


def git(*args, check=False, timeout=60):
    r = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, timeout=timeout)
    if check and r.returncode:
        raise RuntimeError(f"git {' '.join(args)}: {r.stderr.strip()}")
    return r


def tracked(*patterns):
    return [p for p in git("ls-files", "-z", *patterns).stdout.split("\0") if p]


# ---------------------------------------------------------------- fast checks

LINK = re.compile(r"(?<!!)\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)|!\[[^\]]*\]\(([^)\s]+)\)")


def check_links(md_files):
    problems = []
    for rel in md_files:
        path = os.path.join(ROOT, rel)
        if not os.path.exists(path):
            continue
        text = re.sub(r"```.*?```", "", open(path, encoding="utf-8", errors="replace").read(), flags=re.S)
        text = re.sub(r"`[^`\n]*`", "", text)
        for m in LINK.finditer(text):
            target = (m.group(1) or m.group(2)).split("#")[0]
            if not target or re.match(r"^[a-z][a-z0-9+.-]*:", target, re.I):
                continue                                  # anchors, http(s), mailto
            from urllib.parse import unquote
            full = os.path.normpath(os.path.join(os.path.dirname(path), unquote(target)))
            if not os.path.exists(full):
                problems.append(f"{rel}: broken link to {target}")
    return problems


def check_compile(py_files):
    problems = []
    for rel in py_files:
        try:
            compile(open(os.path.join(ROOT, rel), encoding="utf-8").read(), rel, "exec")
        except (SyntaxError, ValueError) as e:
            problems.append(f"{rel}: does not compile: line {getattr(e, 'lineno', '?')}: {e.msg if hasattr(e, 'msg') else e}")
    return problems


def check_secrets(files=None):
    problems = []
    for rel in files if files is not None else tracked():
        base = os.path.basename(rel)
        if base == ".env" or base.startswith(".env.") or base.endswith((".pem", ".key")):
            problems.append(f"{rel}: a secrets file is committed (HOGC rule): remove it and rotate what it held")
            continue
        if not rel.endswith(TEXT_EXT) or rel.startswith("archive/") or rel == "tools/check.py":
            continue
        path = os.path.join(ROOT, rel)
        if not os.path.isfile(path) or os.path.getsize(path) > 2_000_000:
            continue
        text = open(path, encoding="utf-8", errors="replace").read()
        for pat, what in SECRET_PATTERNS:
            if re.search(pat, text):
                problems.append(f"{rel}: looks like it holds {what} (HOGC rule: never commit credentials)")
    return problems


def fast_checks():
    md = [p for p in tracked("*.md") if not p.startswith(LINK_SKIP)]
    return check_links(md) + check_compile(tracked("tools/*.py")) + check_secrets()


# ---------------------------------------------------------------- redraw check

def import_graph():
    deps = {}
    for f in os.listdir(TOOLS):
        if f.endswith(".py"):
            src = open(os.path.join(TOOLS, f), encoding="utf-8", errors="replace").read()
            deps[f[:-3]] = set(re.findall(r"^\s*(?:from|import)\s+((?:make|hole)\w+|paint)", src, re.M))
    return deps


def affected_tools(changed):
    deps, todo, out = import_graph(), set(changed), set()
    while todo:
        t = todo.pop()
        if t in out:
            continue
        out.add(t)
        todo |= {name for name, d in deps.items() if t in d}
        todo |= {name for name, d in READS_OUTPUT_OF.items() if t in d}
    names = [t for t in out if t in deps and t not in NOT_RERUN]
    extra = sorted(t for t in names if t not in ORDER)
    order = ORDER[:ORDER.index("make_floorplan")] + extra + ORDER[ORDER.index("make_floorplan"):]
    return [t for t in order if t in names]


def changed_tools(base):
    names = set()
    for line in git("diff", "--name-only", base, "--", "tools/").stdout.split() + \
            git("ls-files", "--others", "--exclude-standard", "tools/").stdout.split():
        if line.endswith(".py"):
            names.add(os.path.basename(line)[:-3])
    return names


def content_key(data, path):
    """A PDF counts as unchanged when only its timestamps differ."""
    return hashlib.sha1(PDF_DATES.sub(b"", data) if path.endswith(".pdf") else data).hexdigest()


def dirty():
    """{path: content key} of every changed or new file in the working tree."""
    out = {}
    for entry in git("status", "--porcelain=v1", "-z", "--untracked-files=all").stdout.split("\0"):
        if len(entry) > 3:
            p = entry[3:]
            fp = os.path.join(ROOT, p)
            out[p] = content_key(open(fp, "rb").read(), p) if os.path.isfile(fp) else "gone"
    return out


def run_tools(names, log=print):
    before, problems = dirty(), []
    for t in names:
        t0 = time.time()
        r = subprocess.run([sys.executable, os.path.join(TOOLS, t + ".py")], cwd=ROOT, capture_output=True,
                           text=True, timeout=900)
        log(f"  ran {t}.py ({time.time() - t0:.0f} s){'' if r.returncode == 0 else ': FAILED'}")
        if r.returncode:
            problems.append(f"tools/{t}.py fails: {(r.stderr or r.stdout).strip().splitlines()[-1:]}")
    redrawn = []
    for p, sha in dirty().items():
        if before.get(p) == sha:
            continue
        if p.endswith(".pdf") and p not in before:      # a PDF that only got a new timestamp: put it back
            old = subprocess.run(["git", "show", f"HEAD:{p}"], cwd=ROOT, capture_output=True).stdout
            if old and content_key(old, p) == sha:
                git("checkout", "--", p)
                continue
        redrawn.append(p)
    if redrawn:
        problems.append("these drawings did not match the numbers in their tools and have now been redrawn: "
                        + ", ".join(sorted(redrawn)) + ". Look at them, then commit and push them")
    return problems


def redraw_check(base, everything=False, log=print):
    names = [t for t in ORDER if t not in NOT_RERUN] if everything else affected_tools(changed_tools(base))
    if not names:
        return []
    key = hashlib.sha1("".join(sorted(names)).encode() + b"".join(
        open(os.path.join(TOOLS, f), "rb").read() for f in sorted(os.listdir(TOOLS)) if f.endswith(".py"))).hexdigest()
    stamp = state_file("redraw-ok")
    if not everything and os.path.exists(stamp) and open(stamp).read() == key:
        return []                                       # these exact tools already passed this session
    log(f"Re-running {len(names)} tool(s) to check the drawings match: {', '.join(names)}")
    problems = run_tools(names, log)
    if not problems:
        open(stamp, "w").write(key)
    return problems


# ---------------------------------------------------------------- git (the team rule: everything on main)

def fetch_main():
    try:
        return git("fetch", "-q", "origin", "main", timeout=20).returncode == 0
    except subprocess.TimeoutExpired:
        return False


def behind_main():
    r = git("rev-list", "--count", "HEAD..origin/main")
    return int(r.stdout.strip() or 0) if r.returncode == 0 else 0


def sync_from_main(quiet_if_current=True):
    """Bring in the other team member's pushes. Fast-forward only: never merges on its own."""
    if not fetch_main():
        return "" if quiet_if_current else "Could not reach GitHub to fetch main; work from what is here."
    n = behind_main()
    if n == 0:
        return "" if quiet_if_current else "Up to date with main."
    subjects = git("log", "--format=  - %s (%an)", "HEAD..origin/main").stdout.rstrip()
    if git("merge", "-q", "--ff-only", "origin/main").returncode == 0:
        return f"Brought in {n} new commit(s) from main (fast-forward):\n{subjects}"
    return (f"main has {n} commit(s) this session doesn't have yet:\n{subjects}\n"
            "Run `git merge origin/main` (keep both people's work) before changing anything.")


def git_problems():
    problems = []
    files = [line[3:] for line in git("status", "--porcelain").stdout.splitlines() if len(line) > 3]
    if files:
        problems.append(f"{len(files)} file(s) not committed ({', '.join(files[:6])}{' …' if len(files) > 6 else ''}). "
                        "Update STATUS.md if it changed, commit, and push to main")
    if fetch_main() and git("merge-base", "--is-ancestor", "HEAD", "origin/main").returncode != 0:
        ahead = git("rev-list", "--count", "origin/main..HEAD").stdout.strip()
        problems.append(f"{ahead} commit(s) are not on main yet: `git push origin HEAD:main` (if rejected: "
                        "`git fetch origin main && git merge origin/main`, keep both people's work, push again; "
                        "never force-push)")
    return problems


# ---------------------------------------------------------------- hooks

def state_file(name):
    """Per-clone state, inside .git so it is never committed: the session's base commit, the last redraw that passed."""
    d = os.path.join(ROOT, git("rev-parse", "--git-dir").stdout.strip() or ".git", "claude-check")
    os.makedirs(d, exist_ok=True)
    return os.path.join(d, name)


def hook(event):
    payload = {}
    if not sys.stdin.isatty():
        try:
            payload = json.loads(sys.stdin.read() or "{}")
        except ValueError:
            pass
    if event == "start":
        msg = sync_from_main(quiet_if_current=False)
        open(state_file("session-base"), "w").write(git("rev-parse", "HEAD").stdout.strip())
        print(msg + "\nThe Stop hook checks before you finish: drawings match their tools, links work, "
              "everything is committed and on main.")
        return 0
    if event == "prompt":
        msg = sync_from_main()
        if msg:
            print(msg)
        return 0
    if event == "stop":
        base_f = state_file("session-base")
        base = open(base_f).read().strip() if os.path.exists(base_f) else "origin/main"
        if git("rev-parse", "--verify", "-q", base).returncode:
            base = "origin/main"
        log = lambda s: print(s, file=sys.stderr)
        problems = redraw_check(base, log=log)
        changed = set(git("diff", "--name-only", base).stdout.split()) | set(
            git("ls-files", "--others", "--exclude-standard").stdout.split())
        problems += check_links([p for p in changed if p.endswith(".md") and not p.startswith(LINK_SKIP)])
        problems += check_compile([p for p in changed if p.startswith("tools/") and p.endswith(".py")])
        problems += check_secrets([p for p in changed if os.path.exists(os.path.join(ROOT, p))])
        problems += git_problems()
        if not problems:
            return 0
        text = "Before finishing:\n" + "\n".join(f"- {p}" for p in problems)
        if payload.get("stop_hook_active"):             # already sent back once: don't loop, tell the person
            print(json.dumps({"systemMessage": "Claude stopped with checks still failing. " + text +
                              "\nIf it's a merge conflict that can't be resolved safely, Claude should ask you."}))
            return 0
        print(text, file=sys.stderr)
        return 2
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--redraw", action="store_true")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--base", default="origin/main")
    ap.add_argument("--file")
    ap.add_argument("--hook", choices=["start", "prompt", "stop"])
    a = ap.parse_args()
    if a.hook:
        try:
            return hook(a.hook)
        except Exception as e:                          # a broken check must never block the session
            print(f"tools/check.py --hook {a.hook} crashed: {e!r}. Run it by hand to see why.", file=sys.stderr)
            return 1
    if a.file:                                          # "-" = PostToolUse: the path comes in the hook's JSON
        path = a.file
        if path == "-":
            try:
                path = json.loads(sys.stdin.read() or "{}").get("tool_input", {}).get("file_path", "")
            except ValueError:
                path = ""
            if not path:
                return 0
        rel = os.path.relpath(os.path.abspath(path), ROOT)
        if rel.startswith(".."):
            return 0
        problems = (check_compile([rel]) if rel.endswith(".py") else []) + \
                   (check_links([rel]) if rel.endswith(".md") and not rel.startswith(LINK_SKIP) else [])
        if problems:
            print("\n".join(problems), file=sys.stderr)
            return 2
        return 0
    problems = fast_checks()
    if a.redraw:
        problems += redraw_check(a.base, everything=a.all)
    for p in problems:
        print("FAIL", p)
    print("all checks pass" if not problems else f"{len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
