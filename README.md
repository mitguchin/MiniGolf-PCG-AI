# Snack World · 3D Mini Golf

**Procedural courses, adaptive assistance, and a physics solver in one browser game.**

Can a generated golf hole look interesting and still have a playable route? Snack World tests candidate holes by playing virtual shots through the same physics engine that drives the game. Players can take on a fixed 18-hole tour, practice a single hole, or generate a new par-72 round.

![Course diagrams for Candy Crossing, Chomping Cookie and Balloon Shortcut](courses.svg)

## Play in under a minute

1. [Download the standalone game](https://github.com/mitguchin/MiniGolf-PCG-AI/raw/refs/heads/main/index.html) or use **Code → Download ZIP** and extract the archive.
2. Open **index.html** in a WebGL browser. No account, installation or API key is required for local play.
3. Select **Play**, choose a perk, then drag on empty space in the direction opposite your target. Release to putt. Drag back to the starting point to cancel.

Try **Practice → Hole 9**. The cream slows your ball, and the cookie snaps shut every five seconds. Escape before it closes or return to the tee. To build a new course, choose **Random course → Generate random course**, select a recording preference and press **Generate 18 holes**. A new round replaces the previous local checkpoint.

| Control | Action |
|---|---|
| Longer drag | Increase power |
| Pinch or +/− | Zoom |
| Unlock camera | Pan the course, then lock to shoot |
| Settings → Save and exit | Continue later in the same browser |

## Engineering highlights

| System | Design decision | Source |
|---|---|---|
| Course generation | Seeded grid paths, obstacle clearance and directed routes to shortcut entrances | [Course builder](src/course.py) |
| Playability | Beam search samples shot angles, power and obstacle timing, then replays the successful route | [Physics](src/physics.py) · [Search](src/course.py#L1979) |
| Personalization | Recent play informs assistance. Optional AI planning suggests lane width, leg count and a primary obstacle. | [Player summaries](src/analysis.py) · [Planner](server.py) |
| Rendering | Three.js instances repeated props and caches stationary shadows separately from moving objects | [Renderer](src/render3d.py) |
| Persistence | Browser checkpoints, optional SQLite profiles, and Excel reports | [Storage](golf_store.py) · [Workbook](golf_report.py) |

**[Read the generation walkthrough, experiment and research references →](RANDOM_MAP.md)**

## Run the optional account server

Use Python 3.10 or later. From the repository root, run the following commands in a virtual environment. On Windows, substitute `py -3` for `python` if needed.

```sh
python -m pip install -r requirements.txt
python server.py --open
```

Open [127.0.0.1:8765](http://127.0.0.1:8765) and select **New here? Sign up**. On Windows, **Start-AI.cmd** also launches the server. Press Enter at the key prompt for local planning. Stop the server with Ctrl+C.

- **AI planning** uses the server's optional `OPENAI_API_KEY`. One request proposes a round. Usage may incur charges. Keep keys out of the HTML and repository.
- **Privacy** is per random round. Opting out prevents new shot collection. Existing summaries can still inform AI requests. Resume data stays on the device. The server can retain the choice, course and API usage. Sharing statistics with other players is a separate option.
- **Reports** are available under **Settings → Download Excel report**. Account data lives in `private/`. Local file saves do not automatically migrate to server accounts.
- **LAN access** requires OpenSSL. Use `python server.py --lan --open` or **Start-AI-LAN.cmd** on a trusted network. Share the full temporary invite privately and verify the displayed certificate fingerprint. Participants can incur charges on the host's API account.
- **GitHub Pages** on a `*.github.io` address runs the local game. To publish a static demo, select the root of the main branch as the Pages source. Account features require the Python server.

## Build and verify

The Python build compiles the physics module with PScript and translates the browser modules with a project-specific compiler. The resulting HTML embeds Three.js and the font. Edit the source files, then rebuild. The browser checks use Node.js.

```sh
python src/build.py
python -m unittest test_physics test_python
node test_render.cjs
python src/run_checks.py
```

The renderer test exercises Three.js scene traversal with mocked GPU submission. It checks shadow reuse and instancing. Measure frame rate separately on a real device.

## Credits

[Three.js](Three-LICENSE.txt) · [Fredoka](Fredoka-LICENSE.txt) · [PScript](PScript-LICENSE.txt). Mini-golf aggregates derived from the [Steam Games Dataset by FronkonGames](https://huggingface.co/datasets/FronkonGames/steam-games-dataset), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
