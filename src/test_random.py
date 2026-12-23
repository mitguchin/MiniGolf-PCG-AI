"""Python source for the test_random browser module. Compile with build.py."""


def browser_module():
    snack: const = unpackHole(base_tour().holes[8])
    j: const = snack.jaw
    kw__assert(auditTraffic(snack))
    kw__assert(not auditTraffic({**snack,"jaw":{**j,"x":342}}))
    jump: const = {"x":60,"y":543,"w":60,"h":30,"dx":0,"dy":-1}
    for route in [snack,{**snack,"holeWarp":None,"shortcut":{"x":234,"y":378,"r":8}}]:
        kw__assert(auditTraffic({**route,"kickers":[jump]}))
        kw__assert(not auditTraffic({**route,"kickers":[{**jump,"dy":1}]}))
        kw__assert(not auditTraffic({**route,"kickers":[{**jump,"x":348,"y":435,"dy":1}]}))
        kw__assert(not auditTraffic({**route,"jaw":{**j,"x":342}}))
    balloon: const = unpackHole(base_tour().holes[10])
    kw__assert(auditTraffic(balloon))
    kw__assert(not auditTraffic({**balloon,"bears":[{"mx":180,"my":450,"nx":0,"ny":-1,"reach":46}]}))
    kw__assert(jawSite(snack,j.x,j.y,j.r))
    kw__assert(not jawSite({**snack,"tee":{"x":j.x,"y":j.y+MAXD/2}},j.x,j.y,j.r))
    kw__assert(not jawSite({**snack,"bumpers":[{"x":j.x+60,"y":j.y,"r":8}]},j.x,j.y,j.r))
    kw__assert(not jawSite({**snack,"zones":[{"x":j.x+45,"y":j.y,"w":20,"h":20}]},j.x,j.y,j.r))
    kw__assert(not jawSite({**snack,"mills":[{"x":j.x-80,"y":j.y,"arm":30}]},j.x,j.y,j.r))
    kw__assert.deepEqual(unpackHole(packHole(snack)).jaw,j)
    sample: const = unpackHole(base_tour().holes[10])
    kw__assert(not shortcutSite(sample, 378, 224, 8))
    kw__assert(shortcutSite(sample, 384, 354, 8))
    kw__assert(not shortcutSite(sample, 384, 344, 8))
    paw: const = {"mx": 0, "my": 0, "reach": 46}
    edge: const = pawRange(paw) + CELL
    for type in ["water", "sand", "chocolate"]:
        z: const = {"x": edge - 1, "y": -10, "w": 100, "h": 20, "type": type}
        map: const = {"zones": [z]}
        if safeBearSite(map, paw):
            raise Error("Hazard too close " + type)
        z.x = edge
        if not safeBearSite(map, paw):
            raise Error("Safe gap rejected " + type)
    if safeBearSite({"zones": [], "obRuns": [{"x0": 0, "y0": edge - 1, "x1": 90, "y1": edge - 1}]}, paw):
        raise Error("OB too close")
    if (ui.includes("U0000") or not ui.includes("Choose one of three")) or not ui.includes(
        "Choose one of two"
    ):
        raise Error("Card localization")
    # The same open floor must reject a hazard in an unused side pocket,
    # but accept a hazard that can be avoided with a small change in aim.
    floor: const = {
        "grid":Array(COLS*ROWS).fill(1), "lv":Array(COLS*ROWS).fill(0),
        "zones":[], "boosts":[], "slopes":[], "kickers":[], "bumpers":[], "spinners":[],
        "mills":[], "cookies":[], "gates":[], "toasters":[], "bears":[], "worms":[], "pipes":[]
    }
    line: const = [{"x":90,"y":180},{"x":90,"y":216},{"x":90,"y":252}]
    for kind in ["water","sand","chocolate"]:
        zone: const = {"x":220,"y":192,"w":54,"h":48,"type":kind}
        floor.zones=[zone]
        if encounters(floor,line):
            raise Error("Ignored side pocket " + kind)
        zone.x=100
        if not encounters(floor,line):
            raise Error("Playable dodge rejected " + kind)
    floor.zones=[]
    floor.toasters=[{"x":240,"y":216,"ux":0,"uy":1,"half":36}]
    if encounters(floor,line):
        raise Error("Unreachable toaster")
    floor.toasters[0].x=90
    if not encounters(floor,line):
        raise Error("Lane toaster rejected")
    floor.P=[{"x":90,"y":252},{"x":90,"y":468},{"x":198,"y":468},{"x":198,"y":180}]
    floor.tee=floor.P[0]
    floor.cup=floor.P[3]
    bfsDist(floor)
    if followsCourse(floor):
        raise Error("Folded layout with unused lower half")
    seed: const = 24421
    pars: const = planPars(mulberry(seed))
    curr: const = buildCurriculum(mulberry(seed * 7 + 13))
    addPipeMazes(curr, pars, mulberry(seed * 13 + 5))
    for i in range(0, 18):
        c: const = genHoleSync(pars[i], i, seed, M0, 60, curr[i])
        if not c.best:
            raise Error("No layout " + i)
        h: const = c.best.h

        def _callback_1(_arg_2):
            [k] = unpack(_arg_2)
            return k == "ice"

        if h.zones.some(lambda z: z.type == "ice") or OBS.some(_callback_1):
            raise Error("Striped pad " + i)
        configure(h, M0)
        if (
            (not validRandomLayout(h) or not auditTraffic(h)) or h.par != pars[i]
        ) or h.ai.stage != Math.floor(i / 6):
            raise Error("Invalid layout " + i)
    console.log("Random tour PASS", pars)


if __name__ == "__main__":
    from run_checks import run

    run("test_random")
