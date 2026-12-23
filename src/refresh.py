"""Python source for the refresh browser module. Compile with build.py."""


def browser_module():

    def peppermint(radius, flavor):
        color: const = ["#ce0423", "#e56405", "#0c886f"][flavor % 3]

        def _callback_1(c, w, r):
            c.fillStyle = "#fffae6"
            c.fillRect(0, 0, w, w)
            c.translate(128, 128)
            for i in range(0, 10):
                c.rotate(Math.PI / 5)
                for [offset, width, k] in [[0, 0.285, color], [0.35, 0.048, color]]:
                    c.beginPath()
                    for j in range(0, 260 + 1):
                        d: const = Math.min(j, 260 - j)
                        a: const = offset + d * 0.0079 + (width if j > 130 else 0)
                        c.lineTo(d * Math.cos(a), d * Math.sin(a))
                    c.closePath()
                    c.fillStyle = k
                    c.fill()
            for i in range(0, 950):
                disc(c, r() * 256 - 128, r() * 256 - 128, r() * 1.7, "#ffffff44")
            edge: const = c.createRadialGradient(0, 0, 68, 0, 0, 128)
            ["#a54a0900", "#7827003a", "#fff7d9b3", "#793a0f66"].forEach(
                lambda v, i: edge.addColorStop([0, 0.51, 0.83, 1][i], v)
            )
            disc(c, 0, 0, 128, edge)
            c.lineCap = "round"
            for [rad, a, b, s] in [[98, 3.42, 4.5, 9], [105, 0.13, 0.84, 5], [83, 4.57, 4.86, 7]]:
                c.strokeStyle = "#ffffffcc"
                c.lineWidth = s
                c.beginPath()
                c.arc(0, 0, rad, a, b)
                c.stroke()

        enamel: const = surface("sweet" + color, _callback_1, 0.16, 0.16)
        geo: const = construct(THREE.SphereGeometry, radius, 40, 22)
        p: const = geo.attributes.position
        uv: const = geo.attributes.uv
        for j in range(0, p.count):
            y: const = p.getY(j) / radius
            p.setY(j, 3.5 * Math.sign(y) * Math.pow(Math.abs(y), 0.51))
            uv.setXY(j, 0.5 + 0.497 * p.getX(j) / radius, 0.5 - 0.497 * p.getZ(j) / radius)
        geo.computeVertexNormals()
        return mesh(geo, enamel)

    def drinkMap(cocoa):

        def _callback_2(c, w, r):
            g: const = c.createRadialGradient(112, 94, 1, 132, 128, 179)
            (["#be8255", "#965533", "#56220d"] if cocoa else ["#ffd242", "#ff9a05", "#dc5601"]).forEach(
                lambda v, i: g.addColorStop(i / 2, v)
            )
            c.fillStyle = g
            c.fillRect(0, 0, w, w)
            for j in range(0, 3100):
                x: const = r() * w
                y: const = r() * w
                if j < 550:
                    rad: const = 0.7 + Math.pow(r(), 4) * 5
                    a: const = r() * 6.283
                    d: const = 119 - r() ** 3 * 42
                    b: const = 128 + d * Math.cos(a)
                    e: const = 128 + d * Math.sin(a)
                    disc(c, b, e, rad + 1, "#ffd59e94" if cocoa else "#ffefb68f")
                    disc(c, b, e, rad, "#521f0e60")
                    disc(c, b - 0.24 * rad, e - 0.45 * rad, rad * 0.42, "#ffffe6cf")
                else:
                    c.fillStyle = "#ffdfa327" if cocoa else "#ffec915e"
                    c.beginPath()
                    c.ellipse(x, y, 1, 1 if cocoa else 3.5, x + y, 0, 7)
                    c.fill()
            for i in range(0, 24):
                x: const = r() * 240
                y: const = r() * 240
                c.strokeStyle = "#ffffeb63"
                c.lineWidth = 0.5 + r() * 2
                c.beginPath()
                c.ellipse(x, y, 8 + r() * 20, 3 + r() * 6, -0.36, 3.2, 5.7)
                c.stroke()

        return surface("darkMilk" if cocoa else "citrus", _callback_2, 0.19, 0.22)

    def citrusWheel():
        g: const = construct(THREE.Group)
        skin: const = shade("#f68703", 0.48)
        at(g, mesh(construct(THREE.CylinderGeometry, 18, 18, 4, 52), skin), 0, 0, 0)

        def _callback_3(c, w, r):
            disc(c, 128, 128, 190, "#ff8003")
            disc(c, 128, 128, 118, "#fff1b2")
            c.translate(128, 128)
            for j in range(0, 10):
                c.rotate(Math.PI / 5)
                c.fillStyle = "#ff9808" if j % 2 else "#ffb20f"
                c.beginPath()
                c.moveTo(8, 3)
                c.arc(0, 0, 108, 0.023, 0.6)
                c.closePath()
                c.fill()
                for n in range(0, 148):
                    a: const = 0.042 + r() * 0.53
                    d: const = 16 + r() * 84
                    c.fillStyle = "#ffef987e" if n % 3 else "#ff741461"
                    c.beginPath()
                    c.ellipse(Math.cos(a) * d, Math.sin(a) * d, 2 + r() * 7, 1.5, a, 0, 7)
                    c.fill()

        m: const = surface("orangeWheel", _callback_3, 0.28, 0.46)
        for s in [-1, 1]:
            at(g, mesh(construct(THREE.CircleGeometry, 18, 48).rotateX(-s * Math.PI / 2), m), 0, s * 2.1, 0)
        return g

    def tumbler(cocoa):
        g: const = construct(THREE.Group)
        liquid: const = drinkMap(cocoa)
        height: const = 55 if cocoa else 49
        clear: const = construct(
            THREE.MeshPhysicalMaterial,
            {
                "color": 15005951,
                "transparent": True,
                "opacity": 0.15,
                "roughness": 0.08,
                "clearcoat": 1,
                "side": THREE.DoubleSide,
                "depthWrite": False,
            },
        )
        rim: const = shade("#edfaff", 0.1, {"transparent": True, "opacity": 0.66, "metalness": 0.21})
        contour: const = [
            [0, 0],
            [20, 0],
            [22, 2],
            [27, 61],
            [26.8, 63],
            [25, 63],
            [24.7, 61],
            [20, 6],
            [0, 6],
        ]
        glass: const = at(
            g,
            mesh(
                construct(THREE.LatheGeometry, contour.map(lambda p: construct(THREE.Vector2, *p)), 60),
                clear,
            ),
            0,
            0,
            0,
        )
        glass.castShadow = False

        def _callback_4(c, w, r):
            grad: const = c.createLinearGradient(0, 0, 0, w)
            (
                ["#edb68a", "#995631", "#632d1a", "#a86333"]
                if cocoa
                else ["#ffe465", "#ffb300", "#f87901", "#ffd025"]
            ).forEach(lambda v, i: grad.addColorStop([0, 0.11, 0.9, 1][i], v))
            c.fillStyle = grad
            c.fillRect(0, 0, w, w)
            for i in range(0, 1800):
                disc(c, r() * 256, r() * 256, r() * 1.5, "#ffffba36")
            for x in range(0, w, 32):
                a: const = c.createLinearGradient(x, 0, x + 32, 0)
                ["#43180544", "#ffffff60", "#ffffff12", "#22100055"].forEach(
                    lambda v, i: a.addColorStop([0, 0.19, 0.29, 1][i], v)
                )
                c.fillStyle = a
                c.fillRect(x, 0, 32, w)

        side: const = surface("cocoaSide" if cocoa else "juiceSide", _callback_4, 0.21, 0.12)
        side.map.repeat.x = 2
        at(
            g,
            mesh(construct(THREE.CylinderGeometry, 24.5, 20, height - 5, 48), [side, liquid, side]),
            0,
            (height + 5) / 2,
            0,
        )
        for [y, r] in [[2, 21], [6, 21], [62, 26]]:
            at(g, mesh(construct(THREE.TorusGeometry, r, 1.25, 8, 52).rotateX(1.57), rim), 0, y, 0)
        rnd: const = mulberry(456)
        beads: const = construct(
            THREE.InstancedMesh,
            construct(THREE.SphereGeometry, 1, 8, 6),
            shade("#fff", 0.14, {"transparent": True, "opacity": 0.46}),
            65,
        )
        for j in range(0, 65):
            a: const = rnd() * 6.28
            y: const = 6 + rnd() * 45
            d: const = 22 + y * 0.085
            s: const = 0.27 + rnd() * 0.8
            beads.setMatrixAt(
                j,
                construct(THREE.Matrix4)
                .makeScale(s, 1.4 * s, s)
                .setPosition(d * Math.sin(a), y, d * Math.cos(a)),
            )
        g.add(beads)
        if not cocoa:
            orange: const = at(g, citrusWheel(), 20, 59, 5)
            orange.rotation.set(0.91, 0.34, 0.4)
            for [x, z] in [[-9, 8], [-3, -10], [9, 1]]:
                ice: const = at(
                    g,
                    mesh(
                        construct(THREE.DodecahedronGeometry, 9, 0),
                        shade("#fffcdf", 0.12, {"transparent": True, "opacity": 0.56}),
                    ),
                    x,
                    50,
                    z,
                )
                ice.rotation.set(x, z, 0.1)
        else:
            rod: const = at(g, construct(THREE.Group), -11, 54, -6)
            rod.rotation.z = 0.35
            for i in range(0, 7):
                at(
                    rod,
                    mesh(
                        construct(THREE.CylinderGeometry, 2.45, 2.45, 5, 16, 1, True),
                        shade("#d12922" if i % 2 else "#fff6df"),
                    ),
                    0,
                    i * 5,
                    0,
                )
            at(
                rod,
                mesh(construct(THREE.CircleGeometry, 2.45, 18).rotateX(-1.57), shade("#50140a")),
                0,
                32.4,
                0,
            )
            for i in range(0, 3):
                at(
                    g, boxM(11, 4, 10, shade("#4d2215", 0.36)), i * 10 - 12, 2, 30 + i % 2 * 8
                ).rotation.y = i * 0.35
        return g

    def nylonFlag(n):

        def _callback_5(c, w, h):
            c.fillStyle = "#d80c2d"
            c.fillRect(0, 0, w, h)
            c.fillStyle = "#fff4d9"
            c.fillRect(0, 0, 22, h)
            c.font = "900 186px sans-serif"
            c.textAlign = "center"
            c.fillText(String(n), 201, 184, 295)
            c.strokeStyle = "#ffc3a4"
            c.setLineDash([5, 4])
            c.lineWidth = 2
            c.strokeRect(29, 9, w - 39, h - 18)
            for i in range(0, w, 3):
                c.fillStyle = "#24040a1c"
                c.fillRect(i, 0, 1, h)
                c.fillStyle = "#fff5de26"
                c.fillRect(0, i, w, 1)

        map: const = mkTex(384, 240, _callback_5)
        m: const = mesh(
            construct(THREE.PlaneGeometry, 38, 24, 25, 10),
            shade(
                "#fff",
                0.74,
                {
                    "map": map,
                    "bumpMap": map,
                    "bumpScale": 0.14,
                    "side": THREE.DoubleSide,
                    "emissive": 3212036,
                },
            ),
        )
        return m

    def breeze(flag, t):
        p: const = flag.geometry.attributes.position
        u: const = flag.geometry.attributes.uv
        for i in range(0, p.count):
            s: const = u.getX(i)
            v: const = u.getY(i)
            a: const = s * 7.5 - t * 3.6 + v * 0.6
            p.setXYZ(
                i,
                s * 36 - 0.85 * s * Math.cos(a),
                (v - 0.5) * 24 + s * (1.4 * Math.sin(a) - 2.6),
                s * (-6 * (v - 0.5) + 4.2 * Math.sin(a) + 1.4 * Math.sin(2 * a + v)),
            )
        p.needsUpdate = True
        flag.geometry.computeVertexNormals()
