"""Python source for the test_magnet browser module. Compile with build.py."""


def browser_module():
    h: const = unpackHole(base_tour().holes[0])
    run: const = {}
    h.ai = {"cup": 4, "captureSpeed": 325}

    def _callback_1(distance, speed=0, opening=False):
        b: const = {"x": h.cup.x + distance, "y": h.cup.y, "vx": 0, "vy": speed}
        result: const = step(b, h, 0, {**popt(), "opening": opening})
        return {"b": b, "result": result}

    shot: const = _callback_1
    run.perks = {}
    for first in [True, False]:
        fast: const = {"x": h.cup.x - 16, "y": h.cup.y, "vx": 500, "vy": 0}
        for i in range(10):
            kw__assert.equal(step(fast, h, i * DT, {**popt(), "opening": first}), 0)
            kw__assert(fast.vx > 0)
        kw__assert(fast.x > h.cup.x + CAPR)
    for well in [None, {**h.cup, "r": 46, "s": 150}]:
        h.well = well
        for perks in [{}, {"aim": 1}, {"heavy": 1}]:
            run.perks = perks
            for d in [8, 11, 18, 30]:
                _fields_2: const = shot(d, 50)
                b: const = _fields_2.b
                result: const = _fields_2.result
                kw__assert.equal(result, 0)
                kw__assert.equal(b.vx, 0)
                kw__assert.equal(b.x, h.cup.x + d)
                kw__assert.equal(shot(d).result, 0)
            kw__assert.equal(shot(5, 30).result, 1)
        run.perks = {"magnet": 1}
        kw__assert(shot(18).b.vx < 0)
        kw__assert.equal(shot(18, 0, True).b.vx, 0)
        kw__assert.equal(shot(38).b.vx, 0)
    console.log("PASS: direct cup entry, lateral shots, legacy funnels and magnet limits")


if __name__ == "__main__":
    from run_checks import run

    run("test_magnet")
