"""Build the 3D browser edition from the Python sources."""

import sys

if __name__ == "__main__":
    sys.dont_write_bytecode = True

import base64
import json
from pathlib import Path
from browser_compiler import browser
from compile_engine import compile_engine
from game_params import DATA as settings
from picnic import DATA as tour
from mobile_style import CONTENT as style
from template import CONTENT as page

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"


def make_page():
    engine = compile_engine()

    def group(names):
        return "\n".join(browser(n) for n in names.split())

    credits = "FronkonGames, Steam Games Dataset (CC BY 4.0), minigolf aggregates from supplied dataset. https://huggingface.co/datasets/FronkonGames/steam-games-dataset https://creativecommons.org/licenses/by/4.0/"
    for vendor in ("Three", "Fredoka", "PScript"):
        credits += "\n" + (ROOT / "licenses" / (vendor + "-LICENSE.txt")).read_text("utf8")
    html = page.replace("</head>", "<!--\n" + credits + "\n-->\n</head>")
    sources = {
        "STYLE": style,
        "THREE": (ASSETS / "three.min.js").read_text("utf8"),
        "PRIOR": json.dumps(settings),
        "ENGINE": engine,
        "RENDER": group("tabletop breakfast refresh goods den render3d"),
        "UI": group("accounts analysis ui"),
        "SYSTEM": browser("system"),
        "MOBILE": browser("mobile").replace("BAKED_DATA", json.dumps(tour)),
    }
    for marker, content in sources.items():
        html = html.replace("/*" + marker + "*/", content)
    return html.replace("@@FONT@@", base64.b64encode((ASSETS / "fredoka.woff2").read_bytes()).decode())


if __name__ == "__main__":
    target = ROOT / "index.html"
    target.write_text(make_page(), "utf8")
    print("Built", target)
