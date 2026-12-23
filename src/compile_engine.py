"""Build the shared Python simulation and browser-only course builder."""

import ast
import re
import sys
from pathlib import Path

SRC = Path(__file__).resolve().parent
sys.path.insert(0, str(SRC.parent / ".python-tools"))
from pscript import py2js


def compile_engine():
    source = (SRC / "physics.py").read_text("utf8").split("# browser-source", 1)[1]
    # All simulation operands are numeric or explicit containers. Keep the tick loop fast.
    source = re.sub(r"^(def .+:)$", r"\1\n    PSCRIPT_OVERLOAD = False", source, flags=re.M)
    # PScript 0.8 still checks the pre-3.14 ast.Ellipsis type for subscripts.
    legacy = not hasattr(ast, "Ellipsis")
    if legacy:
        ast.Ellipsis = type("Ellipsis", (ast.AST,), {})
    try:
        js = str(py2js(source))
    finally:
        if legacy:
            del ast.Ellipsis
    from browser_compiler import browser

    return js + "\n" + browser("course")
