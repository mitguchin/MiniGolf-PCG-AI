"""Python source for the verify browser module. Compile with build.py."""


def browser_module():
    if tour.holes.length != 18 or tour.pars.reduce(lambda a, b: a + b) != 72:
        raise Error("Course size")
    for [i, data] in tour.holes.entries():
        legacy: const = unpackHole(
            {**data, "zones": [*data.zones, {"type": "ice"}], "types": [*data.types, "ice"]}
        )
        if legacy.zones.some(lambda z: z.type == "ice") or legacy.types.includes("ice"):
            raise Error("Legacy slick pad")
        h: const = unpackHole(data)
        r: const = mulberry(i + 345)
        configure(
            h,
            {"samples": 40, "bad": 0, "tests": 40, "misses": 0}
            if process.env.SKILL == "high"
            else {"samples": 40, "bad": 25, "tests": 40, "misses": 35}
            if process.env.SKILL == "low"
            else {"samples": 0, "bad": 0, "tests": 0, "misses": 0},
        )
        if h.jaw and not jawSite(h,h.jaw.x,h.jaw.y,h.jaw.r):
            raise Error("Unsafe cookie placement " + i)
        if not protectedLayout(h) or not auditTraffic(h):
            raise Error("Blocked route " + i)
        if h.par != tour.pars[i]:
            raise Error("Bad par")
        for [x, y, result] in [
            [h.cup.x, h.cup.y, 1],
            *([[h.holeWarp.ax, h.holeWarp.ay, 3]] if h.holeWarp else []),
        ]:
            for shot in [1, 2, 3]:
                opening: const = shot == 1
                b: const = {"x": x + 1, "y": y, "vx": -10, "vy": 0}
                code: const = step(b, h, 0, {"shot": shot, "opening": opening, "bonus": True, "capR": CAPR, "sand": 1})
                locked: const = opening if result == 1 else shot < (2 if h.par == 5 else 1)
                if code != (0 if locked else result):
                    raise Error("Capture rule " + i)
        front: let = [{**h.tee}]
        solved: let = 0
        seen: const = construct(Set)
        for depth in count_while(1, lambda: depth <= 8 and (not solved), lambda: increment(depth)):
            next: let = []
            with label("search"):
                for nd in front:
                    for c in candidates(h, nd.x, nd.y, r):
                        for phase in range(
                            0,
                            4
                            if (
                                (
                                    ((h.candies.length or h.toasters.length) or h.cookies.length)
                                    or h.mills.length
                                )
                                or h.gates.length
                            )
                            or h.worms.length or h.jaw
                            else 1,
                        ):
                            aim: const = guideShot(h, nd, {"ang": c.ang, "p": c.v / VMAX})
                            s: const = simShot(
                                h,
                                nd.x,
                                nd.y,
                                aim.ang,
                                Math.max(50, aim.p * VMAX),
                                {
                                    "checkBear": True,
                                    "opening": depth == 1,
                                    "shot": depth,
                                    "mills": True,
                                    "bonus": True,
                                    "sand": 1,
                                    "capR": CAPR,
                                    "t": r() * 12,
                                },
                            )
                            if s.r == "sink":
                                solved = depth
                                label_break("search")
                            key: const = keyOf(s.x, s.y)
                            if (s.r == "rest" and (not s.ob)) and (not seen.has(key)):
                                seen.add(key)
                                next.push({**s, "d": h.dist[cellIdx(s.x, s.y)]})
            front = next.sort(lambda a, b: a.d - b.d).slice(0, 24)
        console.log(i + 1, "par", h.par, "simulated shots", solved)
        if solved < 2:
            process.exitCode = 1


if __name__ == "__main__":
    from run_checks import run

    run("verify")
