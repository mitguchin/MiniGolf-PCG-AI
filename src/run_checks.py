"""Compile and exercise the same browser modules used by the game."""

import json
import pprint
import subprocess
import sys
from pathlib import Path
from browser_compiler import browser, HERE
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
    if module == "bake":
        parts.extend([browser("honey"), browser("balance")])
    case = browser(module)
    if module == "test_community":
        case = case.replace("load_analytics();", browser("analysis"))
    parts.append(case)
    return "\n".join(parts)


def execute(module, args=()):
    result = subprocess.run(
        ["node", "-", *args], input=program(module).encode(), stdout=subprocess.PIPE, check=True
    )
    return result.stdout.decode("utf8")


def run(module):
    if module == "bake":
        output = execute(module, sys.argv[1:]).splitlines()
        data = json.loads(output[-1])
        if len(data["holes"]) != 18:
            raise ValueError("Expected 18 holes")
        (HERE / "picnic.py").write_text(
            "DATA = " + pprint.pformat(data, width=108, sort_dicts=False) + "\n", "utf8"
        )
        print("Saved picnic.py")
    else:
        print(execute(module), end="")


if __name__ == "__main__":
    for case in CASES:
        run(case)
