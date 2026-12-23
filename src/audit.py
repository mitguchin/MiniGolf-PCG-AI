"""Python source for the audit browser module. Compile with build.py."""


def browser_module():
    checked: let = 0
    transfer: let = 0
    mixed: let = 0
    bear: let = 0
    worm: let = 0

    def test(h):
        if not auditTraffic(h):
            raise Error("Route check failed")
        paths: const = h.pipes.slice()
        if h.shortcut:
            paths.push({"ax": h.shortcut.x, "ay": h.shortcut.y, "bx": h.cup.x, "by": h.cup.y})
        if h.holeWarp:
            paths.push(h.holeWarp)
        checked += 1
        bear += h.bears.length
        worm += h.worms.length
        if paths.length:
            transfer += 1
        if paths.length and h.bears.length + h.worms.length:
            mixed += 1
        for p in paths:
            for k in range(0, 120 + 1):
                x: const = p.ax + (p.bx - p.ax) * k / 120
                y: const = p.ay + (p.by - p.ay) * k / 120
                for b in h.bears:
                    if Math.hypot(x - b.mx, y - b.my) <= b.reach + 20:
                        raise Error("Bear on route")
                for w in h.worms:
                    for i in range(0, 20 + 1):
                        z: const = wormHead(w, w.P * (0.45 + i * 0.005) - w.ph)
                        if Math.hypot(x - z.x, y - z.y) <= w.r + 20:
                            raise Error("Worm on route")

    tour.holes.forEach(lambda o: test(unpackHole(o)))
    model: const = {
        "shots": 0,
        "holes": 0,
        "nl": 0,
        "aimErr": 2,
        "pwErr": 0.15,
        "ovr": 1,
        "skill": 0,
        "trouble": {},
    }
    for i in range(1, 1400 + 1):
        h: const = buildHole(
            5 if i % 3 else 4,
            4 + i % 14,
            mulberry(19807 * i),
            model,
            [[], ["pipemaze"], ["pipe"], ["holewarp"], ["pipe", "worm"], ["bear"]][i % 6],
        )
        if h:
            test(h)
    if (not mixed or not bear) or not worm:
        raise Error("No mixed tests")
    console.log({"checked": checked, "transfer": transfer, "mixed": mixed, "bear": bear, "worm": worm})


if __name__ == "__main__":
    from run_checks import run

    run("audit")
