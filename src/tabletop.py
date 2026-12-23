"""Python source for the tabletop browser module. Compile with build.py."""


def browser_module():
    flavors: const = [
        ["SUNNY", "CHEDDAR", "#cb1932", "#ffb410", "#193269", "#f6a19a", "#fbd4ac"],
        ["TOASTY", "BUTTER", "#055591", "#2bcfc1", "#153359", "#347e56", "#f4cca1"],
        ["MERRY", "MINT", "#c21435", "#fa4954", "#073a4a", "#227956", "#cde6e1"],
        ["COCO", "CREAM", "#34246e", "#5470fb", "#4b2017", "#dbb690", "#f8e2b9"],
        ["SODA", "LEMON", "#0669a7", "#ffcb3e", "#163369", "#378695", "#f4deb5"],
        ["BERRY", "CRISP", "#cf143b", "#ea637a", "#293569", "#4d995c", "#ffe2b5"],
        ["HONEY", "WAFER", "#b14413", "#f7ae23", "#841e28", "#eed19a", "#c66945"],
        ["CHERRY", "FIZZ", "#bb1844", "#ff9351", "#691d49", "#377953", "#ffb683"],
        ["BERRY", "CREME", "#bc3363", "#ff8093", "#713673", "#e59caa", "#fce7cf"],
        ["JOLLY", "JELLY", "#7232b1", "#e955ac", "#4a266d", "#248883", "#fff0da"],
        ["PEACH", "PUFF", "#d54a35", "#faba34", "#982d40", "#408154", "#f5c179"],
        ["MAPLE", "BITES", "#a33433", "#f7ab36", "#721b26", "#cf9661", "#fff2d1"],
        ["COCO", "NIGHT", "#302175", "#9652da", "#18205a", "#22736a", "#606999"],
        ["HONEY", "PAWS", "#b3411d", "#ffbc31", "#532214", "#24765a", "#dc9850"],
        ["SALTY", "CHIPS", "#af4513", "#f6b02b", "#78371e", "#a77648", "#59363b"],
        ["MOON", "PIES", "#172e72", "#377dc7", "#271747", "#2c8256", "#35577f"],
        ["MELLO", "MINT", "#0b7a64", "#3ac393", "#12275b", "#237889", "#224060"],
        ["STAR", "CRUNCH", "#9e193c", "#f47826", "#1c2868", "#287958", "#502e5f"],
    ]

    def shade(c, roughness=0.55, opts={}):
        return construct(
            THREE.MeshStandardMaterial,
            {"color": construct(THREE.Color, c).convertSRGBToLinear(), "roughness": roughness, **opts},
        )

    def at(parent, m, x, y, z):
        m.position.set(x, y, z)
        parent.add(m)
        return m

    def disc(g, x, y, r, c):
        g.fillStyle = c
        g.beginPath()
        g.arc(x, y, r, 0, Math.PI * 2)
        g.fill()

    def biscuitPaint(g, x, y, r, dark):
        g.save()
        g.translate(x, y)
        g.scale(r / 120, r / 120)
        f: const = g.createRadialGradient(-24, -38, 1, 0, 0, 124)
        (["#795046", "#532d22", "#29140f"] if dark else ["#ffea96", "#ffb842", "#a3460d"]).forEach(
            lambda c, i: f.addColorStop(i * 0.5, c)
        )
        disc(g, 0, 0, 120, f)
        for i in range(0, 34):
            g.rotate(2 * Math.PI / 34)
            disc(g, 0, 104, 6, "#28130055")
            disc(g, 0, 102, 4, "#fff7ce70")
        for k in range(0, 2):
            for i in range(0, 12 if k else 6):
                g.rotate(Math.PI / (6 if k else 3))
                disc(g, 0, 74 if k else 39, 6, "#fff6b375")
                disc(g, 0, 71 if k else 36, 5, "#66250499")
                disc(g, -1, 69 if k else 34, 3, "#36150299")
        disc(g, 0, 0, 5, "#73281299")
        g.restore()

    def packageMap(f, dark):

        def _callback_1(g, w, h):
            grad: const = g.createLinearGradient(0, 0, w, h)
            [f[2], f[3], f[2]].forEach(lambda c, i: grad.addColorStop(i * 0.5, c))
            g.fillStyle = grad
            g.fillRect(0, 0, w, h)
            for i in range(0, 34):
                g.save()
                g.translate(490, 230)
                g.rotate(i * Math.PI / 17)
                g.beginPath()
                g.moveTo(0, 0)
                g.lineTo(740, 0)
                g.lineTo(740, 58)
                g.fillStyle = "#fff2bf24"
                g.fill()
                g.restore()
            for x in [0, 966]:
                g.fillStyle = f[2]
                g.fillRect(x, 0, 58, h)
                for i in range(3, 56, 6):
                    g.fillStyle = "#ffffff47"
                    g.fillRect(x + i, 0, 2, h)
                    g.fillStyle = "#27000044"
                    g.fillRect(x + i + 2, 0, 2, h)
            for i in range(0, 2):
                x: const = 833 if i else 191
                y: const = 310 if i else 240
                g.shadowColor = "#3a0f07"
                g.shadowBlur = 22
                g.shadowOffsetY = 15
                biscuitPaint(g, x, y, 112, dark)
                g.shadowColor = "transparent"
                disc(g, x, y - 13, 108, "#ffe599")
                biscuitPaint(g, x + 4, y - 34, 117, dark)
            g.translate(501, 246)
            g.rotate(-0.115)
            for [r, c] in [[236, "#863017"], [230, "#ffca4a"], [220, "#ffffdd"], [211, f[4]]]:
                g.beginPath()
                g.ellipse(0, 0, r, r * 0.81, 0, 0, 6.29)
                g.fillStyle = c
                g.fill()
            g.textAlign = "center"
            g.font = "bold italic 46px sans-serif"
            g.fillStyle = "#ffdd76"
            g.fillText("★   ★   ★", 0, -83)
            g.font = "italic 900 154px sans-serif"
            g.lineJoin = "round"
            g.strokeStyle = "#671725"
            g.lineWidth = 32
            g.strokeText(f[0], 0, 62, 535)
            g.strokeStyle = "#fffada"
            g.lineWidth = 19
            g.strokeText(f[0], 0, 51, 535)
            g.fillStyle = "#fa3820"
            g.fillText(f[0], 0, 51, 535)
            g.font = "bold 61px sans-serif"
            g.fillStyle = "#ffdd74"
            g.fillText(f[1], 0, 126, 316)
            g.resetTransform()
            g.fillStyle = "white"
            g.font = "bold 24px sans-serif"
            g.fillText("SANDWICH   BISCUITS", 516, 482)
            g.fillStyle = "#fff9da"
            g.fillRect(786, 46, 142, 56)
            g.fillStyle = f[4]
            g.font = "bold 31px sans-serif"
            g.fillText("6 PACK", 857, 86)
            speckle(g, w, h, 12000, ["#fff5eb18", "#320e1510"], 1)

        return mkTex(1024, 512, _callback_1)

    def packet(map):
        geo: const = construct(THREE.PlaneGeometry, 150, 94, 52, 26)
        pos: const = geo.attributes.position
        for i in range(0, pos.count):
            x: const = pos.getX(i)
            z: const = -pos.getY(i)
            u: const = Math.abs(x / 75)
            v: const = Math.abs(z / 47)
            bulge: const = Math.pow(Math.max(0, 1 - u**5), 0.56) * Math.sqrt(Math.max(0, 1 - v**3))
            wrinkle: const = (Math.sin(z * 0.76 + x * 0.15) + 0.6 * Math.sin(z * 1.83 + x * 0.4)) * u**4
            pos.setXYZ(
                i,
                x + (Math.cos(z * 1.74) * 1.15 if u > 0.99 else 0),
                1 + bulge * 29 + wrinkle + v**5 * Math.sin(x * 0.23),
                z,
            )
        geo.computeVertexNormals()
        return mesh(geo, shade("#ffffff", 0.41, {"map": map, "side": THREE.DoubleSide}))

    def biscuitStack(n, map, dark):
        g: const = construct(THREE.Group)
        edge: const = shade("#3c1c17" if dark else "#cc721b")
        cream: const = shade("#fff3d9" if dark else "#f7940c")
        top: const = shade("#fff", 0.65, {"map": map})
        for i in range(0, n):
            a: const = i * 13
            x: const = Math.sin(i * 4) * 2
            z: const = Math.sin(i) * 1.5
            profile: const = [
                [0, 0],
                [17, 0],
                [19, 1],
                [19, 4],
                [17, 5],
                [17, 8],
                [19, 9],
                [19, 11.5],
                [17, 13],
                [0, 13],
            ]

            def _callback_2(_arg_3):
                [r, y] = unpack(_arg_3)
                return construct(THREE.Vector2, r, y)

            geo: const = construct(THREE.LatheGeometry, profile.map(_callback_2), 36)
            obj: const = at(g, mesh(geo, edge), x, a, z)
            p: const = geo.attributes.position
            for j in range(0, p.count):
                if Math.floor(j / profile.length) % 2:
                    p.setX(j, p.getX(j) * 0.95)
                    p.setZ(j, p.getZ(j) * 0.95)
            at(g, mesh(construct(THREE.CylinderGeometry, 17.4, 17.4, 3.5, 24), cream), x, a + 6.5, z)
            at(
                g,
                mesh(construct(THREE.CircleGeometry, 17.3, 36).rotateX(-Math.PI / 2), top),
                x,
                a + 13.1,
                z,
            )
        return g

    def cafeCup(f):
        g: const = construct(THREE.Group)
        glaze: const = shade("#fff4d8", 0.22)
        trim: const = shade(f[4], 0.26)
        points: const = [
            [0, 0],
            [29, 0],
            [32, 3],
            [37, 56],
            [36, 59],
            [33, 59],
            [32, 56],
            [29, 12],
            [0, 12],
        ]
        at(
            g,
            mesh(
                construct(THREE.LatheGeometry, points.map(lambda p: construct(THREE.Vector2, *p)), 48),
                glaze,
            ),
            0,
            0,
            0,
        )
        at(g, mesh(construct(THREE.TorusGeometry, 20, 5, 10, 28), glaze), 36, 30, 0)
        at(g, mesh(construct(THREE.TorusGeometry, 34.7, 1.7, 8, 48).rotateX(Math.PI / 2), trim), 0, 59, 0)

        def _callback_4(c, w, h):
            c.fillStyle = "#80381a"
            c.fillRect(0, 0, w, h)
            disc(c, 128, 128, 125, "#d99748")
            disc(c, 128, 128, 117, "#ac5825")
            for i in range(0, 440):
                a: let = i * 0.8
                d: let = 110 + Math.random() * 17
                disc(c, 128 + Math.cos(a) * d, 128 + Math.sin(a) * d, Math.random() * 3, "#ffdeb18a")
            c.translate(128, 128)
            c.rotate(-0.6)
            for j in range(0, 7):
                for s in [-1, 1]:
                    c.beginPath()
                    c.ellipse(s * (33 - j * 3), 60 - j * 18, 39 - j * 4, 6, -s * 0.46, 0, 7)
                    c.fillStyle = "#fff1ce"
                    c.fill()
            disc(c, 0, -68, 13, "#fff1ce")
            c.fillRect(-3, -60, 6, 151)

        coffee: const = mkTex(256, 256, _callback_4)
        at(
            g,
            mesh(
                construct(THREE.CircleGeometry, 32, 48).rotateX(-Math.PI / 2),
                shade("#fff", 0.27, {"map": coffee}),
            ),
            0,
            53,
            0,
        )

        def _callback_5(c, w, h):
            c.fillStyle = f[4]
            c.fillRect(0, 0, w, h)
            c.font = "italic bold 82px sans-serif"
            c.textAlign = "center"
            c.fillStyle = "#fff3bc"
            c.fillText(f[0], 256, 92)

        label: const = mkTex(512, 128, _callback_5)
        at(
            g,
            mesh(
                construct(THREE.CylinderGeometry, 36.8, 34, 30, 36, 1, True, -1.5, 3),
                shade("#fff", 0.4, {"map": label}),
            ),
            0,
            32,
            0,
        )
        return g

    def deskPencil(len, col):
        g: const = construct(THREE.Group)

        def shaft(r1, r2, l, x, c, sides=18):
            at(
                g,
                mesh(
                    construct(THREE.CylinderGeometry, r1, r2, l, sides).rotateZ(-Math.PI / 2),
                    shade(c, 0.38),
                ),
                x,
                0,
                0,
            )

        shaft(5.4, 5.4, len - 31, -2, col, 6)
        shaft(1.1, 5.4, 14, len / 2 - 10.5, "#edbd81")
        shaft(0.22, 1.2, 4, len / 2 - 2, "#272539")
        shaft(5.3, 5.3, 8, -len / 2 + 4, "#f86e78")
        shaft(5.6, 5.6, 9, -len / 2 + 12, "#d3ab59")
        for i in range(0, 3):
            shaft(5.75, 5.75, 1, -len / 2 + 9 + i * 3, "#785233")
        return g

    def makeTable(h, rnd):
        f: const = flavors[h.idx]
        dark: const = [3, 8, 12, 15, 17].includes(h.idx)
        wood: const = [3, 6, 11, 14].includes(h.idx)

        def _callback_6(g, w, H):
            g.fillStyle = f[5]
            g.fillRect(0, 0, w, H)
            speckle(g, w, H, 6000 if wood else 23000, ["#1a0e1230", "#f7f3ca34"], 2)

        fabric: const = mkTex(512, 512, _callback_6)

        def _callback_7(g, w, H):
            g.fillStyle = f[6]
            g.fillRect(0, 0, w, H)
            speckle(g, w, H, 8500, ["#30150c12", "#fffeec28"], 2)

        bank: const = mkTex(512, 512, _callback_7)
        MT.carpet.map = fabric
        MT.dirtT.map = bank
        MT.dirtT.roughness = 0.8
        MT.rail.color.copy(shade(f[4] if h.idx % 3 == 0 else "#602510").color)
        MT.railTop.color.copy(shade("#e39825" if h.idx % 3 == 0 else "#a65320").color)
        MT.sea.color.copy(shade(["#e6f1f8", "#f6cfcb", "#95614e"][Math.floor(h.idx / 6)]).color)
        return {"f": f, "dark": dark, "wood": wood}

    def rim(h, runs, table):
        f: const = table.f
        blue: const = shade(f[4])
        yellow: const = shade("#ffe088")
        metal: const = shade("#f6bf55", 0.28)
        for q in runs:
            len: const = q.b - q.a
            mid: const = (q.a + q.b) / 2
            hor: const = q.o == "h"

            def _callback_8(obj, off, y):
                at(holeGroup, obj, mid if hor else q.l + off * q.n, y, q.l + off * q.n if hor else mid)
                if not hor:
                    obj.rotation.y = Math.PI / 2
                return obj

            piece: const = _callback_8
            if (not h.sig.includes("honey") and q.b - q.a >= 108) and (h.idx == 0 or h.idx % 5 == 3):
                pen: const = piece(deskPencil(len, "#fbb300" if q.n < 0 else "#177165"), 5.5, 5.3)
                if q.n < 0:
                    pen.rotation.y += Math.PI
            else:
                piece(boxM(len, 8, 8, MT.rail), 4, 4)
                piece(
                    mesh(construct(THREE.CylinderGeometry, 4, 4, len, 12).rotateZ(Math.PI / 2), MT.railTop),
                    4,
                    8,
                )
                for x in [-len / 2 + 3, len / 2 - 3]:
                    m: const = piece(
                        mesh(construct(THREE.CylinderGeometry, 3.1, 3.1, 2, 12), metal), 4, 11.5
                    )
                    m.position["x" if hor else "z"] += x
            if h.idx % 3 == 0 or h.idx == 8:
                piece(boxM(len, 0.06, 4.8, blue), -6, 0.25)
                piece(boxM(len, 0.06, 2.6, yellow), -11, 0.26)
            elif not h.sig.includes("honey"):
                piece(boxM(len, 0.06, 1.7, yellow), -4, 0.24)
            shadow: const = piece(
                boxM(
                    len,
                    0.03,
                    4,
                    construct(
                        THREE.MeshBasicMaterial,
                        {"color": 2692864, "transparent": True, "opacity": 0.19, "depthWrite": False},
                    ),
                ),
                -2,
                0.19,
            )
            shadow.castShadow = False

    def setTable(h, table, rnd, covered, key, F):
        _fields_9: const = table
        f: const = _fields_9.f
        dark: const = _fields_9.dark
        occupied: const = []
        xs: const = h.cells.map(lambda c: c.x)
        zs: const = h.cells.map(lambda c: c.y)
        x0: const = Math.min(*xs)
        x1: const = Math.max(*xs)
        z0: const = Math.min(*zs)
        z1: const = Math.max(*zs)
        cx: const = (x0 + x1) / 2
        cz: const = (z0 + z1) / 2
        cookie: const = mkTex(256, 256, lambda g: biscuitPaint(g, 128, 128, 130, dark))

        def _callback_10(g):
            grad: const = g.createRadialGradient(64, 64, 0, 64, 64, 64)
            grad.addColorStop(0, "#220809ac")
            grad.addColorStop(0.6, "#310e0c70")
            grad.addColorStop(1, "#29080000")
            g.fillStyle = grad
            g.fillRect(0, 0, 128, 128)

        shadeMap: const = mkTex(128, 128, _callback_10)
        blocked: const = h.cells.map(lambda c: [c.x, c.y, 26, 26])
        for [a, b] in h.reserve or []:
            blocked.push([(a + 0.5) * CELL, (b + 0.5) * CELL, 34, 34])
        for o in h.obRuns or []:
            for [a, b] in o.out:
                blocked.push([(a + 0.5) * CELL, (b + 0.5) * CELL, 40, 40])

        def _callback_11(w, d, fn, turn, rank):
            best: let = Infinity
            pos: let
            for x in range(x0 - 90, x1 + 90 + 1, 12):
                for z in range(z0 - 98, z1 + 105 + 1, 12):

                    def _callback_12(_arg_13):
                        [a, b, aw, ad] = unpack(_arg_13)
                        return Math.abs(a - x) < aw + w / 2 and Math.abs(b - z) < ad + d / 2

                    overlap: const = _callback_12
                    if occupied.some(overlap) or blocked.some(overlap):
                        continue
                    score: const = (
                        Math.hypot((x - cx) * 1.48, (z - cz) * 0.72)
                        + rnd() * 36
                        + ((z - cz) * 0.59 if rank == 1 else 0)
                        + (rnd() * 115 if rank > 7 else 0)
                    )
                    if score < best:
                        best = score
                        pos = [x, z]
            if not pos:
                return
            [x, z] = unpack(pos)
            g: const = fn()
            g.rotation.y = turn
            at(holeGroup, g, x, 1.1, z)
            regFade(g, True)
            occupied.push([x, z, w / 2 + 2, d / 2 + 2])
            for i in range(-3, COLS + 3):
                for j in range(-3, ROWS + 3):
                    if (
                        Math.abs((i + 0.5) * CELL - x) < w / 2 + 20
                        and Math.abs((j + 0.5) * CELL - z) < d / 2 + 20
                    ):
                        covered.add(key(i, j))
            plane: const = construct(
                THREE.Mesh,
                construct(THREE.PlaneGeometry, w * 1.48, d * 1.52).rotateX(-Math.PI / 2),
                construct(
                    THREE.MeshBasicMaterial, {"map": shadeMap, "transparent": True, "depthWrite": False}
                ),
            )
            at(holeGroup, plane, x + 3, -0.08, z + 1)

        choose: const = _callback_11
        wrap: const = lambda: packet(packageMap(f, dark))
        dessert: const = [3, 6, 8, 9, 11, 12, 15, 17].includes(h.idx)
        pop: const = [4, 7, 10, 12, 14, 16, 17].includes(h.idx)
        if (h.idx % 3 == 0 or h.idx == 1) or h.idx == 7:
            choose(95, 95, lambda: morningPlate(f), -0.16, 0)
        choose(46, 46, jamPot, 0.04, 1)
        choose(34, 34, berryPile, 0.1, 1)
        choose(82, 87, lambda: tumbler(h.idx % 2 == 0), -0.14, 1)
        choose(149, 107, (lambda: chocolate(f)) if dessert else wrap, 0.19, 0)
        choose(78, 86, lambda: tumbler(h.idx % 2 != 0), 0.22, 2)
        choose(48, 48, lambda: biscuitStack(4, cookie, dark), 0.35, 2)
        choose(43, 43, lambda: biscuitStack(1, cookie, dark), -0.2, 3)
        choose(90, 90, lambda: pastries(f, 0 if h.idx == 13 else Math.floor(h.idx / 6), rnd), 0.13, 4)
        choose(
            86,
            62,
            lambda: PB[["bread", "bread", "bread", "cheese", "butter", "bread"][h.idx % 6]](79, 53, rnd),
            -0.1,
            4,
        )
        choose(48, 48, lambda: biscuitStack(2, cookie, dark), -0.2, 5)

        def _callback_14():
            a: let = wrap() if dessert else chocolate(f)
            a.scale.setScalar(0.78)
            return a

        choose(126, 68, _callback_14, -0.17, 7)
        for i in range(0, 8):
            k: const = (
                "mint"
                if i == 0
                else "strawb"
                if (i + h.idx) % 3 == 0
                else "mint"
                if h.idx % 3 == 2
                else "mintO"
                if i % 2
                else "strawb"
            )
            choose(31, 31, lambda: berryPile() if i % 3 == 1 else decor(k, rnd), rnd() * 6, 8)

    def crockery(f):
        g: const = construct(THREE.Group)
        p: const = [[0, 1], [28, 1], [32, 2], [43, 7], [43, 9], [40, 10], [30, 5], [0, 5]]
        at(
            g,
            mesh(
                construct(THREE.LatheGeometry, p.map(lambda a: construct(THREE.Vector2, *a)), 48),
                shade("#fffaed", 0.25),
            ),
            0,
            0,
            0,
        )
        for r in [38, 41]:
            at(
                g,
                mesh(construct(THREE.TorusGeometry, r, 1.05, 6, 48).rotateX(1.571), shade(f[4])),
                0,
                9.2 if r == 38 else 10,
                0,
            )
        return g

    def pastries(f, kind, rnd):
        g: const = crockery(f)
        if kind == 0:
            for i in range(0, 4):
                side: const = shade("#e6a042" if i % 2 else "#bb6729")
                top: const = shade("#ffbd5d")
                at(
                    g,
                    mesh(construct(THREE.CylinderGeometry, 29, 29, 6.5, 36), [side, top, side]),
                    Math.sin(i) * 1.6,
                    8 + i * 6,
                    0,
                )
            preserve(g, 0, 30, 0, 23)
            for [x, z] in [[-14, -13], [-2, -15], [-16, -1]]:
                at(g, berries("blue", 6), x, 36, z)
            at(g, boxM(17, 5, 14, shade("#ffe284")), 0, 33, 0).rotation.y = 0.4
        elif kind == 1:
            dough: const = shade("#cb732c")
            at(
                g,
                mesh(construct(THREE.TorusGeometry, 20, 11, 18, 40).rotateX(Math.PI / 2), dough),
                0,
                16,
                0,
            )
            icing: const = construct(THREE.TorusGeometry, 20, 11.4, 14, 42)
            p: const = icing.attributes.position
            for i in range(0, p.count):
                if p.getZ(i) < 0:
                    p.setZ(i, p.getZ(i) * 0.14 + Math.sin(p.getX(i) * 0.54) * 1.3)
            at(g, mesh(icing.rotateX(Math.PI / 2), shade("#ee709a", 0.22)), 0, 16, 0)
            confetti: const = construct(
                THREE.InstancedMesh,
                construct(THREE.CylinderGeometry, 1, 1, 6, 5).rotateX(1.57),
                shade("#fff"),
                36,
            )
            for i in range(0, 36):
                a: const = rnd() * 6.28
                r: const = 16 + rnd() * 9
                confetti.setMatrixAt(
                    i,
                    construct(THREE.Matrix4)
                    .makeRotationY(a * 4)
                    .setPosition(Math.cos(a) * r, 16 + Math.sqrt(131 - (r - 20) ** 2), Math.sin(a) * r),
                )
                confetti.setColorAt(
                    i, construct(THREE.Color, [7661542, 16776114, 16725796, 4460875][i % 4])
                )
            g.add(confetti)
        else:
            cheese: const = shade("#ffb637")
            crust: const = shade("#ab581e")
            salami: const = shade("#bc2715")
            seeds: const = shade("#ffda8c")
            at(g, mesh(construct(THREE.CylinderGeometry, 34, 34, 5, 36), cheese), 0, 9, 0)
            at(g, mesh(construct(THREE.TorusGeometry, 32, 3.5, 8, 40).rotateX(1.571), crust), 0, 11, 0)
            for i in range(0, 8):
                a: const = i * 6.28 / 7
                r: const = 0 if i == 7 else 20
                at(
                    g,
                    mesh(construct(THREE.CylinderGeometry, 6.7, 7, 1.4, 14), salami),
                    Math.cos(a) * r,
                    12.5,
                    Math.sin(a) * r,
                )
                at(g, sph(1, seeds), Math.cos(a) * r + 2, 13, Math.sin(a) * r)
        return g

    def floatCup(f):
        g: const = construct(THREE.Group)

        def _callback_15(c, w, H):
            c.fillStyle = "#fff4de"
            c.fillRect(0, 0, w, H)
            c.fillStyle = f[2]
            for i in range(0, 16):
                c.fillRect(i * 32, 0, 16, H)
            disc(c, 256, 128, 102, f[4])
            c.font = "bold italic 60px sans-serif"
            c.fillStyle = "#fff8af"
            c.textAlign = "center"
            c.fillText(f[0], 256, 149, 188)

        stripe: const = mkTex(512, 256, _callback_15)
        at(
            g,
            mesh(construct(THREE.CylinderGeometry, 32, 24, 70, 40), shade("#fff", 0.42, {"map": stripe})),
            0,
            35,
            0,
        )
        white: const = shade("#fff6db")
        red: const = shade(f[2])
        at(g, mesh(construct(THREE.CylinderGeometry, 31, 35, 5, 36), white), 0, 71, 0)
        at(g, mesh(construct(THREE.CylinderGeometry, 27, 29, 4, 36), white), 0, 75, 0)
        straw: const = construct(THREE.Group)
        at(g, straw, 0, 77, 0)
        straw.rotation.z = -0.38
        for i in range(0, 8):
            at(
                straw,
                mesh(construct(THREE.CylinderGeometry, 3, 3, 5.1, 14), red if i % 2 else white),
                0,
                2 + i * 5,
                0,
            )
        at(straw, mesh(construct(THREE.CylinderGeometry, 2, 2, 0.4, 14), shade("#351525")), 0, 39.6, 0)
        return g

    def chocolate(f):
        g: const = construct(THREE.Group)
        bar: const = shade("#542415", 0.28)
        foil: const = shade("#e9d8bf", 0.32)
        at(g, boxM(129, 6, 72, bar), 0, 4, 0)
        for i in range(0, 3):
            for j in range(0, 3):
                sq: const = at(
                    g,
                    mesh(construct(THREE.CylinderGeometry, 12, 15, 6, 4).rotateY(Math.PI / 4), bar),
                    i * 22 + 7,
                    10,
                    j * 23 - 23,
                )
                at(g, boxM(12, 0.7, 12, shade("#713920")), sq.position.x, 13, sq.position.z)
        at(g, boxM(70, 14, 75, foil), -31, 8, 0)

        def _callback_16(c, w, H):
            c.fillStyle = f[2]
            c.fillRect(0, 0, w, H)
            c.strokeStyle = "#ffd77b"
            c.lineWidth = 6
            c.strokeRect(10, 10, w - 20, H - 20)
            c.textAlign = "center"
            disc(c, 128, 145, 100, f[4])
            c.fillStyle = "#ffde81"
            c.font = "bold 39px sans-serif"
            c.fillText("★", 128, 100)
            c.font = "bold italic 54px sans-serif"
            c.fillText(f[0], 128, 168, 210)
            c.fillStyle = "white"
            c.font = "bold 27px sans-serif"
            c.fillText("CACAO", 128, 210)
            c.fillText("72%", 128, 282)

        wrapper: const = mkTex(256, 320, _callback_16)
        at(g, boxM(62, 16, 77, shade("#fff", 0.4, {"map": wrapper})), -36, 8, 0)
        return g
