"""Balance checker for begin/end environments and label/ref cross-refs after Round 8 paper edits."""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
PAPER = ROOT / "paper"

files = [
    PAPER / "sections" / "0_abstract.tex",
    PAPER / "sections" / "1_introduction.tex",
    PAPER / "sections" / "2_related_work.tex",
    PAPER / "sections" / "3_problem_setup.tex",
    PAPER / "sections" / "4_results.tex",
    PAPER / "sections" / "5_conclusion.tex",
    PAPER / "sections" / "A_appendix.tex",
]

envs = [
    "table",
    "table*",
    "tabular",
    "equation",
    "proposition",
    "remark",
    "proof",
    "align",
    "itemize",
    "enumerate",
    "figure",
]

print("=== begin/end balance ===")
all_ok = True
for f in files:
    content = f.read_text(encoding="utf-8")
    for env in envs:
        escaped_env = re.escape(env)
        b = len(re.findall(r"\\begin\{" + escaped_env + r"\}", content))
        e = len(re.findall(r"\\end\{" + escaped_env + r"\}", content))
        if b != e:
            print(f"MISMATCH {f.name} {env}: begin={b} end={e}")
            all_ok = False
if all_ok:
    print("all balanced")

print()
print("=== label / Cref coverage ===")

all_content = ""
for f in files:
    all_content += f.read_text(encoding="utf-8") + "\n"

labels = set(re.findall(r"\\label\{([^}]+)\}", all_content))
crefs = set(re.findall(r"\\Cref\{([^}]+)\}", all_content))
refs = set(re.findall(r"(?<!C)\\ref\{([^}]+)\}", all_content))
# Cref may contain comma-separated labels
expanded_crefs = set()
for c in crefs:
    for x in c.split(","):
        expanded_crefs.add(x.strip())
for c in refs:
    for x in c.split(","):
        expanded_crefs.add(x.strip())

missing = expanded_crefs - labels
# filter out well-known external labels (like sec:setup which is in paper, but labels across files counted above)
if missing:
    print(f"UNDEFINED labels referenced by Cref/ref: {sorted(missing)}")
else:
    print("all Cref targets are defined")

unused = labels - expanded_crefs
# filter out likely-unreferenced captions
if unused:
    print(f"Labels defined but never referenced (likely OK, informational): {sorted(unused)}")
