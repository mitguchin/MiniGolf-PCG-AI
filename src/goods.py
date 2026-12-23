"""Python source for the goods browser module. Compile with build.py."""


def browser_module():

    def crumb(dark, stamp):
        rnd: const = mulberry(46 if dark else 74)

        def _callback_1(c):
            grad: const = c.createRadialGradient(230, 212, 30, 256, 256, 270)
            (["#915536", "#62321f", "#36180e"] if dark else ["#ffe19a", "#eda247", "#ac5117"]).forEach(
                lambda v, i: grad.addColorStop(i / 2, v)
            )
            c.fillStyle = grad
            c.fillRect(0, 0, 512, 512)
            for i in range(0, 23000):
                x: const = rnd() * 512
                y: const = rnd() * 512
                r: const = 0.4 + Math.pow(rnd(), 5) * 3.6
                if r > 2.5:
                    disc(c, x, y + 1.9, r, "#fff0bb52")
                disc(c, x, y, r, "#2c0d003e" if i % 3 else "#fffbd94a")
            if stamp:
                c.translate(256, 256)
                for [x, y, col] in [[3, 4, "#29120bd9"], [-2, -3, "#e9ad777a"], [0, 0, "#713e28"]]:
                    c.save()
                    c.translate(x, y)
                    c.strokeStyle = col
                    c.lineWidth = 10
                    for r in [76, 184, 211]:
                        c.beginPath()
                        c.arc(0, 0, r, 0, Math.PI * 2)
                        c.stroke()
                    for i in range(0, 12):
                        c.rotate(Math.PI / 6)
                        c.beginPath()
                        c.moveTo(0, 95)
                        c.lineTo(23, 133)
                        c.lineTo(0, 168)
                        c.lineTo(-23, 133)
                        c.closePath()
                        c.stroke()
                        disc(c, 34, 107, 9, col)
                    for i in range(0, 6):
                        c.rotate(Math.PI / 3)
                        disc(c, 0, 41, 16, col)
                    c.restore()

        tex: const = mkTex(512, 512, _callback_1)
        return shade("#fff", 0.88, {"map": tex, "bumpMap": tex, "bumpScale": 1.3})

    def sandwich(group, r):
        face: const = crumb(True, True)
        side: const = crumb(True, False)
        group.add(
            mesh(
                construct(THREE.CylinderGeometry, r * 0.92, r * 0.92, 4, 64).rotateZ(Math.PI / 2),
                shade("#fff2d2", 0.58),
            )
        )
        for s in [-1, 1]:
            geo: const = construct(THREE.CylinderGeometry, r, r, 4.6, 128)
            p: const = geo.attributes.position
            for j in range(0, p.count):
                x: const = p.getX(j)
                z: const = p.getZ(j)
                f: const = 0.975 + 0.025 * Math.cos(Math.atan2(z, x) * 32)
                p.setXYZ(j, x * f, p.getY(j), z * f)
            geo.computeVertexNormals()
            at(group, mesh(geo.rotateZ(Math.PI / 2), [side, face, face]), s * 4.2, 0, 0)
            at(
                group,
                mesh(construct(THREE.TorusGeometry, r * 0.85, 0.66, 7, 56).rotateY(Math.PI / 2), side),
                s * 6.55,
                0,
                0,
            )

    def teddyBiscuit(g, dark):
        s: const = construct(THREE.Shape)
        path: const = [
            [0, 24],
            [8, 23],
            [12, 27],
            [17, 25],
            [18, 20],
            [15, 16],
            [16, 10],
            [12, 5],
            [20, 3],
            [21, -3],
            [18, -6],
            [13, -5],
            [13, -12],
            [17, -18],
            [15, -23],
            [9, -25],
            [4, -23],
            [2, -18],
            [0, -18],
        ]

        def _callback_2(_arg_3):
            [x, y] = unpack(_arg_3)
            return [-x, y]

        def _callback_4(_arg_5):
            [x, y] = unpack(_arg_5)
            return construct(THREE.Vector3, x, y, 0)

        curve: const = construct(
            THREE.CatmullRomCurve3,
            path.concat(path.slice(1, -1).reverse().map(_callback_2)).map(_callback_4),
            True,
        )

        def _callback_6(_arg_7, i):
            _fields_8: const = _arg_7
            x: const = _fields_8.x
            y: const = _fields_8.y
            return s.lineTo(x, y) if i else s.moveTo(x, y)

        curve.getPoints(124).forEach(_callback_6)
        dough: const = crumb(dark, False)
        edge: const = shade("#51230f" if dark else "#b6641f")
        ink: const = shade("#311108" if dark else "#79370e")
        geo: const = construct(
            THREE.ExtrudeGeometry,
            s,
            {"depth": 4, "bevelThickness": 2, "bevelSize": 1.35, "bevelSegments": 4},
        )
        uv: const = geo.attributes.uv
        for j in range(0, uv.count):
            uv.setXY(j, 0.5 + uv.getX(j) / 50, 0.5 + uv.getY(j) / 58)
        g.add(mesh(geo.rotateX(-Math.PI / 2), [dough, edge]))

        def _callback_9(x, y, z, r, h, m):
            o: const = at(g, sph(r, m, 16), x, y, z)
            o.scale.y = h / r

        dot: const = _callback_9
        for n in [-1, 1]:
            dot(n * 5.8, 6, -15, 1.6, 0.6, ink)
            dot(n * 13, 6, -21, 2.8, 0.5, edge)
            dot(n * 10, 6, 19, 4, 0.55, edge)
        dot(0, 6, -9, 5.6, 1.6, dough)
        dot(0, 7.5, -10.7, 2.4, 0.8, ink)
        at(
            g,
            mesh(construct(THREE.TorusGeometry, 3, 0.65, 6, 20, Math.PI).rotateX(Math.PI / 2), ink),
            0,
            7.5,
            -9,
        )
        at(g, mesh(construct(THREE.TorusGeometry, 8, 0.78, 6, 30).rotateX(Math.PI / 2), edge), 0, 6, 7)
        for i in range(-1, 1 + 1):
            dot(i * 3.7, 6, 7, 1.1, 0.4, ink)

    def aerostat(v):

        def _callback_10(c, w, h):
            for i in range(0, 16):
                x: const = i * 64
                c.fillStyle = ["#d62f19", "#ffb719", "#fff1bb", "#088f91"][i % 4]
                c.fillRect(x, 0, 64, h)
                c.fillStyle = "#fff3b5" if i % 2 else "#cc2910"
                c.beginPath()
                c.moveTo(x, 180)
                c.lineTo(x + 32, 131)
                c.lineTo(x + 64, 180)
                c.lineTo(x + 32, 229)
                c.fill()
                fade: const = c.createLinearGradient(x, 0, x + 64, 0)
                ["#2c080265", "#ffffff25", "#2f100558"].forEach(lambda k, j: fade.addColorStop(j * 0.5, k))
                c.fillStyle = fade
                c.fillRect(x, 0, 64, h)
                c.fillStyle = "#38120288"
                c.fillRect(x, 0, 2, h)
            for y in range(0, h, 42):
                c.fillStyle = "#38150352"
                c.fillRect(0, y, w, 1)
                c.fillStyle = "#fff8c963"
                c.fillRect(0, y + 1, w, 1)
            for i in range(0, 20000):
                c.fillStyle = "#ffffff22" if i % 2 else "#22000022"
                c.fillRect(rnd() * w, rnd() * h, 1, 3)

        rnd: const = mulberry(321)
        cloth: const = mkTex(1024, 512, _callback_10)
        contour: const = [
            [7, 20],
            [9, 25],
            [16, 34],
            [24, 44],
            [28, 54],
            [28.7, 62],
            [27, 70],
            [22, 77],
            [15, 82],
            [8, 84],
            [0, 85],
        ]

        def _callback_11(_arg_12):
            [x, y] = unpack(_arg_12)
            return construct(THREE.Vector2, x, y)

        geo: const = construct(THREE.LatheGeometry, contour.map(_callback_11), 160)
        p: const = geo.attributes.position
        for i in range(0, p.count):
            f: const = 1 - 0.044 * Math.pow(Math.cos(Math.floor(i / contour.length) * Math.PI / 10), 6)
            p.setXYZ(i, p.getX(i) * f, p.getY(i), p.getZ(i) * f)
        geo.computeVertexNormals()
        v.add(
            mesh(
                geo,
                shade(
                    "#fff",
                    0.74,
                    {"map": cloth, "bumpMap": cloth, "bumpScale": 0.23, "side": THREE.DoubleSide},
                ),
            )
        )

        def _callback_13(c):
            c.fillStyle = "#481e09"
            c.fillRect(0, 0, 256, 128)
            for i in range(0, 16):
                for j in range(-1, 16):
                    x: const = j * 16 + i % 2 * 8
                    c.fillStyle = "#bd7535" if i % 2 else "#d39040"
                    c.fillRect(x, i * 8, 15, 7)
                    c.fillStyle = "#ffda8b"
                    c.fillRect(x, i * 8, 15, 2)

        wicker: const = mkTex(256, 128, _callback_13)
        cord: const = shade("#552d10")
        gold: const = shade("#de9342", 0.36, {"metalness": 0.42})
        at(
            v,
            mesh(
                construct(THREE.CylinderGeometry, 10, 8, 10, 12),
                shade("#fff", 0.75, {"map": wicker, "bumpMap": wicker, "bumpScale": 0.55}),
            ),
            0,
            5,
            0,
        )
        for [r, y] in [[10, 10], [8, 1], [7, 20], [7, 84]]:
            at(v, mesh(construct(THREE.TorusGeometry, r, 0.94, 8, 32).rotateX(1.57), cord), 0, y, 0)
        for i in range(0, 8):
            th: const = i * Math.PI / 4
            at(
                v,
                mesh(construct(THREE.CylinderGeometry, 0.39, 0.4, 12, 6), cord),
                7.5 * Math.cos(th),
                15,
                7.5 * Math.sin(th),
            )
        at(v, mesh(construct(THREE.CylinderGeometry, 4, 3, 3, 16), gold), 0, 14, 0)
        at(v, sph(2.2, construct(THREE.MeshBasicMaterial, {"color": 16767839}), 12), 0, 18, 0).scale.y = 1.8

    def gummy(g, w):

        def _callback_14(c):
            grad: const = c.createLinearGradient(0, 0, 512, 0)
            ["#a50727", "#ff2040", "#ff7715", "#ffd831", "#b7ef29", "#43cc4c"].forEach(
                lambda v, i: grad.addColorStop(i / 5, v)
            )
            c.fillStyle = grad
            c.fillRect(0, 0, 512, 128)
            for i in range(0, 4400):
                x: const = rnd() * 512
                y: const = rnd() * 128
                r: const = 0.3 + rnd() * 1.4
                disc(c, x, y, r, "#6b12092a")
                disc(c, x - 0.5, y - 0.6, r, "#ffffef88")

        rnd: const = mulberry(512)
        sugar: const = mkTex(512, 128, _callback_14)
        geo: const = construct(THREE.BufferGeometry)
        indices: const = []
        uv: const = []
        pos: const = []
        for i in range(0, 96 + 1):
            for j in range(0, 16 + 1):
                k: const = pos.length / 3
                pos.push(0, 0, 0)
                uv.push(0.005 + 0.99 * i / 96, j / 16)
                if i and j:
                    indices.push(k - 18, k - 1, k, k - 18, k, k - 17)
        geo.setIndex(indices)
        geo.setAttribute("position", construct(THREE.Float32BufferAttribute, pos, 3))
        geo.setAttribute("uv", construct(THREE.Float32BufferAttribute, uv, 2))
        m: const = mesh(
            geo,
            construct(
                THREE.MeshPhysicalMaterial,
                {
                    "map": sugar,
                    "bumpMap": sugar,
                    "bumpScale": 0.13,
                    "roughness": 0.3,
                    "clearcoat": 0.76,
                    "clearcoatRoughness": 0.21,
                    "emissive": 3475458,
                    "side": THREE.DoubleSide,
                },
            ),
        )
        m.frustumCulled = False
        g.add(m)
        return m

    def flexGummy(_arg_15, t):
        _fields_16: const = _arg_15
        w: const = _fields_16.w
        m: const = _fields_16.m
        e: const = wormExt(w, t)
        m.visible = e > 0
        if not m.visible:
            return
        r: const = w.r
        d: const = r + e * (w.len - r)
        p: const = m.geometry.attributes.position
        for i in range(0, 96 + 1):
            u: const = i / 96
            x: const = (d + r) * (1 - u)
            a: const = Math.max(0, 1 - (d + r) * u / r)
            radius: const = (
                r
                * (1 - 0.26 * u)
                * Math.sqrt(1 - a * a)
                * (1 - 0.14 * Math.pow(Math.sin((x - d) * 0.49), 6))
            )
            z: const = 3.8 * Math.sin(12 * u + t * 6) * Math.sin(Math.PI * u) * e
            y: const = r * 0.92 + 1.9 * Math.sin(13 * u - t * 5) * Math.sin(Math.PI * u)
            for j in range(0, 16 + 1):
                v: const = j * Math.PI / 8
                p.setXYZ(i * 17 + j, x, y + Math.cos(v) * radius, z + Math.sin(v) * radius)
        p.needsUpdate = True
        m.geometry.computeVertexNormals()
        m.geometry.computeBoundingSphere()
