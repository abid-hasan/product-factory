#!/usr/bin/env python3
"""Copy Idea Lab's research playbook into Product Factory, so Product Factory works on its own.

    python3 tools/sync_research.py ../idea-lab

Run it from the product-factory repo after Idea Lab changes, then commit the result. It writes
skills/product-factory/research/ (playbook, panel reference, templates, panel tool) and
roles/scout.md + roles/analyst.md, renaming Idea Lab's agents and paths to Product Factory's.
Edit research behaviour in the idea-lab repo, not in the copied files.
"""
from __future__ import annotations

import re
import shutil
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
PF = REPO / "skills" / "product-factory"
DEST = PF / "research"

RENAMES = [
    ("`il-scout`", "`pf-scout`"),
    ("`il-analyst`", "`pf-analyst`"),
    ("il-scout", "pf-scout"),
    ("il-analyst", "pf-analyst"),
    ("<skill folder>/tools/panel.py", "<skill folder>/research/tools/panel.py"),
    ("`tools/panel.py`", "`research/tools/panel.py`"),
    ("`references/panel.md`", "`research/panel.md`"),
    ("`templates/BRIEF.md`", "`research/templates/BRIEF.md`"),
    ("`templates/FEATURES.md`", "`research/templates/FEATURES.md`"),
    ("`templates/REPORT.md`", "`research/templates/REPORT.md`"),
    ("`tools/models.json`", "`research/tools/models.json`"),
]


def convert(text: str) -> str:
    for a, b in RENAMES:
        text = text.replace(a, b)
    return text


def main() -> None:
    src_repo = Path(sys.argv[1] if len(sys.argv) > 1 else REPO.parent / "idea-lab").resolve()
    src = src_repo / "skills" / "idea-lab"
    if not (src / "SKILL.md").exists():
        sys.exit(f"Idea Lab not found at {src_repo}")
    skill = (src / "SKILL.md").read_text(encoding="utf-8")
    version = re.search(r"^\s*version:\s*(\S+)", skill, re.M).group(1)
    body = re.sub(r"^---\n.*?\n---\n", "", skill, count=1, flags=re.S)
    # the runtime paragraph points at Idea Lab's own runtime files; Product Factory has its own
    body = re.sub(r"\*\*First, read the runtime file for your tool\*\*.*?\n\n", "", body, count=1, flags=re.S)
    header = (f"<!-- Bundled from Idea Lab {version} by tools/sync_research.py. Do not edit here: change the\n"
              f"idea-lab repo and run the sync again. -->\n\n"
              "Inside Product Factory this playbook always runs in **embedded mode**: Product Factory has\n"
              "already asked the user what it needs, agreed the model plan (`scout` and `analyst` roles) and\n"
              "read its runtime file. Skip step 0 and every question to the user unless Product Factory's\n"
              "step 2 says to ask for feedback. Agents are `pf-scout` and `pf-analyst`.\n\n")
    if DEST.exists():
        shutil.rmtree(DEST)
    (DEST / "templates").mkdir(parents=True)
    (DEST / "tools").mkdir()
    (DEST / "PLAYBOOK.md").write_text(header + convert(body).lstrip(), encoding="utf-8")
    (DEST / "VERSION").write_text(version + "\n", encoding="utf-8")
    (DEST / "panel.md").write_text(convert((src / "references" / "panel.md").read_text(encoding="utf-8")),
                                   encoding="utf-8")
    for name in ("BRIEF.md", "FEATURES.md", "REPORT.md"):
        shutil.copy2(src / "templates" / name, DEST / "templates" / name)
    for name in ("panel.py", "models.json"):
        shutil.copy2(src / "tools" / name, DEST / "tools" / name)
    for role in ("scout.md", "analyst.md"):
        (PF / "roles" / role).write_text(convert((src / "roles" / role).read_text(encoding="utf-8")),
                                         encoding="utf-8")
    for shared in ("catalog.json", "models.py", "worker.py"):
        a, b = src / "tools" / shared, PF / "tools" / shared
        if a.read_bytes() != b.read_bytes():
            print(f"note: tools/{shared} differs between the repos — make them identical")
    print(f"Bundled Idea Lab {version} into {DEST.relative_to(REPO)} and roles/scout.md, roles/analyst.md")


if __name__ == "__main__":
    main()
