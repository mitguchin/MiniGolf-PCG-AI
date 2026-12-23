"""Python source for the breakfast browser module. Compile with build.py."""


def browser_module():
    pantry: let = {}

    def surface(key, paint, rough=0.7, depth=0.25, size=256):
        if not pantry[key]:
            map: const = mkTex(size, size, lambda c, w: paint(c, w, mulberry(803)))
            pantry[key] = shade("#fff", rough, {"map": map, "bumpMap": map, "bumpScale": depth})
        return pantry[key]

    def loafSlice(toasted=False):
        g: const = construct(THREE.Group)
        shape: const = construct(THREE.Shape)
        shape.moveTo(-21, -27)
        shape.lineTo(21, -27)
        shape.quadraticCurveTo(25, -27, 25, -23)
        shape.lineTo(25, 10)
        shape.bezierCurveTo(35, 18, 24, 29, 10, 29)
        shape.quadraticCurveTo(0, 31, -10, 29)
        shape.bezierCurveTo(-24, 29, -35, 18, -25, 10)
        shape.lineTo(-25, -23)
        shape.quadraticCurveTo(-25, -27, -21, -27)

        def _callback_1(c, w, r):
            c.fillStyle = "#b35b1c"
            c.fillRect(0, 0, w, w)
            for i in range(0, 5600):
                c.fillStyle = "#ffb04b59" if i % 3 else "#62200660"
                c.fillRect(r() * w, r() * w, r() * 5, 1 + r() * 2)

        crust: const = surface("crust", _callback_1, 0.82, 0.65)

        def _callback_2(c, w, r):
            grad: const = c.createRadialGradient(240, 240, 5, 256, 256, 300)
            (
                ["#dda056", "#f6c881", "#fce2a5", "#d6862d"]
                if toasted
                else ["#fff8da", "#fff2cf", "#ffe9b0", "#d78738"]
            ).forEach(lambda v, i: grad.addColorStop(i / 3, v))
            c.fillStyle = grad
            c.fillRect(0, 0, w, w)
            for i in range(0, 18000):
                x: const = r() * w
                y: const = r() * w
                a: const = 0.5 + Math.pow(r(), 7) * 5
                b: const = a * (0.5 + r() * 0.84)
                t: const = r() * 3
                c.fillStyle = "#fffde688"
                c.beginPath()
                c.ellipse(x, y + 1.7, a, b, t, 0, 7)
                c.fill()
                c.fillStyle = "#9f550938" if i % 5 else "#813e1549"
                c.beginPath()
                c.ellipse(x, y, a, b, t, 0, 7)
                c.fill()

        bread: const = surface("slice" + toasted, _callback_2, 0.94, 1.5, 512)
        base: const = construct(
            THREE.ExtrudeGeometry,
            shape,
            {"depth": 5, "bevelSize": 1.25, "bevelThickness": 1.25, "bevelSegments": 4},
        )
        uv: const = base.attributes.uv
        for i in range(0, uv.count):
            uv.setXY(i, uv.getX(i) / 60 + 0.5, uv.getY(i) / 64 + 0.5)
        g.add(mesh(base.translate(0, 0, -2.5), crust))
        face: const = construct(THREE.ShapeGeometry, shape)
        u: const = face.attributes.uv
        for i in range(0, u.count):
            u.setXY(i, u.getX(i) / 60 + 0.5, u.getY(i) / 64 + 0.5)
        for side in [-1, 1]:
            panel: const = at(g, mesh(face, bread), 0, 0, side * 3.79)
            panel.scale.set(0.947, 0.947, 1)
            if side < 0:
                panel.rotation.y = Math.PI
        return g

    def jamFinish():

        def _callback_3(c, w, r):
            c.fillStyle = "#a00723"
            c.fillRect(0, 0, w, w)
            for i in range(0, 760):
                x: const = r() * w
                y: const = r() * w
                disc(c, x, y, 1 + r() * 11, ["#50021768", "#ed244245", "#ff675135"][i % 3])
                if i % 5 == 0:
                    c.fillStyle = "#ffaf5cb8"
                    c.beginPath()
                    c.ellipse(x, y, 1.4, 2.9, r() * 4, 0, 7)
                    c.fill()

        return surface("preserve", _callback_3, 0.17, 1.32)

    def preserve(g, x, y, z, r):
        sh: const = construct(THREE.Shape)
        for i in range(0, 96):
            a: const = i * Math.PI / 48
            b: const = r * (
                1 + 0.077 * Math.sin(5 * a) + 0.055 * Math.sin(9 * a) + 0.045 * Math.sin(14 * a)
            )
            sh["lineTo" if i else "moveTo"](b * Math.cos(a), b * Math.sin(a))
        sh.closePath()
        geo: const = construct(
            THREE.ExtrudeGeometry,
            sh,
            {"depth": 0.75, "bevelThickness": 0.65, "bevelSize": 0.63, "bevelSegments": 3},
        )
        uv: const = geo.attributes.uv
        for j in range(0, uv.count):
            uv.setXY(j, 0.5 + uv.getX(j) / (2.4 * r), 0.5 + uv.getY(j) / (2.4 * r))
        at(g, mesh(geo.rotateX(-Math.PI / 2), jamFinish()), x, y, z)
        for i in range(0, 12):
            at(
                g,
                sph(r * 0.17, jamFinish(), 10),
                x + Math.sin(i * 3) * r * 0.75,
                y + 0.85,
                z + Math.cos(i * 5) * r * 0.59,
            ).scale.set(1, 0.37, 0.8)

    def berries(kind, r):
        # The texture, sculpted fruit and leaves are identical for a given size.
        key: const = "fruit/" + kind + "/" + r
        if not pantry[key]:
            pantry[key] = buildFruit(kind, r)
        return pantry[key].clone()

    def buildFruit(kind, r):
        g: const = construct(THREE.Group)
        blue: const = kind == "blue"
        straw: const = kind == "strawb"
        apple: const = kind == "apple"

        def _callback_4(c, w, R):
            grad: const = c.createLinearGradient(0, 0, 0, w)
            (
                ["#354878", "#7183b6", "#30365e"]
                if blue
                else ["#a3000a", "#f32110", "#ff703d"]
                if straw
                else ["#f59637", "#c81617", "#8f0a06"]
                if apple
                else ["#fbb52a", "#ff8d04", "#e45a00"]
            ).forEach(lambda v, i: grad.addColorStop(i / 2, v))
            c.fillStyle = grad
            c.fillRect(0, 0, w, w)
            for i in range(0, 7000):
                x: const = R() * w
                y: const = R() * w
                disc(c, x, y, R() * (4 if blue else 1.6), "#fffbd02e" if i % 2 else "#31101226")
            if straw:
                for i in range(0, 10):
                    for j in range(0, 16):
                        x: let = (j + 0.28 + 0.44 * (i % 2)) * 16
                        y: let = i * 23 + 24
                        for [a, b, v] in [[5, 8, "#9c0411"], [2.3, 5, "#ffc359"]]:
                            c.fillStyle = v
                            c.beginPath()
                            c.ellipse(x, y, a, b, 0.21, 0, 7)
                            c.fill()

        mat: const = surface(kind, _callback_4, 0.57 if blue else 0.31, 0.6 if straw else 0.28)
        geom: const = construct(THREE.SphereGeometry, r, 32, 24)
        p: const = geom.attributes.position
        for i in range(0, p.count):
            x: const = p.getX(i)
            y: const = p.getY(i) / r
            z: const = p.getZ(i)
            f: const = (1 + 0.44 * y if straw else 1) + (0.014 if blue else 0.033) * Math.sin(
                5 * Math.atan2(z, x)
            ) * y * y
            h: const = (
                y * 1.28
                if straw
                else y * 0.91 - 0.18 * Math.pow(Math.max(0, y), 14)
                if blue
                else y - 0.25 * y**13
                if apple
                else y * 0.97
            )
            p.setXYZ(i, x * f, h * r, z * f)
        geom.computeVertexNormals()
        g.add(mesh(geom, mat))
        if blue:
            k: const = shade("#18213d")
            at(g, sph(0.25 * r, k, 14), 0, 0.765 * r, 0).scale.y = 0.32
            for i in range(0, 5):
                a: const = i * 1.257
                o: const = at(
                    g,
                    mesh(construct(THREE.ConeGeometry, r * 0.14, r * 0.29, 5), k),
                    r * 0.235 * Math.sin(a),
                    r * 0.89,
                    r * 0.235 * Math.cos(a),
                )
                o.rotation.order = "YXZ"
                o.rotation.y = a
                o.rotation.x = 0.76
        else:
            stem: const = at(
                g,
                mesh(construct(THREE.CylinderGeometry, 0.075 * r, 0.09 * r, 0.4 * r, 7), shade("#603518")),
                0,
                r * (1.32 if straw else 1),
                0,
            )
            stem.rotation.z = 0.21
            for i in range(0, 7 if straw else 1):
                a: const = i * 6.28 / 7 + 0.6
                leaf: const = at(
                    g,
                    sph(r, shade("#53811e" if i % 2 else "#346526"), 10),
                    Math.sin(a) * r * 0.42,
                    r * (1.17 if straw else 1.05),
                    Math.cos(a) * r * 0.42,
                )
                leaf.scale.set(0.215, 0.044, 0.54)
                leaf.rotation.order = "YXZ"
                leaf.rotation.y = a
                leaf.rotation.x = 0.42 if straw else -0.19
        return g

    def jamPot():
        g: const = construct(THREE.Group)
        glass: const = shade("#d4f3f3", 0.14, {"metalness": 0.38})
        jar: const = construct(
            THREE.LatheGeometry,
            [[0, 0], [16, 0], [19, 3], [19, 24], [16, 28], [16, 32], [14, 32], [14, 27]].map(
                lambda a: construct(THREE.Vector2, *a)
            ),
            40,
        )
        g.add(mesh(jar, jamFinish()))

        def _callback_5(c, w):
            c.fillStyle = "#fff2c4"
            c.fillRect(0, 0, w, w)
            for y in [6, w - 14]:
                c.fillStyle = "#bf1429"
                c.fillRect(0, y, w, 8)
            c.fillStyle = "#86121b"
            c.font = "bold 121px Georgia"
            c.textAlign = "center"
            c.fillText("JAM", 128, 166, 224)

        bandMat: const = surface("paper", _callback_5, 0.82, 0)
        bandMat.map.repeat.set(3, 1)
        at(g, mesh(construct(THREE.CylinderGeometry, 19.15, 19.15, 14, 48, 1, True), bandMat), 0, 14, 0)
        for [y, r] in [[2, 18], [27, 16], [30, 16], [33, 16]]:
            at(g, mesh(construct(THREE.TorusGeometry, r, 1.05, 8, 48).rotateX(1.57), glass), 0, y, 0)
        preserve(g, 0, 30, 0, 13.8)
        at(g, mesh(construct(THREE.CylinderGeometry, 14.7, 14.7, 2, 40), jamFinish()), 0, 29.5, 0)
        return g

    def morningPlate(f):
        g: const = crockery(f)
        for i in range(0, 2):
            s: const = at(g, loafSlice(i == 1), -4, 10 + i * 7.8, 0)
            s.rotation.order = "YXZ"
            s.rotation.x = -Math.PI / 2
            s.rotation.y = 0.27 if i else -0.1
        preserve(g, -5, 22.1, 0, 19)
        for [x, z, r] in [[24, -17, 6.4], [29, -5, 6.3], [30, 7, 6], [-14, -11, 5.7], [-4, -12, 5.4]]:
            at(g, berries("blue", r), x, 28.4 if x < 0 else 12.8, z).rotation.x = 0.35
        fruit: const = at(g, berries("strawb", 8.9), 20, 15, 21)
        fruit.rotation.x = -0.76
        return g

    def berryPile():
        g: const = construct(THREE.Group)
        for [x, y, z, a] in [[-6, 6, 5, 0.2], [6, 6, 4, -0.37], [1, 6, -6, 0.62], [0, 15, 0, 0.35]]:
            at(g, berries("blue", 6.3), x, y, z).rotation.z = a
        return g
