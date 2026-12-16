#!/usr/bin/env python3
"""Sync the "Currently Building" progress on the profile README.

Reads the "Project status" checklist in the current project's README
(lines like "- [x] Phase 3 – Variables & outputs"), takes the highest
ticked phase as the current phase, and rewrites:
  * the PROGRESS badge  (PHASE_<n>_OF_<total>)
  * the "**Next:**" line (the phases still unticked)

Usage: update_phase.py <project-readme-url-or-path> <profile-readme-path>
"""
import re
import sys
import urllib.request

PHASE_RE = re.compile(r"^\s*-\s*\[( |x|X)\]\s*Phase\s+(\d+)\s*[–—-]\s*(.+?)\s*$", re.M)
BADGE_RE = re.compile(r"PROGRESS-PHASE_\d+_OF_\d+")
NEXT_RE = re.compile(r"^- \*\*Next:\*\*.*$", re.M)


def read(src):
    if src.startswith("http"):
        with urllib.request.urlopen(src, timeout=30) as r:
            return r.read().decode("utf-8")
    with open(src, encoding="utf-8") as f:
        return f.read()


def main(project_src, profile_path):
    phases = [(int(n), mark.lower() == "x", title) for mark, n, title in PHASE_RE.findall(read(project_src))]
    if not phases:
        sys.exit("No 'Phase N' checklist found in the project README")

    total = max(n for n, _, _ in phases)
    done = [n for n, ticked, _ in phases if ticked]
    current = max(done) if done else 0
    remaining = [t.replace(" & ", " and ") for n, ticked, t in sorted(phases) if not ticked]

    with open(profile_path, encoding="utf-8") as f:
        profile = f.read()

    if not BADGE_RE.search(profile):
        sys.exit("PROGRESS badge not found in profile README")
    if not NEXT_RE.search(profile):
        sys.exit("'**Next:**' line not found in profile README")

    updated = BADGE_RE.sub(f"PROGRESS-PHASE_{current}_OF_{total}", profile)
    next_text = ", ".join(remaining) if remaining else "all phases complete"
    updated = NEXT_RE.sub(lambda _: f"- **Next:** {next_text}", updated)

    if updated != profile:
        with open(profile_path, "w", encoding="utf-8") as f:
            f.write(updated)
        print(f"Updated: phase {current} of {total}")
    else:
        print(f"No change: phase {current} of {total}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
