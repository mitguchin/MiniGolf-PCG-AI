"""Compile and exercise the same browser modules used by the game."""

import json
import subprocess
import sys
from pathlib import Path

TESTS = Path(__file__).resolve().parent
sys.path.insert(0, str(TESTS.parent / "src"))
from browser_compiler import browser
from compile_engine import compile_engine
from picnic import DATA as tour
from game_params import DATA as settings

CASES = ("test_resolution", "test_magnet", "test_coach", "test_den", "test_random", "audit", "verify", "test_community")


def program(module):
    ui = browser("ui")
    system = browser("system")

    def segment(code, first, last):
        return code[code.index(first) : code.index(last, code.index(first))]

    parts = [
        "const assert=require('node:assert/strict');",
        "const GD=" + json.dumps(settings) + ";",
        "const tour=" + json.dumps(tour) + ";",
        "const base_tour=()=>structuredClone(tour);",
        compile_engine(),
        segment(system, "const KEEP ", "function snapshot("),
        segment(ui, "const M0 ", "function loadModel("),
        segment(ui, "const TN ", "let CURR "),
        segment(ui, "function popt(", "function totalRel("),
    ]
    if module == "test_resolution":
        parts.append(segment(browser("render3d"), "let renderScale ", "function resize3D("))
    if module == "test_random":
        parts.append("const ui=" + json.dumps(ui) + ";")
    case = browser(module, TESTS / "browser")
    if module == "test_community":
        case = case.replace("load_analytics();", browser("analysis"))
    parts.append(case)
    return "\n".join(parts)


def execute(module):
    result = subprocess.run(
        ["node", "-"], input=program(module).encode(), stdout=subprocess.PIPE, check=True
    )
    return result.stdout.decode("utf8")


if __name__ == "__main__":
    # Pass names to run a subset, for example: python tests/run_checks.py test_random
    for case in sys.argv[1:] or CASES:
        print(execute(case), end="")
