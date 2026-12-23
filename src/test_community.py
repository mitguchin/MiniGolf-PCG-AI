"""Exercise personal stats, design reports and all 18 AI route settings."""


def browser_module():
    localStorage: const = construct(Map)
    localStorage.getItem = lambda key: localStorage.get(key)
    localStorage.setItem = lambda key, value: localStorage.set(key, value)
    accountKey: const = lambda key: key
    load_analytics()
    hole: const = {"par": 3, "sig": ["gate"]}
    rnd: const = {"recordId": "id1", "shots": [[30, 30, 10, 1], [60, 70, 20]]}
    rememberHole(rnd, hole, False)
    rememberHole(rnd, hole, False)
    kw__assert.equal(modelForHole(hole, {"samples": 0, "bad": 0}).bad, 0.5)
    personal: const = personalStats()
    kw__assert.deepEqual(
        personal[0],
        {
            "group": "par3",
            "holes": 1,
            "pickups": 0,
            "meanStrokes": 2,
            "meanPower": 50,
            "powerSD": 20,
            "meanCupDeviation": 15,
            "returnPct": 50,
        },
    )
    stats: const = {"holes": 1, "players": 1, "meanStrokes": 3, "meanPower": 50}
    data: const = {"community": {3: stats, 4: stats, 5: stats}, "usage": {"total_tokens": 90}}
    row: const = rememberDesign(12345, data, personal)
    completeReport(row, 18)
    kw__assert.equal(readList("golfDesignsV1")[0].usage.total_tokens, 90)
    kw__assert.equal(row.personal[0].meanPower, 50)
    kw__assert.equal(row.community[0].meanStrokes, 3)
    kw__assert.equal(row.exact, 18)
    for i in range(18):
        par: const = 3 + i % 3
        plan: const = {
            "legs": 3 if par == 5 else 2,
            "width": 3 if par == 3 else 2,
            "gimmick": ["bumper", "gate", "spinner"][i % 3],
        }
        h: let = None
        for attempt in range(1, 25):
            candidate: const = attemptOnce(par, i, 12345, attempt, M0, [plan.gimmick], plan)
            if candidate.ok:
                h = candidate.h
                break
        kw__assert(h and validRandomLayout(h))
        kw__assert.equal(h.L, plan.legs)
        kw__assert.equal(h.w, plan.width)
        kw__assert.equal(h.sig[0], plan.gimmick)
    console.log("PASS: personal stats, reports, 18 route settings")


if __name__ == "__main__":
    from run_checks import run

    run("test_community")
