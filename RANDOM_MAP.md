# From a seed to a playable round

[Back to the game](README.md)

The course builder answers two different questions. Can the ball reach the cup in a simulation? How much assistance will this player need? The first is a search problem. The second uses recent performance as an estimate.

## 1. Plan the round

Each group of six holes contains two par 3s, two par 4s and two par 5s. The generator avoids consecutive equal pars across stage boundaries. A seeded local curriculum introduces individual obstacles before combining them.

With AI enabled, the server sends the par sequence, player summaries and community aggregates in one request. A proposal for a single hole might be:

```json
{"legs": 3, "width": 2, "gimmick": "jump"}
```

These parameters describe three straight sections, a two-cell lane and a jump. The browser chooses coordinates and validates the result. If planning fails, local rules remain available.

## 2. Build and constrain the geometry

The builder alternates horizontal and vertical legs on a 12 × 20 grid. It widens the centerline, builds rails, and places hazards. A balloon or tunnel entrance must sit at least half a full-power shot from the tee, measured to its activation boundary. The Chomping Cookie also requires one cell of clearance from nearby mechanisms.

For a shortcut entrance B and tee A, a candidate cell X lies on a shortest approach when **d(A,X) + d(X,B) = d(A,B)** and **d(X,B) > 0**. Breadth-first searches account for one-way pipes. This lets the generator reject obstacles stranded beyond an entrance. Jump pads must also point toward the entrance. Players can still bank around hazards.

## 3. Test shots

The solver advances the shared simulation at 180 steps per second. It explores candidate putts from each resting position and samples different start times for moving obstacles. It keeps up to 24 positions after the first shot and 16 at later depths, prioritizing shorter grid distances to the cup.

The solver looks for a route within eight strokes and replays the path to check obstacle proximity. A successful search demonstrates one sampled solution. A failed search may miss a valid shot. The player has a separate ten-stroke limit.

After 20 attempts the generator keeps at most one requested obstacle. After 24 it drops the AI geometry constraints, and after 30 it clears the required obstacle list. Starting at attempt 60, the interactive game also checks fixed holes from the same par and stage every ten attempts.

## 4. Adapt to the player

The game summarizes up to 90 recent holes by par, primary obstacle and perk. Features include mean strokes, pickup count, power variability, angular deviation and hazard resets. A deliberate bank shot can increase angular deviation, so that feature is an imperfect measure of aim.

At play time, up to six similar results contribute to a risk estimate. Rules adjust guide length, aim and power assistance, and obstacle pace. The system does not retrain a language model on player records.

## A reproducible example

With seed **24421**, the initial profile and the synchronous local generator in [test_random.py](src/test_random.py), the first accepted candidates took the following numbers of attempts, in hole order:

```text
Holes  1–6      4   1   2   2   2   2
Holes  7–12     5   7   3  21   8   4
Holes 13–18    18   2   5  34   2   7
```

That is 129 attempts across 18 holes, with a median of four. This single seed illustrates variation in search cost. A broader evaluation would track fallback frequency across seeds and replay successful shots with power and angle perturbations to estimate how forgiving each route is.

## Related research

These papers provide context for the design decisions above.

- Shaker, Shaker & Togelius (2013). [Evolving Playable Content for Cut the Rope through a Simulation-Based Approach](https://researcher.itu.dk/en/publications/evolving-playable-content-for-cut-the-rope-through-a-simulation-b/). Simulation as a test for generated physics puzzles.
- Shaker, Yannakakis & Togelius (2010). [Towards Automatic Personalized Content Generation for Platform Games](https://ojs.aaai.org/index.php/AIIDE/article/download/12399/12258/15927). Player models and level parameters.
- Yannakakis & Togelius (2011). [Experience-Driven Procedural Content Generation](https://www.um.edu.mt/library/oar/handle/123456789/29274). Linking experience models to content generation.
- Togelius et al. (2010). [Search-Based Procedural Content Generation](https://www.um.edu.mt/library/oar/handle/123456789/22953). Candidate representation and evaluation.
- Sudhakaran et al. (2023). [MarioGPT](https://arxiv.org/abs/2302.05981). A comparison with direct language-model generation of tile layouts.
- Penner (2002). [The Physics of Putting](https://doi.org/10.1139/P01-137). Ball trajectories and cup capture.
