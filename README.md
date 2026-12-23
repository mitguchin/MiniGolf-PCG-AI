# Snack World · 3D Mini Golf

**A mini-golf game that builds its next 18 holes from how people have already played.**

Snack World records each putt, summarizes what players found easy or hard, and uses those summaries to plan a new random round. Before a hole reaches the player, a physics solver has to sink the ball on it.

![Course diagrams for Candy Crossing, Chomping Cookie and Balloon Shortcut](docs/courses.svg)

## From play data to a new map

```mermaid
flowchart LR
    A[Your recent holes] --> C[Planner]
    B[Other players' shared stats] --> C
    C -->|lane width, sections, obstacle| D[Course builder]
    A -->|obstacle weights, assistance| D
    D --> E{Solver sinks the ball?}
    E -->|no| D
    E -->|yes| F[Playable hole]
    F -->|new shots| A
```

| Play data | What is measured | How it changes the map |
|---|---|---|
| **Your recent holes** (up to 90) | Strokes, pickups, shot power and its spread, angle from the cup, hazard resets. Grouped by par, obstacle and perk. | The AI planner is told to use wider, shorter lanes where you struggle and narrower, longer ones where you score well. |
| **Other players** who chose to share | Holes, strokes, pickups, shot angles and power, totalled by par | Supporting evidence for the planner, especially when your own history is short |
| **Your running skill model** | Failure rate per obstacle, aim and distance error | Extra bumpers, cans, sand, water and speed pads appear less often if they tend to beat you. Obstacle speed and aim assistance also adjust. |

The first two rows shape the layout through the optional AI planner, which needs the Python server and an OpenAI API key. The third works everywhere, including the offline file. A new player starts from default weights derived from published mini-golf statistics.

For each hole the planner returns three values, such as `{"legs": 3, "width": 2, "gimmick": "jump"}`. The game engine chooses every coordinate and checks the result.

**[How a map is made, step by step →](docs/HOW_MAPS_ARE_MADE.md)**

## Play in under a minute

1. [Download the game](https://github.com/mitguchin/MiniGolf-PCG-AI/raw/refs/heads/main/index.html). It is a single HTML file.
2. Open it in a WebGL browser such as Chrome or Edge. No account, installation or API key is needed.
3. Select **Play**, choose a perk, then drag away from your target and release.

To build a map, choose **Random course → Generate random course**, select a recording preference and press **Generate 18 holes**. This replaces any saved round.

## Run with player data and AI planning

Use Python 3.10 or later. On Windows, substitute `py -3` for `python` if needed.

```sh
python -m pip install -r requirements.txt
python server.py --open
```

Open [127.0.0.1:8765](http://127.0.0.1:8765) and sign up. To enable AI planning, set `OPENAI_API_KEY` before starting the server, or enter it when **Start-AI.cmd** asks. Each generated round makes one API request, which may be billed to the key's owner. Without a key, the game plans the round with its local rules.

To play with others on a trusted network, use **Start-AI-LAN.cmd** or `python server.py --lan --open`. This requires OpenSSL. Share the invite link privately and compare the certificate fingerprint before continuing.

### What happens to player data

- **Collection** is chosen for each random round. Opting out stops new shot collection, but earlier summaries can still inform planning.
- **Sharing with other players** is a separate choice. Shared stats are stored as totals by par under a random account ID.
- **Storage** is on the machine running the server. With AI planning on, summaries are sent to OpenAI.
- **This repository contains no player records.** Git ignores the database, shared stats and Excel reports.

## Project structure

| Path | Contents |
|---|---|
| `index.html` | The built game |
| [`src/analysis.py`](src/analysis.py) | Turns recent holes into player summaries |
| [`golf_store.py`](golf_store.py) | Stores records and totals shared stats |
| [`server.py`](server.py) | Accounts, API and the AI planner |
| [`src/course.py`](src/course.py) | Builds maps and searches for a route to the cup |
| [`src/physics.py`](src/physics.py) | Ball physics, skill model and difficulty |
| [`src/`](src) | Remaining game code: interface, rendering, fixed tour and compiler |
| [`golf_report.py`](golf_report.py) | Excel report for each player |
| [`tests/`](tests) | Physics, server, rendering and map-generation checks |

The game is written in Python and compiled to JavaScript, so the solver and the game share one physics engine.

## Build and test

The checks also need Node.js.

```sh
python src/build.py
python tests/test_physics.py
python tests/test_server.py
python tests/run_checks.py
node tests/test_render.cjs
```

## Credits

[Three.js](licenses/Three-LICENSE.txt) · [Fredoka](licenses/Fredoka-LICENSE.txt) · [PScript](licenses/PScript-LICENSE.txt). Default obstacle weights use aggregates derived in part from the [Steam Games Dataset by FronkonGames](https://huggingface.co/datasets/FronkonGames/steam-games-dataset), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
