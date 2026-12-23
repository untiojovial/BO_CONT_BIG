"""Quality hooks of this project (see docs/QUALITY_GATE.md).  One script, called by .claude/settings.json with the name of the event.

edit   after Edit or Write in paper/, lean/, docs/ or README.md: fast checks; problems are told to Claude, nothing is blocked
guard  before Edit or Write: refuses files of the frozen protocol and the read-only copy of BO_Big
push   before `git push': the full gate; refuses the push while something fails
stop   when Claude finishes: if the manuscript changed after its last recorded review, or a check fails, asks for the review once per version"""
import json
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "paper"))


def problems(full=False):
    import quality_gate as q
    out = q.run(ROOT, full=full)
    return [x for x in out if x[1] == "FAIL"], [x for x in out if x[1] == "WARN"], q


def tell(event, text):
    print(json.dumps({"hookSpecificOutput": {"hookEventName": event, "additionalContext": text}}))


def deny(reason):
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny", "permissionDecisionReason": reason}}))


def rel(data):
    p = (data.get("tool_input") or {}).get("file_path") or ""
    try:
        return p, str(pathlib.Path(p).resolve().relative_to(ROOT))
    except ValueError:
        return p, None


def edit(data):
    _, r = rel(data)
    if r and re.match(r"(paper|lean|docs)/|README\.md$", r):
        bad, _, q = problems()
        if bad:
            tell("PostToolUse", "Quality gate (fast), still open after this edit:\n" + q.report(bad, 6))


def guard(data):
    p, r = rel(data)
    if re.search(r"(^|/)(bo_big_ref|BO_Big)(/|$)", p):
        deny("BO_Big is read-only for this project (rule of the specification).")
        return
    frozen = json.loads((ROOT / "experiments/phase4/FREEZE.json").read_text())
    names = set(re.findall(r'"([\w./]+\.(?:py|md))"', json.dumps(frozen)))
    if r in names:
        deny(f"{r} is part of the frozen protocol of Phase 4. Changing it needs a dated amendment in docs/PROTOCOL_EXPERIMENTS.md and a new freeze; ask the user first.")


def is_push(cmd):
    """Is `git push' one of the commands, and not only text inside a here-document or a quoted string?"""
    cmd = re.sub(r"<<-?\s*(['\"]?)(\w+)\1(.*?)\n(.*?)\n\s*\2(?=\n|$)", r"\3", cmd, flags=re.S)
    cmd = re.sub(r"'[^']*'|\"(?:\\.|[^\"\\])*\"", "Q", cmd)
    m = re.search(r"(?:^|[;&|(\n{]|\b(?:then|do|else|timeout \S+)\s)\s*(?:\w+=\S*\s+)*git\b(?:\s+-[cC]\s+\S+|\s+-\S+)*\s+push\b([^;&|\n]*)", cmd)
    return bool(m) and not re.search(r"--no-verify|--dry-run|-n\b", m.group(1))


def push(data):
    if not is_push((data.get("tool_input") or {}).get("command") or ""):
        return
    bad, warn, q = problems(full=True)
    if bad:
        deny("Quality gate: the push is refused until these are fixed.\n" + q.report(bad))
    elif warn:
        tell("PreToolUse", "Quality gate passed. Warnings:\n" + q.report(warn, 4))


def stop(data):
    if data.get("stop_hook_active"):
        return
    bad, _, q = problems()
    digest, stamp = q.Gate(ROOT).digest(), ROOT / "paper/review_stamp.json"
    reviewed = stamp.exists() and json.loads(stamp.read_text()).get("sha256") == digest
    git = pathlib.Path(subprocess.run(["git", "rev-parse", "--absolute-git-dir"], cwd=ROOT, capture_output=True, text=True).stdout.strip() or "/tmp")
    seen, key = git / "q1_asked", digest + "".join(n for n, _, _ in bad)
    if (reviewed and not bad) or (seen.exists() and seen.read_text() == key):
        return
    seen.write_text(key)
    why = "" if reviewed else "The manuscript changed after its last recorded review. Follow .claude/skills/revision-q1/SKILL.md for the changed parts, or tell the user that it has not been reviewed.\n"
    print(json.dumps({"decision": "block", "reason": why + (("Failing checks:\n" + q.report(bad)) if bad else "")}))


if __name__ == "__main__":
    try:
        {"edit": edit, "guard": guard, "push": push, "stop": stop}[sys.argv[1]](json.load(sys.stdin))
    except Exception as e:                      # a broken hook must be seen, and must not lock the session
        print(json.dumps({"systemMessage": f"quality hook `{sys.argv[1:]}' failed: {type(e).__name__}: {e}"}))
