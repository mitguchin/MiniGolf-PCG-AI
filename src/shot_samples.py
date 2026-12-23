"""Cross-runtime shot samples for test_physics.py."""


def browser_module():
    results: const = []
    for data in tour.holes:
        h: const = unpackHole(data)
        for vx in [-190, 0, 190]:
            b: const = newBall(h.tee.x, h.tee.y, vx, -420)
            for i in range(180):
                result: const = step(b, h, i * DT, {**shotOptions({}), "opening": True})
                if result or i == 179:
                    results.push([i, result, b.x, b.y, b.vx, b.vy])
                    break
    console.log(JSON.stringify(results))


if __name__ == '__main__':
    from run_checks import run
    run('shot_samples')
