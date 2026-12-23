"""Python source for the den browser module. Compile with build.py."""


def browser_module():

    def rockFinish(rnd):

        def _callback_1(c, w, h):
            c.fillStyle = "#93674c"
            c.fillRect(0, 0, w, h)
            for j in range(0, 5):
                for i in range(0, 90 * (1 << j)):
                    r: const = 43 / (1 << j)
                    c.beginPath()
                    c.ellipse(rnd() * w, rnd() * h, r * rnd(), r * 0.45, 0.3, 0, 7)
                    c.fillStyle = ["#52312148", "#fdd69a4a", "#36212047", "#f0c49a55"][i % 4]
                    c.fill()
            speckle(c, w, h, 9200, ["#26191969", "#fdd7bc86"], 2)

        tex: const = mkTex(256, 256, _callback_1)
        return shade("#fff", 0.94, {"map": tex, "bumpMap": tex, "bumpScale": 1.5})

    def boulder(g, mat, x, y, z, w, h, d, rnd):
        geo: const = construct(THREE.IcosahedronGeometry, 1, 2)
        v: const = geo.attributes.position
        seed: const = rnd() * 7
        for j in range(0, v.count):
            a: const = v.getX(j)
            b: const = v.getY(j)
            c: const = v.getZ(j)
            r: const = 1 + 0.075 * Math.sin(a * 9 + b * 5 + c * 7 + seed) + 0.045 * Math.sin(c * 17 - b * 8)
            v.setXYZ(j, a * r, b * r, c * r)
        geo.computeVertexNormals()
        obj: const = at(g, mesh(geo, mat), x, y, z)
        obj.scale.set(w, h, d)
        return obj

    def buildDen(bb):
        g: const = at(holeGroup, construct(THREE.Group), bb.mx, 0, bb.my)
        g.rotation.y = -Math.atan2(bb.ny, bb.nx)
        rnd: const = mulberry(bb.mx * 19 + bb.my)
        rock: const = rockFinish(rnd)
        dark: const = shade("#130e10")

        def _callback_2(c, w, h):
            c.fillStyle = "#f0b151"
            c.fillRect(0, 0, w, h)
            for i in range(0, 13500):
                x: const = rnd() * w
                y: const = rnd() * h
                c.beginPath()
                c.moveTo(x, y)
                c.lineTo(x + 2 + rnd() * 3, y + 3 + rnd() * 8)
                c.strokeStyle = ["#fff4b999", "#b15c1f65", "#fed381c0", "#9e4b0d55"][i % 4]
                c.lineWidth = 0.7 + rnd() * 1.4
                c.stroke()

        fuzz: const = mkTex(256, 256, _callback_2)
        fur: const = shade("#fff8d9", 0.91, {"map": fuzz, "bumpMap": fuzz, "bumpScale": 0.46})

        def _callback_3(parent, mat, x, y, z, a, b, c):
            m: const = at(parent, sph(1, mat, 22), x, y, z)
            m.scale.set(a, b, c)
            return m

        lump: const = _callback_3
        shell: const = construct(THREE.Group)
        g.add(shell)
        k: const = 1 if bb.flavor else 0.76
        shell.scale.set(1, 1, k)
        boulder(shell, rock, -31, 6, 0, 28, 30, 51, rnd)
        for s in [-1, 1]:
            boulder(shell, rock, -15, 7, s * 37, 20, 20, 15, rnd)
            boulder(shell, rock, -18, 7, s * 49, 14, 11, 11, rnd)
        lump(shell, dark, -6, 0, 0, 8, 26, 32)
        boulder(shell, rock, -17, 27, 0, 20, 13, 42, rnd)
        lights: const = construct(THREE.MeshBasicMaterial, {"color": 16766316})
        eyes: const = [-1, 1].map(lambda s: lump(shell, lights, 1.5, 11, s * 8, 2.2, 2.7, 2.6))

        def _callback_4(c):
            rrect(c, 6, 6, 500, 178, 62)
            c.fillStyle = "#39190b"
            c.fill()
            c.lineWidth = 10
            c.strokeStyle = "#e8ad4e"
            c.stroke()
            c.textAlign = "center"
            c.font = "italic 900 70px sans-serif"
            c.fillStyle = "#ffecd1"
            c.fillText("Cub Club", 256, 77, 450)
            c.font = "900 70px sans-serif"
            c.fillStyle = "#ffcc39"
            c.fillText(bb.flavor or "HONEY", 256, 153, 450)

        sign: const = mkTex(512, 192, _callback_4)
        badge: const = at(
            shell,
            mesh(
                construct(THREE.PlaneGeometry, 81, 31).rotateX(-Math.PI / 2),
                construct(THREE.MeshBasicMaterial, {"map": sign, "transparent": True, "depthWrite": False}),
            ),
            -26,
            43,
            0,
        )
        badge.rotation.y = -g.rotation.y + (-0.16 if bb.nx else 0.1)
        badge.rotation.x = 0.21
        arm: const = at(g, construct(THREE.Group), 0, 11, 0)
        shaft: const = at(
            arm,
            mesh(
                construct(THREE.CylinderGeometry, 12, 13, 1, 22).rotateZ(-Math.PI / 2).translate(0.5, 0, 0),
                fur,
            ),
            0,
            0,
            0,
        )
        shaft.scale.y = 0.77
        paw: const = at(arm, construct(THREE.Group), 0, 0, 0)
        lump(paw, fur, -4, 1, 0, 17, 12, 20)
        digits: const = []
        for j in range(-1, 1 + 1):
            digit: const = at(paw, construct(THREE.Group), 9 if j == 0 else 6, 0, j * 12.8)
            lump(digit, fur, 1, 0, 0, 11, 11, 7.9)
            digits.push(digit)
        hairs: const = construct(
            THREE.InstancedMesh, construct(THREE.ConeGeometry, 0.47, 3.3, 3), shade("#ffda8b"), 400
        )
        o: const = construct(THREE.Object3D)
        for j in range(0, 400):
            th: const = rnd() * 6.283
            v: const = rnd()
            s: const = Math.sqrt(1 - v * v)
            o.position.set(-4 + 17 * s * Math.cos(th), 1 + 12 * v, 20 * s * Math.sin(th))
            o.rotation.set(Math.sin(th) * 0.45, 0, 0.2 - 0.8 * Math.cos(th))
            o.updateMatrix()
            hairs.setMatrixAt(j, o.matrix)
        paw.add(hairs)
        g.updateMatrixWorld(True)
        regFade(shell)
        bears3.push(
            {
                "g": g,
                "bb": bb,
                "arm": arm,
                "shaft": shaft,
                "paw": paw,
                "digits": digits,
                "eyes": eyes,
                "lights": lights,
                "badge": badge,
            }
        )

    def animateDen(bq, i, t, grab):
        _fields_5: const = bq
        bb: const = _fields_5.bb
        arm: const = _fields_5.arm
        shaft: const = _fields_5.shaft
        paw: const = _fields_5.paw
        digits: const = _fields_5.digits
        eyes: const = _fields_5.eyes
        badge: const = _fields_5.badge
        held: const = grab and grab.i == i
        d: let = -25
        a: let = 0
        y: let = 11
        claw: let = 0
        if held:
            u: const = grab.t / grab.d
            close: const = 1 - (1 - Math.min(1, u / 0.18)) ** 3
            back: const = easeBear((u - 0.24) / 0.36)
            d = -25 + (grab.dist + 25) * close * (1 - back)
            a = grab.phi
            claw = easeBear((u - 0.14) / 0.1)
            y = 11 + Math.sin(back * Math.PI) * 7
        arm.visible = d > -21
        arm.rotation.y = -a
        arm.position.y = y
        shaft.scale.x = Math.max(0.1, d)
        paw.position.x = d
        paw.rotation.z = -0.25 * claw
        digits.forEach(lambda m: assign(m.rotation.z, -claw * 0.92))
        flash: const = not not held
        for eye in eyes:
            eye.material.color.setHex(16740352 if flash else 16766316)
        for eye in eyes:
            eye.scale.y = 4.6 if flash else 0.35 if Math.sin(t * 3 + bb.ph) > 0.965 else 2.65
        badge.scale.setScalar(1.08 + 0.07 * Math.sin(t * 22) if flash else 1)

    def honeyBanks(h, rnd):
        stone: const = rockFinish(rnd)
        leaf: const = shade("#316428")
        cookie: const = shade("#f1af50")
        brown: const = shade("#693219")
        icing: const = shade("#ffda88")

        def _callback_6(c, w, H):
            c.fillStyle = "#315124"
            c.fillRect(0, 0, w, H)
            speckle(c, w, H, 23000, ["#19371c", "#738932", "#25471d", "#4c742e"], 2)

        grass: const = mkTex(256, 256, _callback_6)
        MT.dirtT.map = grass
        MT.dirtT.needsUpdate = True

        def _callback_7(c, w, H):
            c.fillStyle = "#114573"
            c.fillRect(0, 0, w, H)
            for i in range(0, 130):
                x: let = rnd() * w
                y: let = rnd() * H
                c.strokeStyle = "#8ee4ff38"
                c.lineWidth = rnd() * 3
                c.beginPath()
                c.moveTo(x, y)
                c.quadraticCurveTo(x + 14, y - 5, x + 28, y)
                c.stroke()

        lake: const = mkTex(256, 256, _callback_7, 3, 4)
        at(
            holeGroup,
            construct(
                THREE.Mesh,
                construct(THREE.PlaneGeometry, 1200, 168).rotateX(-Math.PI / 2),
                shade("#fff", 0.25, {"map": lake}),
            ),
            216,
            -0.19,
            414,
        )
        objects: const = construct(THREE.Group)
        holeGroup.add(objects)
        for [x, z] in [
            [203, 185],
            [75, 184],
            [327, 203],
            [190, 356],
            [251, 395],
            [218, 405],
            [373, 315],
            [39, 270],
            [37, 529],
            [251, 544],
            [405, 450],
        ]:
            for i in range(0, 5):
                boulder(
                    objects,
                    stone,
                    x + rnd() * 34 - 17,
                    3,
                    z + rnd() * 31 - 16,
                    12 + rnd() * 12,
                    8 + rnd() * 14,
                    12 + rnd() * 9,
                    rnd,
                )
        for i in range(0, 130):
            x: let = rnd() * 470
            z: let = -40 + rnd() * 820
            if ((x > 44 and x < 388) and z > 166) and z < 589 or Math.abs(z - 414) < 77:
                continue
            boulder(objects, leaf, x, 4, z, 10 + rnd() * 20, 9 + rnd() * 14, 16 + rnd() * 13, rnd)
        for [x, z, angle, choc] in [
            [65, 172, -0.35, 0],
            [346, 173, 0.36, 1],
            [239, 372, -0.24, 0],
            [396, 446, 0.2, 1],
            [220, 548, 0.26, 0],
        ]:
            g: const = at(objects, construct(THREE.Group), x, 30, z)
            g.rotation.y = angle
            teddyBiscuit(g, choc)
        for [x, z] in [[201, 393], [209, 399], [211, 408]]:
            at(
                objects,
                mesh(construct(THREE.CylinderGeometry, 3.4, 3.4, 53, 12).rotateZ(1.57), shade("#b96227")),
                x,
                25,
                z,
            ).rotation.y = -0.5
        for i in range(0, 4):
            at(objects, boxM(14, 12, 17, brown), 302 + i * 13, 25, 184 + i % 2 * 5).rotation.y = 0.3 * i
        jar: const = at(objects, construct(THREE.Group), 178, 0, 177)
        at(jar, mesh(construct(THREE.CylinderGeometry, 13, 17, 31, 24), shade("#e6800e", 0.23)), 0, 27, 0)
        at(jar, mesh(construct(THREE.CylinderGeometry, 15, 15, 6, 24), shade("#ffd348")), 0, 45, 0)
        at(
            jar, mesh(construct(THREE.CylinderGeometry, 1.8, 2, 40, 10), cookie), 6, 51, 0
        ).rotation.z = -0.41
        for i in range(0, 4):
            at(
                jar,
                mesh(construct(THREE.CylinderGeometry, 6, 6, 2.7, 14), cookie),
                11 + i * 1.4,
                63 + 3 * i,
                0,
            ).rotation.z = -0.41
        regFade(objects, True)
