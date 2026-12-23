"""Regression checks for automatic render scale changes."""


def browser_module():
    changes: const = []
    renderer: const = {"setPixelRatio": lambda ratio: changes.push(ratio)}
    state: let = "play"
    ball: const = {"vx": 0, "vy": 0}
    warp: let = None
    swing: let = None
    drag: let = None
    aim: let = None

    def frames(n, dt):
        for i in range(n):
            tuneResolution(dt)

    frames(64, 1 / 32)
    frames(128, 1 / 64)
    kw__assert.equal(changes.length, 0)
    state = "roll"
    frames(128, 1 / 32)
    kw__assert.equal(changes.length, 0)
    state = "play"
    ball.vx = 1
    tuneResolution(0.016)
    ball.vx = 0
    drag = {}
    tuneResolution(0.016)
    kw__assert.equal(changes.length, 0)
    drag = None
    tuneResolution(0.016)
    kw__assert.equal(changes[0], 0.85)
    state = "sunk"
    frames(384, 1 / 64)
    kw__assert.equal(changes.length, 1)
    applyPendingResolution()
    applyPendingResolution()
    kw__assert.deepEqual(changes, [0.85, 1])
    console.log("PASS: transient dip, motion, aiming, rest and hole transition")
