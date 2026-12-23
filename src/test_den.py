"""Python source for the test_den browser module. Compile with build.py."""


def browser_module():
    h: const = unpackHole(tour.holes[13])
    opt: const = {"mills": True, "capR": CAPR, "sand": 1, "bonus": True}
    for [i, c] in h.bears.entries():
        b: const = {"x": c.mx + c.nx * 36, "y": c.my + c.ny * 36}
        if (
            (bearGrab(h, b, c.P * 0.68 - c.ph) != i or bearGrab(h, b, 0) != i)
            or bearGrab(h, {"x": c.mx + 45 * c.nx, "y": c.my + 45 * c.ny}) != -1
        ) or bearGrab(h, {**b, "air": True}, c.P * 0.68 - c.ph) != -1:
            raise Error("paw " + i)
    start: let = {**h.tee}
    t: let = 0
    for [x, y, last] in [[88, 262], [310, 262], [324, 522, True]]:
        ok: let = False
        for wait in range(0, 5.6, 0.05):
            if bearGrab(h, start, t + wait) >= 0:
                break
            a: const = Math.atan2(y - start.y, x - start.x)
            v: const = vForDist(Math.hypot(y - start.y, x - start.x) + (25 if last else 0))
            b: const = {**start, "vx": v * Math.cos(a), "vy": v * Math.sin(a), "sx": start.x, "sy": start.y}
            for s in range(t + wait, t + wait + 8, DT):
                if bearGrab(h, b, s) >= 0:
                    break
                k: const = step(b, h, s, opt)
                if k == 1 or (not b.vx and (not b.vy)):
                    if k == 1 if last else Math.hypot(b.x - x, b.y - y) < 6:
                        t = s + DT
                        start = {"x": b.x, "y": b.y}
                        console.log("wait", wait, "end", t, start, k)
                        ok = True
                    break
            if ok:
                break
        if not ok:
            raise Error("miss " + x)


if __name__ == "__main__":
    from run_checks import run

    run("test_den")
