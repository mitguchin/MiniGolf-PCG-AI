"""Python source for the bake browser module. Compile with build.py."""


def browser_module():

    def addTourOB(tour):

        def _callback_1(data, i):
            h: const = unpackHole(data)
            r: const = mulberry(tour.seed + i * 7919)
            target: const = 1 + Math.floor(i / 6)
            protectedCircles: const = [
                *h.mills.map(lambda o: [o.x, o.y, o.arm]),
                *h.spinners.map(lambda o: [o.x, o.y, o.r]),
                *h.cookies.map(lambda o: [o.x, o.y, o.r + Math.abs(o.amp)]),
                *h.gates.map(lambda o: [o.x, o.y, Math.max(o.ha, o.hb) + Math.abs(o.amp)]),
                *h.bears.map(lambda o: [o.mx, o.my, o.reach]),
                *h.worms.map(lambda o: [o.bx, o.by, o.len + o.r]),
                *(h.toasters or []).map(lambda o: [o.x, o.y, o.half + 10]),
            ]
            for o in [h.shortcut, h.well]:
                if o:
                    protectedCircles.push([o.x, o.y, o.r])
            for p in [*h.pipes, h.holeWarp] if h.holeWarp else h.pipes:
                protectedCircles.push([p.ax, p.ay, CELL], [p.bx, p.by, CELL])

            def _callback_2(c, row, dx, dy):
                x: const = (c + 0.5 + dx * 0.5) * CELL
                y: const = (row + 0.5 + dy * 0.5) * CELL

                def _callback_3(_arg_4):
                    [px, py, rad] = unpack(_arg_4)
                    return Math.hypot(x - px, y - py) < rad + CELL / 2

                return not reserved(h, c, row) and (not protectedCircles.some(_callback_3))

            clear: const = _callback_2
            count: let = h.obRuns.filter(lambda o: not o.worm).length
            for a in count_while(0, lambda: a < 16 and count < target, lambda: increment(a)):
                open: const = construct(Set, h.open)
                runs: const = h.obRuns.length
                placeOB(h, r, 1, clear, 2 if a < 6 else 1)
                if h.obRuns.length == runs:
                    continue
                makeSegs(h)
                if not playableAtLevel(h, M0, mulberry(i * 251 + a)):
                    h.open = open
                    h.obRuns.length = runs
                    makeSegs(h)
                    continue
                count += 1
            if count and (not h.types.includes("ob")):
                h.types.push("ob")
            if not playableAtLevel(h, M0, mulberry(tour.seed + i * 104729)):
                raise Error("Blocked hole " + (i + 1))
            return packHole(h)

        tour.holes = tour.holes.map(_callback_1)
        return tour

    if process.argv.includes("--add-bunkers"):
        tour: const = base_tour()
        placements: const = {
            1: "sand",
            4: "chocolate",
            5: "sand",
            7: "chocolate",
            9: "sand",
            11: "chocolate",
            15: "chocolate",
            16: "sand",
        }

        def _callback_5(data, i):
            type: const = placements[i]
            if not type or data.zones.some(lambda z: z.type == type):
                return data
            h: const = unpackHole(data)
            if not placeBunker(h, mulberry(tour.seed + i), type):
                raise Error("No bunker location on hole " + (i + 1))
            if not playableAtLevel(h, M0, mulberry(tour.seed + i)):
                raise Error("Blocked hole " + (i + 1))
            return packHole(h)

        tour.holes = tour.holes.map(_callback_5)
        console.log(JSON.stringify(tour))
    elif process.argv.includes("--refresh-shortcuts"):
        tour: const = base_tour()

        def _callback_6(data, i):
            if not data.shortcut:
                return data
            h: const = unpackHole(data)
            h.shortcut = None
            if not placeShortcut(h, mulberry(tour.seed + i)):
                raise Error("No balloon landing spot on hole " + (i + 1))
            if not playableAtLevel(h, M0, mulberry(tour.seed + i)):
                raise Error("Blocked hole " + (i + 1))
            return packHole(h)

        tour.holes = tour.holes.map(_callback_6)
        console.log(JSON.stringify(tour))
    elif process.argv.includes("--add-ob"):
        console.log(JSON.stringify(addTourOB(base_tour())))
    else:
        seed: const = 24718
        pars: const = planPars(mulberry(seed))
        curr: const = buildCurriculum(mulberry(seed * 7 + 13))
        addPipeMazes(curr, pars, mulberry(seed * 13 + 5))
        curr[10] = ["spinner"]
        curr[11] = ["mill"]
        curr[14] = ["ramp"]
        curr[1] = ["toaster"]
        curr[2] = ["candy"]
        curr[3] = ["cookie"]
        curr[4] = ["pipemaze"]
        curr[5] = ["bumper"]
        curr[6] = ["bear"]
        curr[7] = ["worm"]
        curr[8] = ["holewarp"]
        first: let

        def _callback_7(p, i):
            if i == 13:
                curr[i] = ["honey"]
                return honey(first)
            best: let
            score: let = Infinity
            for a in range(1, 450):
                c: let = attemptOnce(
                    p, i, seed + Math.floor((a - 1) / 20) * 73, (a - 1) % 20 + 1, M0, curr[i]
                )
                if not c.ok or (i == 10 and (not c.h.shortcut)):
                    continue
                h: let = c.h
                s: let = 10 * (curr[i].length - h.sig.length) + (
                    0 if i else Math.abs(h.tee.x - h.cup.x) / 150 + Math.abs(h.tee.y - h.cup.y - 480) / 90
                )
                if s < score:
                    best = h
                    score = s
                if (a >= 8 and best) and score < 10:
                    break
            console.log(i, p, best.sig, best.tee, best.cup, best.types)
            if not i:
                first = packHole(best)
            return packHole(best)

        holes: const = pars.map(_callback_7)
        console.log(
            JSON.stringify(
                addTourOB(
                    balance(
                        {"seed": seed, "pars": pars, "curr": curr, "holes": holes, "i": 0, "scores": []}
                    )
                )
            )
        )


if __name__ == "__main__":
    from run_checks import run

    run("bake")
