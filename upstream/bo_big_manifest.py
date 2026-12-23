#!/usr/bin/env python3
"""Generate or verify upstream/BO_BIG_MANIFEST.json.

The upstream repository untiojovial/BO_Big is READ-ONLY for this project. Clone it OUTSIDE this
repository, e.g.

    git clone https://github.com/untiojovial/BO_Big /tmp/bo_big_ref
    git -C /tmp/bo_big_ref checkout 89c74d7aec0e90a352f1a9ef3eb0f8ae6b04e30d

Usage:
    python upstream/bo_big_manifest.py verify /tmp/bo_big_ref     # check every recorded SHA-256
    python upstream/bo_big_manifest.py generate /tmp/bo_big_ref   # rewrite the manifest (maintainers)
"""
import hashlib, json, subprocess, sys
from pathlib import Path

COMMIT = "89c74d7aec0e90a352f1a9ef3eb0f8ae6b04e30d"
MANIFEST = Path(__file__).with_name("BO_BIG_MANIFEST.json")

# Files actually opened (read in full or searched for statements); Phase 0 unless noted.
# In Phase 3 all lean/RheoOED/*.lean were also compared line by line, by a script, with lean/HerglotzOR.
CONSULTED = {
    "README.md": "read in full",
    "paper/main.tex": "read in full (all sections, appendices, bibliography)",
    "pyproject.toml": "read in full",
    ".gitignore": "read in full",
    "lean/lakefile.toml": "read in full",
    "lean/lean-toolchain": "read in full",
    "lean/lake-manifest.json": "read in full",
    "lean/RheoOED.lean": "read in full (correspondence table)",
    "lean/RheoOED/Duality.lean": "Phase 0: statements only; Phase 3: read with its proofs before writing HerglotzOR/Duality.lean (different argument, no code copied)",
    "lean/RheoOED/SlitBlaschke.lean": "statements only",
    "lean/RheoOED/LimitLower.lean": "statements only",
    "lean/RheoOED/LimitUpper.lean": "statements only",
    "lean/RheoOED/ClarkPoly.lean": "statements only",
    "lean/RheoOED/Alternation.lean": "statements only",
    "lean/RheoOED/Universality.lean": "statements only",
    "lean/RheoOED/Ambiguity.lean": "statements of affine_rule_optimal, closed_form, exact_ambiguity, affine_rule_error",
    "lean/RheoOED/Limit.lean": "statement of fundamental_limit",
    "lean/RheoOED/Count.lean": "definition of Delta",
    "lean/RheoOED/Geometry.lean": "definitions of limGamma, limM",
    "lean/RheoOED/Phase.lean": "definition of h",
    "lean/RheoOED/SmallNoise.lean": "Phase 0: definitions of freqDesign, lawValue; Phase 3: first part read",
    "lean/RheoOED/PartialFractions.lean": "Phase 3: names and headers of its two theorems",
}


def git(repo, *args):
    return subprocess.check_output(["git", "-C", str(repo), *args], text=True).strip()


def blob_sha256(repo, path):
    data = subprocess.check_output(["git", "-C", str(repo), "show", f"{COMMIT}:{path}"])
    return hashlib.sha256(data).hexdigest(), len(data)


def generate(repo):
    files = git(repo, "ls-tree", "-r", "--name-only", COMMIT).splitlines()
    entries = []
    for p in files:
        h, n = blob_sha256(repo, p)
        e = {"path": p, "sha256": h, "bytes": n, "consulted": p in CONSULTED}
        if p in CONSULTED:
            e["how"] = CONSULTED[p]
        e["reused"] = False
        entries.append(e)
    missing = set(CONSULTED) - set(files)
    if missing:
        sys.exit(f"consulted files not in tree: {missing}")
    manifest = {
        "upstream": "https://github.com/untiojovial/BO_Big",
        "policy": "READ-ONLY. Never modified. Cloned outside this repository; not tracked by git here.",
        "commit": COMMIT,
        "tree": git(repo, "rev-parse", f"{COMMIT}^{{tree}}"),
        "commit_date": git(repo, "log", "-1", "--format=%cI", COMMIT),
        "toolchain": {"lean": "leanprover/lean4:v4.20.0", "mathlib": "v4.20.0",
                      "mathlib_rev": "c211948581bde9846a99e32d97a03f0d5307c31e", "lean_package": "RheoOED"},
        "license_file_present": any(p.upper().startswith("LICENSE") for p in files),
        "phase0_note": ("No file, text, code or Lean proof of BO_Big has been copied into this repository. "
                        "'reused' must be set to true, with the destination path, the first time any content is reused."),
        "files_total": len(entries),
        "files_consulted": sum(e["consulted"] for e in entries),
        "files": entries,
    }
    MANIFEST.write_text(json.dumps(manifest, indent=1, ensure_ascii=False) + "\n")
    print(f"wrote {MANIFEST} ({len(entries)} files, {manifest['files_consulted']} consulted)")


def verify(repo):
    m = json.loads(MANIFEST.read_text())
    assert m["commit"] == COMMIT
    assert git(repo, "rev-parse", f"{COMMIT}^{{tree}}") == m["tree"], "tree hash mismatch"
    bad = [e["path"] for e in m["files"] if blob_sha256(repo, e["path"])[0] != e["sha256"]]
    if bad:
        sys.exit(f"SHA-256 mismatch: {bad}")
    print(f"OK: {len(m['files'])} files match commit {COMMIT[:12]} (tree {m['tree'][:12]})")


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in ("generate", "verify"):
        sys.exit(__doc__)
    {"generate": generate, "verify": verify}[sys.argv[1]](Path(sys.argv[2]))
