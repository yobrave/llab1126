"""Entry builder for the One-Liner Laugh Lab bounty on make.fun.

Reads the one-line joke from entry.txt beside this file, checks the
200-character gate, and hands the line to the scoring output directory.
"""
import json
import os
import sys

BOUNTY = "u-suroso-69-one-liner-laugh-lab-6ccf3aae"
TASK = "One-Liner Laugh Lab"
LIMIT = 200
STAMP = "llab-r32-1126"


def locate():
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def audit(line):
    problems = []
    if not line.strip():
        problems.append("line is empty")
    if len(line) > LIMIT:
        problems.append("line exceeds %d characters" % LIMIT)
    return problems


def emit(line, target):
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")


def run():
    source = locate()
    with open(source, "r", encoding="utf-8") as fh:
        raw = fh.read()
    line = raw.strip()
    flaws = audit(line)
    if flaws:
        print(json.dumps({"gate": "fail", "bounty": BOUNTY, "flaws": flaws}))
        sys.exit(1)
    target = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
    emit(line, target)
    receipt = {"gate": "pass", "bounty": BOUNTY, "task": TASK, "chars": len(line), "stamp": STAMP}
    print(json.dumps(receipt))
    print("laugh lab entry staged for the house judge")


run()
