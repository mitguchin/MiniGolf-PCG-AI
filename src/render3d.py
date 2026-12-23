"""Python source for the render3d browser module. Compile with build.py."""


def browser_module():
    renderer: let
    scene: let
    camera: let
    stageEl: let
    holeGroup: let = None
    ballMesh: let
    putter: let
    aimGrp: let
    aimBar: let
    aimCone: let
    dotPts: let
    sun: let
    movingSun: let
    cupFlag: let = None
    curH: let = None
    zoomT: let = 1
    zoomC: let = 1
    camT: let = {"x": 0, "z": 0}
    fitD: let = 700
    ctr: let = {"x": W / 2, "z": H / 2}
    bbox: let = {"x0": 0, "x1": W, "z0": 0, "z1": H}
    EL: const = 51 * Math.PI / 180
    T: const = {}
    MT: const = {}
    ZMIN: let = 0.8
    ZMAX: let = 3.6
    camLocked: let = True
    camFree: let = {"x": W / 2, "z": H / 2}
    PIPECOL: const = ["#2fbf71", "#ff5fa2", "#ffb627", "#7a5cff"]
    toast3: let = []
    candy3: let = []
    splashes: let = []
    seaTex: let = None
    riverTex: let = []
    bears3: let = []
    worms3: let = []
    bump3: let = []
    scut: let = None
    cookies3: let = []
    jaw3: let = None
    mills3: let = []
    boostTex: let = []
    waterTex: let = []
    fades: let = []
    gates3: let = []
    spin3: let = []
    slopeTex: let = []
    pipeCurves: let = []
    hemi: let = None
    tblMesh: let = None

    def mkTex(w, h, fn, rx, ry):
        c: const = document.createElement("canvas")
        c.width = w
        c.height = h
        fn(c.getContext("2d"), w, h)
        t: const = construct(THREE.CanvasTexture, c)
        t.encoding = THREE.sRGBEncoding
        t.wrapS = assign(t.wrapT, THREE.RepeatWrapping)
        if rx:
            t.repeat.set(rx, ry or rx)
        t.anisotropy = 4
        return t

    def speckle(g, w, h, n, cols, s):
        for i in range(0, n):
            g.fillStyle = cols[i % cols.length]
            g.fillRect(Math.random() * w, Math.random() * h, s or 2, s or 2)

    def rrect(g, x, y, w, h, r):
        g.beginPath()
        g.moveTo(x + r, y)
        g.arcTo(x + w, y, x + w, y + h, r)
        g.arcTo(x + w, y + h, x, y + h, r)
        g.arcTo(x, y + h, x, y, r)
        g.arcTo(x, y, x + w, y, r)
        g.closePath()

    def crackerArt(g, x, y, s):
        g.fillStyle = "#e9962a"
        rrect(g, x, y, s, s, s * 0.12)
        g.fill()
        g.strokeStyle = "#c9761a"
        g.lineWidth = s * 0.05
        g.stroke()
        g.fillStyle = "#b8640f"
        for i in range(0, 3):
            for j in range(0, 3):
                g.beginPath()
                g.arc(x + s * (0.25 + i * 0.25), y + s * (0.25 + j * 0.25), s * 0.035, 0, 6.3)
                g.fill()

    def initTex():

        def _callback_1(g, w, h):
            g.fillStyle = "#f6f6f3"
            g.fillRect(0, 0, w, h)
            speckle(g, w, h, 500, ["rgba(0,0,0,.05)", "rgba(0,0,0,.03)"], 2)
            g.strokeStyle = "#a9afb8"
            g.lineWidth = 10
            g.strokeRect(0, 0, w, h)
            g.strokeStyle = "rgba(255,255,255,.7)"
            g.lineWidth = 3
            g.strokeRect(6, 6, w - 12, h - 12)

        T.tile = mkTex(256, 256, _callback_1, 6000 / 170, 6000 / 170)

        def _callback_2(g, w, h):
            g.fillStyle = "#d8a866"
            g.fillRect(0, 0, w, h)
            for i in range(0, 50):
                g.strokeStyle = ["#c08e4e", "#e6bb7c", "#c9975a"][i % 3]
                g.globalAlpha = 0.5
                g.lineWidth = 1 + Math.random() * 2.5
                g.beginPath()
                y: const = Math.random() * h
                g.moveTo(0, y)
                for x in range(0, w + 1, 16):
                    g.lineTo(x, y + Math.sin(x * 0.035 + i) * 3)
                g.stroke()
            g.globalAlpha = 1
            speckle(g, w, h, 60, ["rgba(90,50,10,.15)"], 3)

        T.wood = mkTex(256, 256, _callback_2)

        def _callback_3(g, w, h):
            g.fillStyle = "#fff"
            g.fillRect(0, 0, w, h)
            g.fillStyle = "rgba(214,52,52,.5)"
            g.fillRect(0, 0, w / 2, h)
            g.fillRect(0, 0, w, h / 2)

        T.cloth = mkTex(128, 128, _callback_3)

        def _callback_4(g, w, h):
            g.fillStyle = "#e3cf9d"
            g.fillRect(0, 0, w, h)
            g.lineWidth = 5
            for i in range(0, w, 16):
                g.strokeStyle = "#cdb57c" if i / 16 % 2 else "#efdfb5"
                g.beginPath()
                g.moveTo(i, 0)
                g.lineTo(i, h)
                g.stroke()
            g.globalAlpha = 0.35
            for j in range(0, h, 8):
                g.strokeStyle = "#b89c5e"
                g.lineWidth = 1
                g.beginPath()
                g.moveTo(0, j)
                g.lineTo(w, j)
                g.stroke()
            g.globalAlpha = 1

        T.mat = mkTex(128, 128, _callback_4)

        def _callback_5(g, w, h):
            g.fillStyle = "#f3c433"
            g.fillRect(0, 0, w, h)
            for i in range(0, 9):
                x: const = Math.random() * w
                y: const = Math.random() * h
                r: const = 5 + Math.random() * 10
                g.fillStyle = "#d6a118"
                g.beginPath()
                g.ellipse(x, y, r, r * 0.8, 0, 0, 6.3)
                g.fill()
                g.fillStyle = "#b88410"
                g.beginPath()
                g.ellipse(x + 1, y + 1, r * 0.6, r * 0.5, 0, 0, 6.3)
                g.fill()

        T.cheese = mkTex(128, 128, _callback_5)

        def _callback_6(g, w, h):
            g.fillStyle = "#b3202b"
            g.fillRect(0, 0, w, h)
            speckle(g, w, h, 80, ["#c9323d", "#9c1822"], 3)

        T.wax = mkTex(64, 64, _callback_6)

        def _callback_7(g, w, h):
            g.fillStyle = "#d98614"
            g.fillRect(0, 0, w, h)
            crackerArt(g, 2, 2, w - 4)

        T.cracker = mkTex(128, 128, _callback_7)

        def _callback_8(g, w, h):
            g.fillStyle = "#d98a1f"
            g.fillRect(0, 0, w, h)
            speckle(g, w, h, 30, ["#b8640f", "#f0a53a"], 2)

        T.crackerSide = mkTex(32, 32, _callback_8)

        def _callback_9(g, w, h):
            g.fillStyle = "#ead39b"
            g.fillRect(0, 0, w, h)
            speckle(g, w, h, 260, ["#c9ac68", "#f2a62f", "#fff1c9", "#b39151"], 3)

        T.crumb = mkTex(128, 128, _callback_9, 1, 1)

        def _callback_10(g, w, h):
            g.fillStyle = "#bc7a34"
            g.fillRect(0, 0, w, h)
            speckle(g, w, h, 300, ["#8f5522", "#d49a52", "#a8651f", "#e3b06a"], 3)

        T.bread = mkTex(128, 128, _callback_10)

        def _callback_11(g, w, h):
            g.fillStyle = "#d2a76e"
            g.fillRect(0, 0, w, h)
            for y in range(0, h, 32):
                g.fillStyle = "#a87c45"
                g.fillRect(0, y + 28, w, 4)
                g.strokeStyle = "rgba(120,80,40,.35)"
                for k in range(0, 5):
                    g.beginPath()
                    yy: const = y + 4 + Math.random() * 22
                    g.moveTo(0, yy)
                    g.lineTo(w, yy + Math.random() * 4 - 2)
                    g.stroke()
            g.fillStyle = "#8a5f2e"
            g.fillRect(0, 0, w, 6)
            g.fillRect(0, h - 6, w, 6)

        T.crate = mkTex(128, 128, _callback_11)

        def _callback_12(g, w, h):
            g.fillStyle = "#55311c"
            g.fillRect(0, 0, w, h)
            g.strokeStyle = "#3b2112"
            g.lineWidth = 4
            g.strokeRect(2, 2, w - 4, h - 4)
            g.strokeStyle = "#70432a"
            g.lineWidth = 2
            g.strokeRect(10, 10, w - 20, h - 20)

        T.choco = mkTex(128, 128, _callback_12, 1, 3)

        def _callback_13(g, w, h):
            g.fillStyle = "#c8202b"
            g.fillRect(0, 0, w, h)
            g.fillStyle = "#f2d14a"
            g.fillRect(0, h * 0.38, w, h * 0.24)
            g.fillStyle = "#fff"
            g.font = "bold 40px sans-serif"
            g.textAlign = "center"
            g.textBaseline = "middle"
            g.fillText("CHOCO", w / 2, h / 2 + 2)

        T.wrap = mkTex(256, 128, _callback_13)

        def _callback_14(g, w, h):
            g.fillStyle = "#fbe58f"
            g.fillRect(0, 0, w, h)
            speckle(g, w, h, 60, ["#f6d96a", "#fff0b0"], 2)

        T.butter = mkTex(64, 64, _callback_14)

        def _callback_15(g, w, h):
            g.clearRect(0, 0, w, h)
            g.fillStyle = "#f39a1c"
            rrect(g, 3, 3, w - 6, h - 6, 26)
            g.fill()
            g.strokeStyle = "rgba(255,230,170,.7)"
            g.lineWidth = 2
            for y in range(22, h - 16, 18):
                g.beginPath()
                for x in range(12, w - 12 + 1, 4):
                    g.lineTo(x, y + Math.sin(x / w * 12.5) * 3)
                g.stroke()

        T.juice = mkTex(128, 128, _callback_15)

        def _callback_16(g, w, h):
            g.fillStyle = "#262626"
            g.fillRect(0, 0, w, h)
            g.strokeStyle = "#ffd21f"
            g.lineWidth = 7
            g.lineCap = "round"
            g.lineJoin = "round"
            g.beginPath()
            g.moveTo(14, 12)
            g.lineTo(34, 32)
            g.lineTo(14, 52)
            g.stroke()
            g.beginPath()
            g.moveTo(38, 12)
            g.lineTo(58, 32)
            g.lineTo(38, 52)
            g.stroke()

        T.arrow = mkTex(64, 64, _callback_16, 1, 1)

        def _callback_17(g, w, h):
            g.clearRect(0, 0, w, h)
            g.translate(w / 2, h / 2)
            g.beginPath()
            for i in range(0, 32):
                a: const = i / 32 * 6.283
                r: const = 78 if i % 2 else 124
                g.lineTo(Math.cos(a) * r, Math.sin(a) * r)
            g.closePath()
            g.fillStyle = "#f39a1c"
            g.fill()
            g.beginPath()
            for i in range(0, 32):
                a: const = i / 32 * 6.283 + 0.1
                r: const = 62 if i % 2 else 96
                g.lineTo(Math.cos(a) * r, Math.sin(a) * r)
            g.closePath()
            g.fillStyle = "#ffd23a"
            g.fill()

        T.star = mkTex(256, 256, _callback_17)

        def _callback_18(g, w, h):
            g.fillStyle = "#fff"
            g.fillRect(0, 0, w, h)
            g.fillStyle = "#2d6fd1"
            g.fillRect(0, h * 0.55, w, h * 0.45)
            g.fillStyle = "#2d6fd1"
            g.font = "bold 34px sans-serif"
            g.textAlign = "center"
            g.fillText("MILK", w / 2, h * 0.42)
            g.fillStyle = "#fff"
            g.beginPath()
            g.arc(w / 2, h * 0.78, 22, 0, 6.3)
            g.fill()

        T.carton = mkTex(128, 256, _callback_18)

        def _callback_19(g, w, h):
            g.fillStyle = "#d42a2a"
            g.fillRect(0, 0, w, h)
            g.strokeStyle = "#fff"
            g.lineWidth = 6
            g.beginPath()
            for x in range(0, w + 1, 4):
                g.lineTo(x, h / 2 + Math.sin(x / w * 12.57) * 8)
            g.stroke()

        T.can = mkTex(128, 64, _callback_19)
        BOX: const = [
            ["#1f5fbf", "CRACKERS"],
            ["#c8202b", "COOKIES"],
            ["#2d8a3e", "WAFERS"],
            ["#7a3fb0", "BISCUITS"],
        ]

        def _callback_20(_arg_21, i):
            [col, txt] = unpack(_arg_21)

            def _callback_22(g, w, h):
                g.fillStyle = col
                g.fillRect(0, 0, w, h)
                g.fillStyle = "rgba(255,255,255,.9)"
                g.fillRect(0, h * 0.06, w, h * 0.2)
                g.fillStyle = col
                g.font = "bold 44px sans-serif"
                g.textAlign = "center"
                g.textBaseline = "middle"
                g.fillText(txt, w / 2, h * 0.16)
                crackerArt(g, w * 0.18, h * 0.36, w * 0.64)
                g.fillStyle = "rgba(255,255,255,.85)"
                g.font = "bold 22px sans-serif"
                g.fillText("MINI MINI", w / 2, h * 0.92)

            T["box" + i] = mkTex(256, 384, _callback_22)
            MT["boxl" + i] = construct(THREE.MeshStandardMaterial, {"map": T["box" + i], "roughness": 0.55})
            MT["boxc" + i] = construct(THREE.MeshStandardMaterial, {"color": col, "roughness": 0.55})

        BOX.forEach(_callback_20)

        def _callback_23(g, w, h):
            g.fillStyle = "#fbe7ee"
            g.fillRect(0, 0, w, h)
            speckle(g, w, h, 400, ["rgba(180,90,120,.06)"], 2)
            g.strokeStyle = "#e7b9c9"
            g.lineWidth = 10
            g.strokeRect(0, 0, w, h)
            g.strokeStyle = "rgba(255,255,255,.8)"
            g.lineWidth = 3
            g.strokeRect(6, 6, w - 12, h - 12)

        T.pink = mkTex(256, 256, _callback_23, 6000 / 170, 6000 / 170)

        def _callback_24(g, w, h):
            g.fillStyle = "#5b3a22"
            g.fillRect(0, 0, w, h)
            for i in range(0, 60):
                g.strokeStyle = ["#4a2e1a", "#6c4529", "#3f2615"][i % 3]
                g.globalAlpha = 0.6
                g.lineWidth = 1 + Math.random() * 3
                g.beginPath()
                y: const = Math.random() * h
                g.moveTo(0, y)
                for x in range(0, w + 1, 16):
                    g.lineTo(x, y + Math.sin(x * 0.03 + i) * 4)
                g.stroke()
            g.globalAlpha = 1
            g.fillStyle = "#2e1b0e"
            g.fillRect(0, 0, w, 3)

        T.walnut = mkTex(256, 256, _callback_24, 6000 / 220, 6000 / 220)

        def _callback_25(g, w, h):
            g.fillStyle = "#fff"
            g.fillRect(0, 0, w, h)
            g.fillStyle = "rgba(236,120,160,.45)"
            g.fillRect(0, 0, w / 2, h)
            g.fillRect(0, 0, w, h / 2)

        T.pinkcloth = mkTex(128, 128, _callback_25)

        def _callback_26(g, w, h):
            g.fillStyle = "#fff"
            g.fillRect(0, 0, w, h)
            g.fillStyle = "#e33b4b"
            for x in range(-h, w, 32):
                g.beginPath()
                g.moveTo(x, h)
                g.lineTo(x + 16, h)
                g.lineTo(x + 16 + h, 0)
                g.lineTo(x + h, 0)
                g.closePath()
                g.fill()

        T.straw = mkTex(128, 32, _callback_26, 6, 1)

        def _callback_27(g, w, h):
            gr: const = g.createLinearGradient(0, 0, w, 0)
            gr.addColorStop(0, "#c9ced6")
            gr.addColorStop(1, "#eef1f5")
            g.fillStyle = gr
            g.fillRect(0, 0, w, h)
            g.strokeStyle = "rgba(60,70,90,.55)"
            g.lineWidth = 8
            g.lineCap = "round"
            for y in [32, 96]:
                g.beginPath()
                g.moveTo(40, y - 18)
                g.lineTo(78, y)
                g.lineTo(40, y + 18)
                g.stroke()

        T.tray = mkTex(128, 128, _callback_27, 1, 1)

        def _callback_28(g, w, h):
            g.translate(w / 2, h / 2)
            for i in range(0, 12):
                g.fillStyle = "#ffd6e4" if i % 2 else "#fff4f8"
                g.beginPath()
                g.moveTo(0, 0)
                g.arc(0, 0, 128, i / 12 * 6.283, (i + 1) / 12 * 6.283)
                g.fill()
            g.fillStyle = "#f06a9a"
            for i in range(0, 12):
                a: const = i / 12 * 6.283 + 0.26
                g.beginPath()
                g.arc(Math.cos(a) * 104, Math.sin(a) * 104, 9, 0, 6.3)
                g.fill()
            g.strokeStyle = "#e04c82"
            g.lineWidth = 6
            g.beginPath()
            g.arc(0, 0, 124, 0, 6.3)
            g.stroke()

        T.spin = mkTex(256, 256, _callback_28)

        def _callback_29(g, w, h):
            gr: const = g.createRadialGradient(w / 2, h / 2, 10, w / 2, h / 2, 128)
            gr.addColorStop(0, "rgba(40,20,0,.55)")
            gr.addColorStop(1, "rgba(40,20,0,0)")
            g.fillStyle = gr
            g.fillRect(0, 0, w, h)
            g.strokeStyle = "rgba(60,30,0,.35)"
            g.lineWidth = 3
            for r in range(40, 128, 22):
                g.beginPath()
                g.arc(w / 2, h / 2, r, 0, 6.3)
                g.stroke()

        T.funnel = mkTex(256, 256, _callback_29)

        def _callback_30(g, w, h):
            gr: const = g.createRadialGradient(w / 2, h / 2, 10, w / 2, h / 2, 128)
            gr.addColorStop(0, "rgba(255,255,255,.75)")
            gr.addColorStop(1, "rgba(255,255,255,0)")
            g.fillStyle = gr
            g.fillRect(0, 0, w, h)
            g.translate(w / 2, h / 2)
            g.strokeStyle = "rgba(200,80,40,.6)"
            g.lineWidth = 5
            for i in range(0, 8):
                g.rotate(Math.PI / 4)
                g.beginPath()
                g.moveTo(52, -8)
                g.lineTo(66, 0)
                g.lineTo(52, 8)
                g.stroke()

        T.crown = mkTex(256, 256, _callback_30)

        def _callback_31(g, w, h):
            g.fillStyle = "#d9b27a"
            g.fillRect(0, 0, w, h)
            g.fillStyle = "#c0392b"
            g.beginPath()
            g.arc(w / 2, h / 2, 80, 0, 6.3)
            g.fill()
            g.fillStyle = "#fff"
            g.font = "bold 54px sans-serif"
            g.textAlign = "center"
            g.textBaseline = "middle"
            g.fillText("PIZZA", w / 2, h / 2)
            g.strokeStyle = "#b8925a"
            g.lineWidth = 6
            g.strokeRect(8, 8, w - 16, h - 16)

        T.pizza = mkTex(256, 256, _callback_31)

        def _callback_32(g, w, h):
            g.fillStyle = "#1d4fa8"
            g.fillRect(0, 0, w, h)
            g.fillStyle = "#fff"
            g.font = "bold 48px sans-serif"
            g.textAlign = "center"
            g.textBaseline = "middle"
            g.fillText("SODA", w / 2, h / 2)
            g.fillStyle = "#e33b4b"
            g.fillRect(0, h - 16, w, 16)

        T.sleeve = mkTex(256, 128, _callback_32)

        def _callback_33(g, w, h):
            g.clearRect(0, 0, w, h)
            g.fillStyle = "rgba(224,38,58,.9)"
            rrect(g, 4, 4, w - 8, h - 8, 10)
            g.fill()
            g.fillStyle = "#fff"
            g.font = "bold 40px sans-serif"
            g.textAlign = "center"
            g.textBaseline = "middle"
            g.fillText("OB", w / 2, h / 2 + 2)

        T.ob = mkTex(128, 64, _callback_33)

        def _callback_34(g, w, h):
            g.fillStyle = "#2a1a12"
            g.fillRect(0, 0, w, h)
            g.strokeStyle = "#3d281c"
            g.lineWidth = 5
            g.beginPath()
            g.arc(64, 64, 56, 0, 6.3)
            g.stroke()
            g.beginPath()
            g.arc(64, 64, 30, 0, 6.3)
            g.stroke()
            g.fillStyle = "#46301f"
            for i in range(0, 16):
                a: const = i / 16 * 6.283
                g.beginPath()
                g.arc(64 + Math.cos(a) * 44, 64 + Math.sin(a) * 44, 4, 0, 6.3)
                g.fill()
            for i in range(0, 6):
                a: const = i / 6 * 6.283
                g.beginPath()
                g.arc(64 + Math.cos(a) * 15, 64 + Math.sin(a) * 15, 4, 0, 6.3)
                g.fill()

        T.cookie = mkTex(128, 128, _callback_34)

        def _callback_35(g, w, h):
            g.clearRect(0, 0, w, h)
            g.fillStyle = "rgba(255,255,255,.85)"
            g.beginPath()
            g.arc(64, 64, 60, 0, 6.3)
            g.fill()
            g.strokeStyle = "#e8532b"
            g.lineWidth = 7
            g.setLineDash([12, 9])
            g.beginPath()
            g.arc(64, 64, 54, 0, 6.3)
            g.stroke()
            g.setLineDash([])
            g.fillStyle = "#e8532b"
            g.font = "bold 30px sans-serif"
            g.textAlign = "center"
            g.textBaseline = "middle"
            g.fillText("GO", 64, 66)

        T.pad = mkTex(128, 128, _callback_35)

        def _callback_36(g, w, h):
            c: const = ["#e8532b", "#ffd23a", "#2f8fdc", "#ffffff", "#2fbf71", "#ffd23a"]
            for i in range(0, 12):
                g.fillStyle = c[i % c.length]
                g.fillRect(i * w / 12, 0, w / 12 + 1, h)

        T.envelope = mkTex(256, 64, _callback_36, 1, 1)

        def _callback_37(g, w, h):
            g.fillStyle = "#3bb96a"
            g.fillRect(0, 0, w, h)
            g.fillStyle = "#31ae64"
            g.fillRect(0, 0, 128, 128)
            g.fillRect(128, 128, 128, 128)
            speckle(g, w, h, 4200, ["#248b5133", "#a5f26555", "#187f5044"], 2)

        T.carpet = mkTex(256, 256, _callback_37)

        def _callback_38(g, w, h):
            g.fillStyle = "#d5934e"
            g.fillRect(0, 0, w, h)
            for x in range(0, 256, 64):
                for y in range(0, 256, 64):
                    g.fillStyle = "#ffe3a0"
                    rrect(g, x + 1, y + 1, 62, 61, 9)
                    g.fill()
                    g.fillStyle = "#f4bc71"
                    rrect(g, x + 2, y + 4, 60, 58, 8)
                    g.fill()
                    g.fillStyle = "#db994f"
                    g.beginPath()
                    g.arc(x + 32, y + 32, 4, 0, 7)
                    g.fill()
            speckle(g, w, h, 2500, ["#b1693733", "#ffffeb55"], 2)

        T.dirt = mkTex(256, 256, _callback_38)

        def _callback_39(g, w, h):
            g.fillStyle = "#aa562e"
            g.fillRect(0, 0, w, h)
            g.fillStyle = "#ffd392"
            g.fillRect(0, 45, w, 26)
            speckle(g, w, h, 400, ["#89422644", "#f6bd8377"], 2)

        T.rock = mkTex(128, 128, _callback_39)

        def _callback_40(g, w, h):
            g.fillStyle = "#ffffff"
            g.fillRect(0, 0, w, h)
            g.strokeStyle = "rgba(170,185,205,.35)"
            g.lineWidth = 3
            for i in range(0, 26):
                x: const = Math.random() * w
                y: const = Math.random() * h
                l: const = 20 + Math.random() * 50
                g.beginPath()
                g.moveTo(x, y)
                g.bezierCurveTo(x + l * 0.3, y - 6, x + l * 0.7, y + 6, x + l, y)
                g.stroke()
            g.fillStyle = "rgba(255,255,255,.9)"
            for i in range(0, 30):
                g.beginPath()
                g.arc(Math.random() * w, Math.random() * h, 1 + Math.random() * 2.5, 0, 6.3)
                g.fill()

        T.milk = mkTex(256, 256, _callback_40)

        def _callback_41(g, w, h):
            g.fillStyle = "#fff"
            g.fillRect(0, 0, w, h)
            g.translate(64, 64)
            for i in range(0, 8):
                g.rotate(Math.PI / 4)
                g.fillStyle = "#e3263b" if i % 2 else "#ff8a1f"
                g.beginPath()
                g.moveTo(0, 0)
                g.quadraticCurveTo(30, -23, 60, -21)
                g.lineTo(62, 5)
                g.quadraticCurveTo(31, -3, 0, 0)
                g.closePath()
                g.fillStyle = "#ef233d"
                g.fill()
            g.fillStyle = "#fff"
            g.beginPath()
            g.arc(0, 0, 6, 0, 6.3)
            g.fill()
            g.setTransform(1, 0, 0, 1, 0, 0)
            g.strokeStyle = "rgba(0,0,0,.12)"
            g.lineWidth = 3
            g.beginPath()
            g.arc(64, 64, 61, 0, 6.3)
            g.stroke()

        T.mint = mkTex(128, 128, _callback_41, 1, 1)

        def _callback_42(g, w, h):
            g.fillStyle = "#fff"
            g.fillRect(0, 0, w, h)
            g.translate(64, 64)
            for i in range(0, 10):
                g.rotate(Math.PI / 5)
                g.fillStyle = "#f28a1c"
                g.beginPath()
                g.moveTo(0, 0)
                g.quadraticCurveTo(40, -6, 60, -20)
                g.quadraticCurveTo(46, -2, 20, 7)
                g.closePath()
                g.fill()

        T.mintO = mkTex(128, 128, _callback_42, 1, 1)

        def _callback_43(g, w, h):
            g.fillStyle = "#8b4f1f"
            g.fillRect(0, 0, w, h)
            g.fillStyle = "#e9c48a"
            rrect(g, 5, 5, w - 10, h - 10, 8)
            g.fill()
            speckle(g, w, h, 120, ["#d4a965", "#f3d8a6"], 2)

        T.toast = mkTex(64, 64, _callback_43, 1, 1)
        T.gummy = ["#ff4f6d", "#ffd23a", "#5fd068", "#ff8a3d", "#59b7ff"]

        def _callback_44(g, w, h):
            g.fillStyle = "#f3d79a"
            g.fillRect(0, 0, w, h)
            speckle(g, w, h, 90, ["#e2c07a", "#fbe7b8"], 2)

        T.sponge = mkTex(64, 64, _callback_44)
        m: const = lambda map, o: construct(
            THREE.MeshStandardMaterial,
            Object.assign({"map": map, "roughness": 0.8, "metalness": 0}, o or {}),
        )
        MT.straw = construct(
            THREE.MeshStandardMaterial,
            {"map": T.straw, "roughness": 0.3, "transparent": True, "opacity": 0.57, "depthWrite": False},
        )
        MT.mouth = construct(THREE.MeshStandardMaterial, {"color": 3129201, "roughness": 0.35})

        def _callback_45(g, w, h):
            g.fillStyle = "#fff"
            g.fillRect(0, 0, w, h)
            g.fillStyle = col
            for x in range(-h, w, 32):
                g.beginPath()
                g.moveTo(x, h)
                g.lineTo(x + 16, h)
                g.lineTo(x + 16 + h, 0)
                g.lineTo(x + h, 0)
                g.closePath()
                g.fill()

        MT.strawC = PIPECOL.map(
            lambda col: construct(
                THREE.MeshStandardMaterial,
                {
                    "map": mkTex(128, 32, _callback_45, 6, 1),
                    "roughness": 0.3,
                    "transparent": True,
                    "opacity": 0.57,
                    "depthWrite": False,
                },
            )
        )
        MT.mouthC = PIPECOL.map(
            lambda col: construct(
                THREE.MeshStandardMaterial, {"color": construct(THREE.Color, col), "roughness": 0.35}
            )
        )
        MT.pawPad = construct(THREE.MeshStandardMaterial, {"color": 16752564, "roughness": 0.8})
        MT.dirt = construct(THREE.MeshStandardMaterial, {"color": 7031342, "roughness": 1})
        MT.carpet = construct(THREE.MeshStandardMaterial, {"map": T.carpet, "roughness": 0.95})
        MT.dirtT = construct(THREE.MeshStandardMaterial, {"map": T.dirt, "roughness": 1})
        MT.rockT = construct(THREE.MeshStandardMaterial, {"map": T.rock, "roughness": 0.95})
        MT.boulder = [11699573, 16041636, 12094837].map(
            lambda c: construct(THREE.MeshStandardMaterial, {"map": T.rock, "color": c, "roughness": 0.95})
        )
        sC: const = lambda x: construct(THREE.Color, x).convertSRGBToLinear()
        MT.rail = construct(THREE.MeshStandardMaterial, {"color": sC(7878944), "roughness": 0.55})
        MT.railTop = construct(THREE.MeshStandardMaterial, {"color": sC(11820848), "roughness": 0.45})
        MT.sea = construct(THREE.MeshBasicMaterial, {"map": T.milk})
        MT.river = construct(THREE.MeshStandardMaterial, {"map": T.milk, "roughness": 0.3})
        MT.mint = construct(THREE.MeshStandardMaterial, {"map": T.mint, "roughness": 0.25})
        MT.mintO = construct(THREE.MeshStandardMaterial, {"map": T.mintO, "roughness": 0.25})
        MT.mintSide = construct(THREE.MeshStandardMaterial, {"color": 16448250, "roughness": 0.3})
        MT.chrome = construct(
            THREE.MeshStandardMaterial, {"color": 15330802, "metalness": 0.37, "roughness": 0.21}
        )
        MT.chromeDark = construct(
            THREE.MeshStandardMaterial, {"color": sC(1842464), "metalness": 0.3, "roughness": 0.5}
        )
        MT.toastFace = construct(THREE.MeshStandardMaterial, {"map": T.toast, "roughness": 0.85})
        MT.crust = construct(THREE.MeshStandardMaterial, {"color": sC(10510367), "roughness": 0.8})
        MT.strawb = construct(THREE.MeshStandardMaterial, {"color": sC(14163508), "roughness": 0.35})
        MT.leaf = construct(THREE.MeshStandardMaterial, {"color": sC(3115572), "roughness": 0.6})
        MT.tray = construct(
            THREE.MeshStandardMaterial, {"map": T.tray, "roughness": 0.25, "metalness": 0.55}
        )
        MT.spin = construct(THREE.MeshStandardMaterial, {"map": T.spin, "roughness": 0.4})
        MT.funnel = construct(
            THREE.MeshBasicMaterial, {"map": T.funnel, "transparent": True, "depthWrite": False}
        )
        MT.crown = construct(
            THREE.MeshBasicMaterial, {"map": T.crown, "transparent": True, "depthWrite": False}
        )
        MT.pizza = m(T.pizza)
        MT.kraft = construct(THREE.MeshStandardMaterial, {"color": 13214314, "roughness": 0.85})
        MT.sleeve = m(T.sleeve, {"roughness": 0.6})
        MT.sponge = m(T.sponge)
        MT.cream = construct(THREE.MeshStandardMaterial, {"color": 16775922, "roughness": 0.6})
        MT.cookieTop = construct(THREE.MeshStandardMaterial, {"map": T.cookie, "roughness": 0.75})
        MT.cookieSide = construct(THREE.MeshStandardMaterial, {"color": 2759186, "roughness": 0.8})
        MT.creamFill = construct(THREE.MeshStandardMaterial, {"color": 16249834, "roughness": 0.5})
        MT.pad = construct(
            THREE.MeshBasicMaterial, {"map": T.pad, "transparent": True, "depthWrite": False}
        )
        MT.envelope = construct(THREE.MeshStandardMaterial, {"map": T.envelope, "roughness": 0.6})
        MT.basket = construct(THREE.MeshStandardMaterial, {"color": 10119738, "roughness": 0.9})
        MT.cave = construct(THREE.MeshStandardMaterial, {"color": 5913124, "roughness": 0.9})
        MT.caveDark = construct(THREE.MeshBasicMaterial, {"color": 854022})
        MT.fur = construct(THREE.MeshStandardMaterial, {"color": 13210202, "roughness": 0.95})
        MT.furLight = construct(THREE.MeshStandardMaterial, {"color": 15782824, "roughness": 0.95})
        MT.eye = construct(THREE.MeshStandardMaterial, {"color": 1118481, "roughness": 0.3})
        MT.gummy = T.gummy.map(
            lambda c: construct(
                THREE.MeshStandardMaterial,
                {"color": c, "roughness": 0.25, "transparent": True, "opacity": 0.88},
            )
        )
        MT.jar = construct(THREE.MeshStandardMaterial, {"color": 16752576, "roughness": 0.3})
        MT.hwRing = construct(THREE.MeshStandardMaterial, {"color": 3117020, "roughness": 0.35})
        MT.hwTube = construct(
            THREE.MeshStandardMaterial,
            {"color": 5879807, "roughness": 0.2, "transparent": True, "opacity": 0.5, "depthWrite": False},
        )
        MT.ob = construct(THREE.MeshBasicMaterial, {"map": T.ob, "transparent": True, "depthWrite": False})
        MT.berry = construct(THREE.MeshStandardMaterial, {"color": 14689599, "roughness": 0.3})
        MT.macaron = ["#f7a8c4", "#b7e3c7", "#c9b6f2", "#ffe08a"].map(
            lambda c: construct(THREE.MeshStandardMaterial, {"color": c, "roughness": 0.6})
        )
        MT.donut = construct(THREE.MeshStandardMaterial, {"color": 13208138, "roughness": 0.7})
        MT.icing = construct(THREE.MeshStandardMaterial, {"color": 15891376, "roughness": 0.4})
        MT.tile = m(T.tile, {"roughness": 0.35})
        MT.cheese = m(T.cheese, {"roughness": 0.5})
        MT.wax = m(T.wax, {"roughness": 0.25})
        MT.cracker = m(T.cracker)
        MT.crackerSide = m(T.crackerSide)
        MT.crumb = m(T.crumb)
        MT.bread = m(T.bread, {"roughness": 0.9})
        MT.crate = m(T.crate)
        MT.crateDark = construct(THREE.MeshStandardMaterial, {"color": 9068334, "roughness": 0.8})
        MT.choco = m(T.choco, {"roughness": 0.35})
        MT.chocoSide = construct(THREE.MeshStandardMaterial, {"color": 4860439, "roughness": 0.4})
        MT.wrap = m(T.wrap, {"roughness": 0.3, "metalness": 0.2})
        MT.butter = m(T.butter, {"roughness": 0.3})
        MT.dish = construct(THREE.MeshStandardMaterial, {"color": 16054010, "roughness": 0.2})
        MT.juice = m(T.juice, {"roughness": 0.05, "transparent": True, "opacity": 0.92})
        MT.arrow = m(T.arrow, {"emissive": 3352576})
        MT.wood = construct(THREE.MeshStandardMaterial, {"map": T.wood, "roughness": 0.6})
        MT.woodSide = construct(
            THREE.MeshStandardMaterial, {"map": T.wood, "color": 12159322, "roughness": 0.7}
        )
        MT.woodRim = construct(THREE.MeshStandardMaterial, {"color": 11039551, "roughness": 0.6})
        MT.cloth = m(T.cloth)
        MT.mat = m(T.mat)
        MT.star = construct(
            THREE.MeshStandardMaterial,
            {"map": T.star, "transparent": True, "alphaTest": 0.3, "roughness": 0.6},
        )
        MT.carton = m(T.carton, {"roughness": 0.6})
        MT.cartonTop = construct(THREE.MeshStandardMaterial, {"color": 15921906, "roughness": 0.6})
        MT.can = m(T.can, {"roughness": 0.3, "metalness": 0.4})
        MT.alu = construct(
            THREE.MeshStandardMaterial, {"color": 13620184, "metalness": 0.8, "roughness": 0.3}
        )
        MT.grape = construct(THREE.MeshStandardMaterial, {"color": 5909130, "roughness": 0.25})
        MT.grapeG = construct(THREE.MeshStandardMaterial, {"color": 10142791, "roughness": 0.3})
        MT.tomato = construct(THREE.MeshStandardMaterial, {"color": 14170411, "roughness": 0.3})
        MT.orange = construct(THREE.MeshStandardMaterial, {"color": 15763996, "roughness": 0.5})
        MT.cap = construct(THREE.MeshStandardMaterial, {"color": 15524819, "roughness": 0.6})
        MT.capTop = construct(THREE.MeshStandardMaterial, {"color": 13215874, "roughness": 0.7})
        MT.stem = construct(THREE.MeshStandardMaterial, {"color": 15787215, "roughness": 0.7})
        MT.green = construct(THREE.MeshStandardMaterial, {"color": 4165434, "roughness": 0.7})
        MT.steel = construct(
            THREE.MeshStandardMaterial, {"color": 14014942, "metalness": 0.75, "roughness": 0.22}
        )
        MT.handle = construct(THREE.MeshStandardMaterial, {"color": 2960685, "roughness": 0.5})
        MT.cup = construct(THREE.MeshBasicMaterial, {"color": 460551})
        MT.white = construct(THREE.MeshStandardMaterial, {"color": 16777215, "roughness": 0.4})
        MT.ball = construct(
            THREE.MeshStandardMaterial, {"color": 16777215, "roughness": 0.38, "metalness": 0.08}
        )
        MT.putterHead = construct(
            THREE.MeshStandardMaterial, {"color": 2764083, "metalness": 0.6, "roughness": 0.3}
        )
        MT.shaft = construct(
            THREE.MeshStandardMaterial, {"color": 12041412, "metalness": 0.8, "roughness": 0.25}
        )
        MT.flag = construct(
            THREE.MeshStandardMaterial, {"color": 14747154, "side": THREE.DoubleSide, "roughness": 0.6}
        )
        MT.tee = construct(THREE.MeshStandardMaterial, {"color": 1064769, "roughness": 0.5})
        MT.hub = construct(THREE.MeshStandardMaterial, {"color": 2960685, "roughness": 0.5})
        MT.apple = construct(THREE.MeshStandardMaterial, {"color": 12592172, "roughness": 0.35})

    def splitShadowPasses():
        # Three r150 filters shadow casters with the view camera's layers.
        # Keep layer 0 for ordinary drawing and raycasting. Only the shadow
        # passes use layers 1 (scenery) and 2 (animated objects).
        shadows: const = renderer.shadowMap
        shadows.enabled = True
        shadows.autoUpdate = False
        shadows.needsUpdate = True
        shadows.type = THREE.PCFSoftShadowMap
        draw: const = shadows.render.bind(shadows)
        staticView: const = construct(THREE.Camera)
        movingView: const = construct(THREE.Camera)
        staticView.layers.set(1)
        movingView.layers.set(2)
        scenery: const = [sun]
        actors: const = [movingSun]
        rebuild: let = True

        def drawShadows(lights, world, view):
            if not shadows.enabled or not shadows.needsUpdate:
                return
            if rebuild or optional(holeGroup).userData.fresh:
                draw(scenery, world, staticView)
                rebuild = False
                shadows.needsUpdate = True
            draw(actors, world, movingView)

        shadows.render = drawShadows

    def init3D():
        stageEl = selectElement("#stage")
        renderer = construct(
            THREE.WebGLRenderer, {"canvas": cv, "antialias": True, "powerPreference": "high-performance"}
        )
        renderer.outputEncoding = THREE.sRGBEncoding
        renderer.shadowMap.enabled = True
        scene = construct(THREE.Scene)
        scene.background = construct(THREE.Color, "#e6e8ec")
        scene.fog = construct(THREE.Fog, "#e6e8ec", 1500, 3600)
        camera = construct(THREE.PerspectiveCamera, 38, 1, 20, 7000)
        hemi = construct(THREE.HemisphereLight, 16777215, 11904394, 0.8)
        scene.add(hemi)
        sun = construct(THREE.DirectionalLight, 16777215, 1)
        sun.castShadow = True
        sun.shadow.mapSize.set(768, 768)
        sun.shadow.bias = -0.0005
        scene.add(sun)
        scene.add(sun.target)
        movingSun = construct(THREE.DirectionalLight)
        movingSun.target = sun.target
        movingSun.castShadow = True
        movingSun.shadow.mapSize.set(512, 512)
        movingSun.shadow.bias = sun.shadow.bias
        scene.add(movingSun)
        splitShadowPasses()
        cv.addEventListener("webglcontextrestored", splitShadowPasses)
        initTex()

        def _callback_46(g, w, h):
            g.fillStyle = "#d2eded"
            g.fillRect(0, 0, w, h)
            for i in range(0, 40):
                x: const = Math.random() * 470 + 20
                y: const = Math.random() * 470 + 20
                r: const = 2 + Math.random() * 11
                g.beginPath()
                g.ellipse(x, y, r, r * 0.8, 0, 0, 7)
                g.fillStyle = "#ffffff55"
                g.fill()
                g.lineWidth = 2
                g.strokeStyle = "#ffffffaa"
                g.stroke()
            g.lineWidth = 4
            g.strokeStyle = "#f6ffffaa"
            for i in range(0, 8):
                x: let = Math.random() * 400 + 10
                y: let = i * 64 + 25
                g.beginPath()
                g.moveTo(x, y)
                g.bezierCurveTo(x + 30, y - 14, x + 52, y + 12, x + 90, y)
                g.stroke()

        seaTex = mkTex(512, 512, _callback_46)
        seaTex.needsUpdate = True
        seaTex.repeat.set(6000 / 260, 6000 / 260)
        MT.sea.map = seaTex
        tblMesh = construct(
            THREE.Mesh, construct(THREE.PlaneGeometry, 6000, 6000).rotateX(-Math.PI / 2), MT.sea
        )
        tblMesh.position.set(W / 2, -9, H / 2)
        tblMesh.receiveShadow = True
        scene.add(tblMesh)
        ballMesh = construct(THREE.Mesh, construct(THREE.SphereGeometry, R, 24, 16), MT.ball)
        ballMesh.castShadow = True
        scene.add(ballMesh)
        putter = construct(THREE.Group)
        head: const = construct(THREE.Mesh, construct(THREE.BoxGeometry, 4, 4.5, 17), MT.putterHead)
        head.position.set(0, 2.5, 0)
        head.castShadow = True
        putter.add(head)
        face: const = construct(THREE.Mesh, construct(THREE.BoxGeometry, 0.6, 3, 15), MT.steel)
        face.position.set(2.1, 2.6, 0)
        putter.add(face)
        lean: const = 0.38
        Ls: const = 78
        sh: const = construct(THREE.Mesh, construct(THREE.CylinderGeometry, 0.9, 0.9, Ls, 8), MT.shaft)
        sh.position.set(-Math.sin(lean) * Ls / 2, 4.5 + Math.cos(lean) * Ls / 2, 0)
        sh.rotation.z = lean
        sh.castShadow = True
        putter.add(sh)
        grip: const = construct(
            THREE.Mesh,
            construct(THREE.CylinderGeometry, 1.5, 1.3, 24, 8),
            construct(THREE.MeshStandardMaterial, {"color": 1381653}),
        )
        grip.position.set(-Math.sin(lean) * (Ls - 10), 4.5 + Math.cos(lean) * (Ls - 10), 0)
        grip.rotation.z = lean
        putter.add(grip)
        putter.visible = False
        scene.add(putter)
        aimGrp = construct(THREE.Group)
        aimBar = construct(
            THREE.Mesh,
            construct(THREE.BoxGeometry, 1, 0.6, 2.6),
            construct(THREE.MeshBasicMaterial, {"color": 16777215}),
        )
        aimBar.position.y = 1
        aimGrp.add(aimBar)
        aimCone = construct(
            THREE.Mesh, construct(THREE.ConeGeometry, 4.5, 9, 12).rotateZ(-Math.PI / 2), aimBar.material
        )
        aimCone.position.y = 1
        aimGrp.add(aimCone)
        aimGrp.visible = False
        scene.add(aimGrp)
        pg: const = construct(THREE.BufferGeometry)
        pg.setAttribute("position", construct(THREE.BufferAttribute, construct(Float32Array, 900), 3))
        dotPts = construct(
            THREE.Points,
            pg,
            construct(THREE.PointsMaterial, {"color": 12845082, "size": 4.6, "sizeAttenuation": True}),
        )
        dotPts.frustumCulled = False
        dotPts.visible = False
        scene.add(dotPts)
        resize3D()

    renderScale: let = 1
    baseRatio: let = 1
    sampleTime: let = 0
    samples: let = 0
    fastWindows: let = 0
    slowWindows: let = 0
    pendingScale: let = 0
    lastShadowTime: let = -Infinity
    lastFadeTime: let = -Infinity
    lastRenderState: let

    def applyPendingResolution():
        if not pendingScale:
            return
        renderScale = pendingScale
        pendingScale = 0
        fastWindows = assign(slowWindows, 0)
        sampleTime = assign(samples, 0)
        renderer.setPixelRatio(baseRatio * renderScale)

    def tuneResolution(dt):
        if dt <= 0 or state == "title":
            return
        sampleTime += dt
        samples += 1
        # Require consecutive two-second windows before resizing the drawing buffer.
        if sampleTime >= 2:
            mean: const = sampleTime / samples
            sampleTime = assign(samples, 0)
            slowWindows = slowWindows + 1 if mean > 0.023 else 0
            fastWindows = fastWindows + 1 if mean < 0.018 else 0
            if slowWindows >= 2:
                pendingScale = Math.max(0.7, renderScale - 0.15) if renderScale > 0.7 else 0
            elif fastWindows >= 3:
                pendingScale = Math.min(1, renderScale + 0.15) if renderScale < 1 else 0
        if state == "play" and not (ball.vx or ball.vy or ball.air or warp or swing or drag or aim):
            applyPendingResolution()

    def resize3D():
        if not renderer:
            return
        w: const = stageEl.clientWidth
        h: const = stageEl.clientHeight
        if not w or not h:
            return
        baseRatio = Math.min(window.devicePixelRatio or 1, 1.35, Math.sqrt(1800000 / (w * h)))
        renderer.setDrawingBufferSize(w, h, baseRatio * renderScale)
        cv.style.width = "100%"
        cv.style.height = "100%"
        camera.aspect = w / h
        camera.updateProjectionMatrix()
        if holeGroup:
            fitCam()

    def placeCam(tx, tz, D):
        camera.position.set(tx, D * Math.sin(EL), tz + D * Math.cos(EL))
        camera.lookAt(tx, 0, tz)
        camera.updateMatrixWorld()

    def fitCam():
        v: const = construct(THREE.Vector3)
        lo: let = 150
        hi: let = 5000
        for i in range(0, 28):
            mid: const = (lo + hi) / 2
            placeCam(ctr.x, ctr.z, mid)
            ok: let = True
            for x in [bbox.x0, bbox.x1]:
                for z in [bbox.z0, bbox.z1]:
                    for y in [0, 40]:
                        v.set(x, y, z).project(camera)
                        if Math.abs(v.x) > 0.92 or Math.abs(v.y) > 0.9:
                            ok = False
            if ok:
                hi = mid
            else:
                lo = mid
        fitD = hi

    def splash3(x, z, y):
        if not holeGroup:
            return
        g: const = construct(THREE.Group)
        g.position.set(x, (y or 0) + 0.6, z)
        ring: const = construct(
            THREE.Mesh,
            construct(THREE.TorusGeometry, 5, 1.4, 6, 24).rotateX(Math.PI / 2),
            construct(
                THREE.MeshBasicMaterial,
                {"color": 16777215, "transparent": True, "opacity": 0.85, "depthWrite": False},
            ),
        )
        g.add(ring)
        drops: const = []
        for i in range(0, 9):
            d: const = construct(THREE.Mesh, construct(THREE.SphereGeometry, 1.6, 6, 4), MT.white)
            g.add(d)
            drops.push(d)
        holeGroup.add(g)
        splashes.push({"g": g, "ring": ring, "drops": drops, "t": 0})

    def bumpPop(i):
        if bump3[i]:
            bump3[i].p = 1

    def zoomBy(f):
        zoomT = clamp(zoomT * f, ZMIN, ZMAX)

    def setCamLock(v):
        camLocked = v
        ZMIN = 0.8 if v else 0.5
        ZMAX = 3.6 if v else 5.5
        if not v:
            camFree.x = camT.x
            camFree.z = camT.z
        zoomT = clamp(zoomT, ZMIN, ZMAX)

    def panBy(dx, dz):
        m: const = 220
        camFree.x = clamp(camFree.x + dx, bbox.x0 - m, bbox.x1 + m)
        camFree.z = clamp(camFree.z + dz, bbox.z0 - m, bbox.z1 + m)

    def mesh(geo, mat):
        m: const = construct(THREE.Mesh, geo, mat)
        m.castShadow = True
        m.receiveShadow = True
        return m

    def boxM(w, h, d, mat):
        return mesh(construct(THREE.BoxGeometry, w, h, d), mat)

    def sph(r, mat, ws):
        m: const = construct(THREE.Mesh, construct(THREE.SphereGeometry, r, ws or 14, 10), mat)
        m.castShadow = True
        return m

    def GB():
        return {"pos": [], "nor": [], "uv": []}

    def quad(G, p, n, uvf):
        a: const = [p[1][0] - p[0][0], p[1][1] - p[0][1], p[1][2] - p[0][2]]
        b: const = [p[2][0] - p[0][0], p[2][1] - p[0][1], p[2][2] - p[0][2]]
        cr: const = [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]
        q: const = [p[0], p[3], p[2], p[1]] if cr[0] * n[0] + cr[1] * n[1] + cr[2] * n[2] < 0 else p
        for k in [0, 1, 2, 0, 2, 3]:
            v: const = q[k]
            G.pos.push(v[0], v[1], v[2])
            G.nor.push(n[0], n[1], n[2])
            t: const = uvf(v)
            G.uv.push(t[0], t[1])

    def GM(G, mat):
        g: const = construct(THREE.BufferGeometry)
        g.setAttribute("position", construct(THREE.Float32BufferAttribute, G.pos, 3))
        g.setAttribute("normal", construct(THREE.Float32BufferAttribute, G.nor, 3))
        g.setAttribute("uv", construct(THREE.Float32BufferAttribute, G.uv, 2))
        m: const = construct(THREE.Mesh, g, mat)
        m.receiveShadow = True
        m.castShadow = True
        return m

    KINDS: const = {
        "cake": {"fp": [[2, 2], [2, 3]], "w": 1},
        "pizza": {"fp": [[2, 2], [3, 3]], "w": 0.9},
        "sixpack": {"fp": [[2, 3]], "w": 0.8},
        "cheese": {"fp": [[2, 2], [2, 3], [1, 2]], "w": 1},
        "bread": {"fp": [[2, 3], [2, 4]], "w": 0.75},
        "crate": {"fp": [[2, 2], [3, 3], [2, 3]], "w": 1},
        "box": {"fp": [[1, 2], [1, 3]], "w": 0.9},
        "butter": {"fp": [[1, 2]], "w": 0.6},
        "choco": {"fp": [[1, 3], [1, 4]], "w": 0.8},
        "carton": {"fp": [[1, 1], [2, 2]], "w": 0.5},
        "stack": {"fp": [[1, 1]], "w": 0.35},
    }
    THEMES: const = [
        {
            "name": "Brunch Table",
            "milk": "#f3f1ea",
            "bg": "#e6e8ec",
            "tile": "tile",
            "hemi": 0.8,
            "hc": 16777215,
            "sun": 16777215,
            "sunI": 1,
            "props": ["cheese", "bread", "crate", "butter", "carton", "box"],
            "floors": ["table", "cloth", "cloth", "mat"],
            "deco": ["mushroom", "grapes", "cracker", "tomato", "orange", "knife"],
        },
        {
            "name": "Dessert Café",
            "milk": "#f9cfdc",
            "bg": "#f6e6ec",
            "tile": "pink",
            "hemi": 0.85,
            "hc": 16774392,
            "sun": 16773606,
            "sunI": 0.95,
            "props": ["cake", "choco", "box", "stack", "carton", "butter"],
            "floors": ["table", "pinkcloth", "mat"],
            "deco": ["macaron", "donut", "cracker", "orange", "macaron"],
        },
        {
            "name": "Midnight Snacks",
            "milk": "#a9774f",
            "bg": "#1b2131",
            "tile": "walnut",
            "hemi": 0.42,
            "hc": 10466559,
            "sun": 16763274,
            "sunI": 1.15,
            "props": ["pizza", "sixpack", "box", "choco", "carton", "crate"],
            "floors": ["table", "mat", "cloth"],
            "deco": ["donut", "knife", "tomato", "grapes", "cracker"],
        },
    ]

    def _callback_47(sx, sz, rnd):
        g: const = construct(THREE.Group)
        y: let = 0
        for [hh, mt] in [[11, MT.sponge], [3, MT.cream], [11, MT.sponge], [4, MT.cream]]:
            b: const = boxM(sx, hh, sz, mt)
            b.position.y = y + hh / 2
            y += hh
            g.add(b)
        n: const = Math.round(sx * sz / 500)
        for i in range(0, n):
            s: const = sph(4.5, MT.berry, 10)
            s.position.set((rnd() - 0.5) * (sx - 12), y + 3.5, (rnd() - 0.5) * (sz - 12))
            g.add(s)
        return g

    def _callback_48(sx, sz, rnd):
        g: const = construct(THREE.Group)
        hh: const = 14 + rnd() * 3
        b: const = boxM(sx, hh, sz, [MT.kraft, MT.kraft, MT.pizza, MT.kraft, MT.kraft, MT.kraft])
        b.position.y = hh / 2
        b.rotation.y = (rnd() - 0.5) * 0.02
        g.add(b)
        return g

    def _callback_49(sx, sz, rnd):
        g: const = construct(THREE.Group)
        hs: const = 26
        lz: const = sz > sx
        b: const = boxM(
            sx,
            hs,
            sz,
            [MT.sleeve, MT.sleeve, MT.kraft, MT.kraft, MT.kraft, MT.kraft]
            if lz
            else [MT.kraft, MT.kraft, MT.kraft, MT.kraft, MT.sleeve, MT.sleeve],
        )
        b.position.y = hs / 2
        g.add(b)
        nx: const = Math.round(sx / CELL)
        nz: const = Math.round(sz / CELL)
        for i in range(0, nx):
            for j in range(0, nz):
                c: const = mesh(construct(THREE.CylinderGeometry, 14, 14, 16, 16), [MT.can, MT.alu, MT.alu])
                c.position.set(-sx / 2 + (i + 0.5) * sx / nx, hs + 8, -sz / 2 + (j + 0.5) * sz / nz)
                g.add(c)
        return g

    def _callback_50(sx, sz, rnd):
        g: const = construct(THREE.Group)
        hh: const = 34 + rnd() * 16
        if rnd() < 0.5:
            b: const = boxM(sx, hh, sz, MT.cheese)
            b.position.y = hh / 2
            g.add(b)
            return g
        b: const = boxM(sx, hh - 5, sz, MT.cheese)
        b.position.y = (hh - 5) / 2
        t: const = boxM(sx, 5, sz, [MT.wax, MT.wax, MT.wax, MT.wax, MT.wax, MT.wax])
        t.position.y = hh - 2.5
        g.add(b, t)
        return g

    def _callback_51(sx, sz, rnd):
        g: const = construct(THREE.Group)
        for i in range(0, 4):
            s: const = at(g, loafSlice(False), i * 4 - 6, 4 + i * 7.8, 0)
            s.rotation.order = "YXZ"
            s.rotation.x = -Math.PI / 2
            s.rotation.y = i * 0.08 - 0.15
        return g

    def _callback_52(sx, sz, rnd):
        g: const = construct(THREE.Group)
        hh: const = 32 + rnd() * 8
        with scope():
            cb: const = boxM(sx, hh, sz, MT.crate)
            cb.position.y = hh / 2
            g.add(cb)
        for [a, b] in [[1, 1], [1, -1], [-1, 1], [-1, -1]]:
            p: const = boxM(3.5, hh + 1, 3.5, MT.crateDark)
            p.position.set(a * (sx / 2 - 1.6), hh / 2, b * (sz / 2 - 1.6))
            g.add(p)
        n: const = Math.round(sx * sz / 70)
        im: const = construct(
            THREE.InstancedMesh,
            construct(THREE.SphereGeometry, 6, 12, 9),
            MT.grape if rnd() < 0.7 else MT.grapeG,
            n,
        )
        mt: const = construct(THREE.Matrix4)
        col: const = construct(THREE.Color)
        for i in range(0, n):
            x: const = (rnd() - 0.5) * (sx - 12)
            z: const = (rnd() - 0.5) * (sz - 12)
            k: const = 1 - ((2 * x / sx) ** 2 + (2 * z / sz) ** 2) * 0.8
            s: const = 0.8 + rnd() * 0.4
            mt.makeScale(s, s, s)
            mt.setPosition(x, hh + 2 + k * 14 * rnd() + 4, z)
            im.setMatrixAt(i, mt)
            v: const = 0.75 + rnd() * 0.35
            im.setColorAt(i, col.setRGB(v, v, v))
        im.castShadow = True
        g.add(im)
        return g

    def _callback_53(sx, sz, rnd):
        g: const = construct(THREE.Group)
        hh: const = 68 + rnd() * 26
        v: const = Math.floor(rnd() * 4)
        L: const = MT["boxl" + v]
        C: const = MT["boxc" + v]
        mats: const = [L, L, C, C, C, C] if sz >= sx else [C, C, C, C, L, L]
        b: const = boxM(sx, hh, sz, mats)
        b.position.y = hh / 2
        g.add(b)
        return g

    def _callback_54(sx, sz, rnd):
        g: const = construct(THREE.Group)
        d: const = boxM(sx, 4, sz, MT.dish)
        d.position.y = 2
        b: const = boxM(sx - 12, 13, sz - 16, MT.butter)
        b.position.y = 4 + 6.5
        g.add(d, b)
        k: const = boxM(sx * 0.7 if sx > sz else 2, 1.2, 2 if sx > sz else sz * 0.7, MT.steel)
        k.position.set(0, 17.8, 0)
        k.rotation.y = 0.25
        g.add(k)
        return g

    def _callback_55(sx, sz, rnd):
        g: const = construct(THREE.Group)
        lz: const = sz > sx
        lng: const = Math.max(sx, sz)
        hh: const = 12
        top: const = MT.choco.clone()
        top.map = T.choco.clone()
        top.map.needsUpdate = True
        top.map.repeat.set(1 if lz else lng / 36, lng / 36 if lz else 1)
        b: const = boxM(
            sx - 2, hh, sz - 2, [MT.chocoSide, MT.chocoSide, top, MT.chocoSide, MT.chocoSide, MT.chocoSide]
        )
        b.position.y = hh / 2
        g.add(b)
        wl: const = lng * 0.45
        w: const = boxM(sx if lz else wl, hh + 1.5, wl if lz else sz, MT.wrap)
        w.position.set(0 if lz else (lng - wl) / 2, (hh + 1.5) / 2, (lng - wl) / 2 if lz else 0)
        g.add(w)
        return g

    def _callback_56(sx, sz, rnd):
        g: const = construct(THREE.Group)
        hh: const = 80 + rnd() * 16
        b: const = boxM(sx, hh, sz, MT.carton)
        b.position.y = hh / 2
        t: const = boxM(sx * 0.707, sx * 0.707, sz - 0.5, MT.cartonTop)
        t.position.y = hh
        t.rotation.z = Math.PI / 4
        f: const = boxM(1.6, 6, sz - 0.5, MT.cartonTop)
        f.position.y = hh + sx / 2 + 2
        g.add(b, t, f)
        return g

    def _callback_57(sx, sz, rnd):
        g: const = construct(THREE.Group)
        n: const = 3 + Math.floor(rnd() * 3)
        for i in range(0, n):
            c: const = boxM(
                sx - 1,
                4,
                sz - 1,
                [
                    MT.crackerSide,
                    MT.crackerSide,
                    MT.cracker,
                    MT.crackerSide,
                    MT.crackerSide,
                    MT.crackerSide,
                ],
            )
            c.position.y = i * 4.3 + 2
            c.rotation.y = (rnd() - 0.5) * 0.24
            g.add(c)
        return g

    PB: const = {
        "cake": _callback_47,
        "pizza": _callback_48,
        "sixpack": _callback_49,
        "cheese": _callback_50,
        "bread": _callback_51,
        "crate": _callback_52,
        "box": _callback_53,
        "butter": _callback_54,
        "choco": _callback_55,
        "carton": _callback_56,
        "stack": _callback_57,
    }

    def decor(kind, rnd):
        g: const = construct(THREE.Group)
        g.rotation.y = rnd() * 6.28
        if kind == "mint" or kind == "mintO":
            d: const = at(g, peppermint(13, 0 if kind == "mint" else 1), 0, 3.6, 0)
            d.rotation.z = 0.09
        elif kind == "mintstack":
            for i in range(0, 3):
                r: const = 12
                d: const = mesh(
                    construct(THREE.CylinderGeometry, r, r, 5, 28),
                    [MT.mintSide, MT.mintO if i % 2 else MT.mint, MT.mintSide],
                )
                d.position.set((rnd() - 0.5) * 4, 2.5 + i * 5.2, (rnd() - 0.5) * 4)
                d.rotation.y = rnd() * 6
                g.add(d)
        elif kind == "strawb":
            at(g, berries("strawb", 11), 0, 12, 0).rotation.x = -0.86
        elif kind == "lolly":
            st: const = mesh(construct(THREE.CylinderGeometry, 1.2, 1.2, 34, 8), MT.white)
            st.position.y = 17
            g.add(st)
            d: const = mesh(
                construct(THREE.CylinderGeometry, 12, 12, 4, 28).rotateX(Math.PI / 2),
                [MT.mintSide, MT.mint, MT.mint],
            )
            d.position.y = 40
            g.add(d)
        elif kind == "mushroom":
            s: const = mesh(construct(THREE.CylinderGeometry, 6, 7, 14, 12), MT.stem)
            s.position.y = 7
            g.add(s)
            c: const = sph(13, MT.cap, 18)
            c.scale.y = 0.6
            c.position.y = 14
            g.add(c)
        elif kind == "grapes":
            for i in range(0, 14):
                r: const = 6 + rnd() * 2
                s: const = sph(r, MT.grape, 12)
                s.position.set(
                    (rnd() - 0.5) * 30, r + (9 if i > 8 else 0) + (8 if i > 12 else 0), (rnd() - 0.5) * 30
                )
                g.add(s)
        elif kind == "cracker":
            b: const = boxM(
                30,
                4.5,
                30,
                [
                    MT.crackerSide,
                    MT.crackerSide,
                    MT.cracker,
                    MT.crackerSide,
                    MT.crackerSide,
                    MT.crackerSide,
                ],
            )
            b.position.y = 2.3
            g.add(b)
        elif kind == "wedge":
            m: const = mesh(
                construct(THREE.CylinderGeometry, 30, 30, 26, 3), [MT.cheese, MT.wax, MT.cheese]
            )
            m.position.y = 13
            g.add(m)
        elif kind == "knife":
            bl: const = boxM(70, 1.5, 11, MT.steel)
            bl.position.set(18, 1, 0)
            hd: const = boxM(38, 6, 9, MT.handle)
            hd.position.set(-35, 3, 0)
            g.add(bl, hd)
        elif kind == "macaron":
            for i in range(0, 3):
                mt: const = MT.macaron[Math.floor(rnd() * 4)]
                x: const = (rnd() - 0.5) * 26
                z: const = (rnd() - 0.5) * 26
                for [y, hh, mm] in [[3, 6, mt], [7, 2.5, MT.cream], [10.5, 6, mt]]:
                    c: const = mesh(construct(THREE.CylinderGeometry, 10, 10, hh, 18), mm)
                    c.position.set(x, y, z)
                    g.add(c)
        elif kind == "donut":
            d: const = mesh(construct(THREE.TorusGeometry, 13, 6, 10, 24).rotateX(Math.PI / 2), MT.donut)
            d.position.y = 6
            ic: const = mesh(
                construct(THREE.TorusGeometry, 13, 5, 8, 24, Math.PI * 2).rotateX(Math.PI / 2), MT.icing
            )
            ic.position.y = 8.5
            ic.scale.y = 0.5
            g.add(d, ic)
        elif kind == "orange":
            s: const = sph(13, MT.orange, 18)
            s.position.y = 13
            g.add(s)
        else:
            s: const = sph(10, MT.tomato, 16)
            s.position.y = 10
            g.add(s)
            t: const = mesh(construct(THREE.ConeGeometry, 3, 3, 6), MT.green)
            t.position.y = 20
            g.add(t)
        return g

    fadeGroups: let = []
    _rc: const = construct(THREE.Raycaster)
    _cr: const = construct(THREE.Vector3)

    # Reuse exact primitive buffers within a hole. Parameters alone cannot
    # identify rotated, deformed or hand-painted geometry.
    propGeometry: const = construct(Map)

    def sharedPrimitive(geo):
        if not geo.parameters or not geo.index:
            return geo
        key: const = geo.type + JSON.stringify(geo.parameters)
        candidates: let = propGeometry.get(key)
        if not candidates:
            candidates = []
            propGeometry.set(key, candidates)

        def equalBuffer(a, b):
            if not b or a.count != b.count or a.itemSize != b.itemSize:
                return False
            for i in range(0, a.array.length):
                if a.array[i] != b.array[i]:
                    return False
            return True

        for previous in candidates:
            if previous == geo:
                return previous
            attrs: const = Object.keys(geo.attributes)
            if attrs.length == Object.keys(previous.attributes).length and equalBuffer(geo.index, previous.index) and attrs.every(
                lambda k: equalBuffer(geo.attributes[k], previous.attributes[k])
            ):
                return previous
        candidates.push(geo)
        return geo

    def batchDecor(root):
        # A batch never spans independently fading props or movable parts.
        root.updateMatrixWorld(True)
        inverse: const = root.matrixWorld.clone().invert()
        groups: const = construct(Map)

        def collect(o):
            if not o.isMesh or o.isInstancedMesh or Array.isArray(o.material) or o == root:
                return
            if o.material.transparent or o.children.length or not o.visible or o.matrixWorld.determinant() <= 0:
                return
            o.geometry = sharedPrimitive(o.geometry)
            key: const = [o.geometry.id, o.material.id, o.castShadow, o.receiveShadow, o.renderOrder].join("/")
            if not groups.has(key):
                groups.set(key, [])
            groups.get(key).push(o)

        root.traverse(collect)
        for parts in groups.values():
            if parts.length < 2:
                continue
            first: const = parts[0]
            batch: const = construct(THREE.InstancedMesh, first.geometry, first.material, parts.length)
            batch.castShadow = first.castShadow
            batch.receiveShadow = first.receiveShadow
            batch.renderOrder = first.renderOrder
            local: const = construct(THREE.Matrix4)
            for i in range(0, parts.length):
                obj: const = parts[i]
                batch.setMatrixAt(i, local.multiplyMatrices(inverse, obj.matrixWorld))
                obj.removeFromParent()
            root.add(batch)

    def regFade(g, staticDecor=False):
        if staticDecor:
            batchDecor(g)
        g.updateMatrixWorld(True)
        mats: const = []
        copies: const = construct(Map)

        def fadeMaterial(source):
            if not copies.has(source):
                copy: const = source.clone()
                copies.set(source, copy)
                mats.push(copy)
            return copies.get(source)

        g.userData.fi = fades.length
        fadeGroups.push(g)

        def _callback_58(o):
            if o.isMesh:
                o.material = (
                    o.material.map(fadeMaterial) if Array.isArray(o.material) else fadeMaterial(o.material)
                )

        g.traverse(_callback_58)
        fades.push({"mats": mats, "o": 1, "t": 1})

    def tunnelCoversGimmick(h, tn):
        # Course legs run along either world axis. Include the bread shell.
        hx: const = tn.len / 2 if tn.ux else tn.half + 3
        hy: const = tn.half + 3 if tn.ux else tn.len / 2

        def overlaps(x, y, rx, ry):
            return Math.abs(x - tn.x) < hx + rx and Math.abs(y - tn.y) < hy + ry

        for items in [h.zones, h.boosts, h.kickers, h.slopes]:
            for z in items or []:
                if overlaps(z.x + z.w / 2, z.y + z.h / 2, z.w / 2, z.h / 2):
                    return True
        for items in [h.bumpers, h.spinners, h.candies, h.mills, [h.shortcut]]:
            for b in items or []:
                if b:
                    r: const = b.r or b.arm
                    dx: const = Math.max(0, Math.abs(b.x - tn.x) - hx)
                    dy: const = Math.max(0, Math.abs(b.y - tn.y) - hy)
                    if dx * dx + dy * dy < r * r:
                        return True
        for items in [h.gates, h.cookies]:
            for k in items or []:
                along: const = k.amp + (k.ha or k.r)
                across: const = k.hb or k.th / 2
                if overlaps(k.x, k.y, along if k.lx else across, across if k.lx else along):
                    return True
        for p in h.pipes or []:
            if overlaps(p.ax, p.ay, p.r, p.r) or overlaps(p.bx, p.by, p.r, p.r):
                return True
        for t in h.toasters or []:
            if overlaps(t.x, t.y, 20 if t.ux else t.half, t.half if t.ux else 20):
                return True
        for a in h.bears or []:
            if overlaps(a.mx, a.my, a.reach, a.reach):
                return True
        for w in h.worms or []:
            wx: const = w.nx * w.len / 2
            wy: const = w.ny * w.len / 2
            if overlaps(w.bx + wx, w.by + wy, Math.abs(wx) + w.r, Math.abs(wy) + w.r):
                return True
        return False

    def buildJaw(j):
        base: const = at(holeGroup, construct(THREE.Group), j.x, 0, j.y)
        wafer: const = construct(THREE.CylinderGeometry, j.r, j.r, 3.2, 96)
        pos: const = wafer.attributes.position
        for i in range(0,pos.count):
            angle: const = Math.atan2(pos.getZ(i),pos.getX(i))
            scale: const = 0.976 + 0.024 * Math.cos(angle * 32)
            pos.setXYZ(i,pos.getX(i)*scale,pos.getY(i),pos.getZ(i)*scale)
        wafer.computeVertexNormals()
        face: const = crumb(True, True)
        biscuit: const = [MT.cookieSide,face,face]
        at(base,mesh(wafer,biscuit),0,-0.9,0)
        cream: const = shade("#fff3d4",0.92)
        at(base,mesh(construct(THREE.CylinderGeometry,j.r-2,j.r-1,2,48),cream),0,1.65,0)
        hinge: const = at(base,construct(THREE.Group),0,2.7,-j.r)
        at(hinge,mesh(wafer,biscuit),0,1.6,j.r)
        rim: const = construct(THREE.TorusGeometry,j.r*0.83,0.6,6,48).rotateX(Math.PI/2)
        at(hinge,mesh(rim,MT.cookieSide),0,3.18,j.r)
        regFade(hinge)
        ring: const = construct(THREE.MeshBasicMaterial,{"color":16770182})
        at(base,construct(THREE.Mesh,construct(THREE.RingGeometry,j.r+0.4,j.r+1.7,48).rotateX(-Math.PI/2),ring),0,0.35,0)
        jaw3 = {"hinge":hinge,"ring":ring,"j":j}

    def setShadowLayers():
        def scenery(o):
            if o.castShadow:
                o.layers.enable(1)

        def moving(o):
            if o.castShadow:
                o.layers.disable(1)
                o.layers.enable(2)

        holeGroup.traverse(scenery)
        for root in [ballMesh, putter, cupFlag]:
            root.traverse(moving)
        for obj in [*mills3, *cookies3, *bump3, *bears3]:
            obj.g.traverse(moving)
        for obj in [*gates3, *spin3, *worms3, *candy3]:
            obj.m.traverse(moving)
        for toaster in toast3:
            for bread in toaster.slices:
                bread.traverse(moving)
        if jaw3:
            jaw3.hinge.traverse(moving)
        if scut:
            scut.v.traverse(moving)

    def build3D(h):
        applyPendingResolution()
        pantry = {}
        propGeometry.clear()
        if holeGroup:
            MT.carpet.map.dispose()
            MT.dirtT.map.dispose()
            scene.remove(holeGroup)
            keep: const = construct(Set, Object.values(MT).flat())
            textures: const = construct(
                Set, [*Object.values(T), *Array.kw__from(keep, lambda m: optional(m).map)]
            )

            disposed: const = construct(Set)

            def release(resource):
                if not disposed.has(resource):
                    disposed.add(resource)
                    resource.dispose()

            def _callback_59(o):
                if o.geometry:
                    release(o.geometry)
                if o.isInstancedMesh:
                    o.dispose()
                if o.material:
                    for m in [o.material].flat():
                        if not keep.has(m):
                            if m.map and (not textures.has(m.map)):
                                release(m.map)
                            release(m)

            holeGroup.traverse(_callback_59)
        holeGroup = construct(THREE.Group)
        scene.add(holeGroup)
        mills3 = []
        boostTex = []
        waterTex = []
        fades = []
        fadeGroups = []
        cupFlag = None
        curH = h
        rnd: const = mulberry(h.idx * 977 + Math.floor(h.tee.x * 13 + h.cup.y * 7) + 1)
        TH: const = THEMES[0 if h.idx < 6 else 1 if h.idx < 12 else 2]
        theme: const = TH.floors[Math.floor(rnd() * TH.floors.length)]
        scene.background.set(TH.milk)
        scene.fog.color.set(TH.milk)
        MT.sea.color.set([10410453, 16755899, 8668973][Math.floor(h.idx / 6)])
        MT.river.color.set(TH.milk)
        MT.juice.color.set(TH.milk)
        toast3 = []
        candy3 = []
        splashes = []
        riverTex = []
        hemi.intensity = TH.hemi * 0.55 + 0.06
        hemi.color.setHex(TH.hc)
        sun.color.setHex(TH.sun)
        movingSun.color.copy(sun.color)
        sun.intensity = TH.sunI * 0.72 * 0.65
        movingSun.intensity = TH.sunI * 0.72 * 0.35
        MT.tile.map = T[TH.tile]
        MT.tile.needsUpdate = True
        gates3 = []
        spin3 = []
        slopeTex = []
        pipeCurves = []
        cookies3 = []
        bump3 = []
        scut = None
        bears3 = []
        worms3 = []
        F: const = lambda c, r: fairC(h, c, r)
        LV: const = lambda c, r: h.lv[r * COLS + c] if F(c, r) else -1
        K: const = 140
        table: const = makeTable(h, rnd)
        with scope():
            G: const = GB()
            for r in range(0, ROWS):
                for c in range(0, COLS):
                    if LV(c, r) == 0:
                        x0: const = c * CELL
                        x1: const = x0 + CELL
                        z0: const = r * CELL
                        z1: const = z0 + CELL
                        quad(
                            G,
                            [[x0, 0.12, z0], [x1, 0.12, z0], [x1, 0.12, z1], [x0, 0.12, z1]],
                            [0, 1, 0],
                            lambda v: [v[0] / 180, v[2] / 180],
                        )
            fm: const = GM(G, MT.carpet)
            fm.castShadow = False
            holeGroup.add(fm)
        if h.ramp:
            p: const = h.ramp
            Gt: const = GB()
            Gs: const = GB()
            dirs: const = [[1, 0], [-1, 0], [0, 1], [0, -1]]
            rh: const = lambda x, z: rampH(p, x, z)
            for r in range(0, ROWS):
                for c in range(0, COLS):
                    l: const = LV(c, r)
                    if l < 1:
                        continue
                    x0: const = c * CELL
                    x1: const = x0 + CELL
                    z0: const = r * CELL
                    z1: const = z0 + CELL
                    ht: const = lambda x, z: HB if l == 1 else rh(x, z)
                    quad(
                        Gt,
                        [
                            [x0, ht(x0, z0), z0],
                            [x1, ht(x1, z0), z0],
                            [x1, ht(x1, z1), z1],
                            [x0, ht(x0, z1), z1],
                        ],
                        [0, 1, 0],
                        lambda v: [v[0] / K, v[2] / K],
                    )
                    for [dx, dy] in dirs:
                        nl: const = LV(c + dx, r + dy)
                        if nl == l:
                            continue
                        if (l == 1 and nl == 2) and canCross(h, c, r, c + dx, r + dy):
                            continue
                        if l == 2 and (nl == 1 or canCross(h, c, r, c + dx, r + dy)):
                            continue
                        a: let
                        b: let
                        if dx == 1:
                            a = [x1, z0]
                            b = [x1, z1]
                        elif dx == -1:
                            a = [x0, z0]
                            b = [x0, z1]
                        elif dy == 1:
                            a = [x0, z1]
                            b = [x1, z1]
                        else:
                            a = [x0, z0]
                            b = [x1, z0]
                        ha: const = ht(a[0], a[1])
                        hb: const = ht(b[0], b[1])
                        if ha < 0.2 and hb < 0.2:
                            continue
                        quad(
                            Gs,
                            [[a[0], 0, a[1]], [b[0], 0, b[1]], [b[0], hb, b[1]], [a[0], ha, a[1]]],
                            [dx, 0, dy],
                            lambda v: [(v[0] + v[2]) / K, v[1] / K],
                        )
                        mx: const = (a[0] + b[0]) / 2
                        mz: const = (a[1] + b[1]) / 2
                        if l == 1:
                            rim: const = boxM(5 if dx else CELL + 5, 6, CELL + 5 if dx else 5, MT.rail)
                            rim.position.set(mx - dx * 2.5, HB + 3, mz - dy * 2.5)
                            holeGroup.add(rim)
                        else:
                            g: const = construct(THREE.Group)
                            g.position.set(mx - dx * 1.5, (ha + hb) / 2 + 2.5, mz - dy * 1.5)
                            g.rotation.y = -Math.atan2(p.dy, p.dx)
                            rail: const = boxM(CELL + 1, 7, 5, MT.rail)
                            rail.rotation.z = Math.atan(HB / p.len)
                            g.add(rail)
                            holeGroup.add(g)
            holeGroup.add(GM(Gt, MT.carpet), GM(Gs, MT.rail))
            with scope():
                L: const = p.len
                Wd: const = (p.h if Math.abs(p.dx) > 0.5 else p.w) - 6
                g: const = construct(THREE.Group)
                g.position.set(p.x + p.w / 2, 0, p.y + p.h / 2)
                g.rotation.y = -Math.atan2(p.dy, p.dx)
                tx: const = MT.arrow.map.clone()
                tx.needsUpdate = True
                tx.repeat.set(2, 1)
                pm: const = construct(
                    THREE.MeshStandardMaterial,
                    {"map": tx, "transparent": True, "opacity": 0.35, "roughness": 0.6},
                )
                pl: const = construct(
                    THREE.Mesh, construct(THREE.PlaneGeometry, L, Wd).rotateX(-Math.PI / 2), pm
                )
                pl.rotation.z = Math.atan(HB / L)
                pl.position.y = HB / 2 + 0.25
                g.add(pl)
                holeGroup.add(g)
        key: const = lambda c, r: (r + 10) * 80 + (c + 10)
        covered: const = construct(Set)
        land: const = construct(Set)
        for [c, r] in h.reserve or []:
            covered.add(key(c, r))
        for r in range(-3, ROWS + 3):
            for c in range(-3, COLS + 3):
                nr: let = False
                for dy in count_while(-2, lambda: dy <= 2 and (not nr), lambda: increment(dy)):
                    for dx in range(-2, 2 + 1):
                        if F(c + dx, r + dy):
                            nr = True
                            break
                if nr:
                    land.add(key(c, r))
        for run in h.obRuns or []:
            for [oc, kw__or] in run.out:
                for k in range(0, 4):
                    land.delete(key(oc + run.nx * k, kw__or + run.ny * k))
                    covered.add(key(oc + run.nx * k, kw__or + run.ny * k))
        for [c, r] in h.reserve or []:
            land.add(key(c, r))
        isL: const = lambda c, r: (F(c, r) or land.has(key(c, r))) or not covered.has(key(c, r))
        with scope():
            Gt: const = GB()
            Gs: const = GB()
            TOP: const = -0.3
            BOT: const = -16
            for r in range(-18, ROWS + 18):
                for c in range(-18, COLS + 18):
                    if not isL(c, r):
                        continue
                    x0: const = c * CELL
                    x1: const = x0 + CELL
                    z0: const = r * CELL
                    z1: const = z0 + CELL
                    quad(
                        Gt,
                        [[x0, TOP, z0], [x1, TOP, z0], [x1, TOP, z1], [x0, TOP, z1]],
                        [0, 1, 0],
                        lambda v: [v[0] / 150, v[2] / 150],
                    )
                    for [dx, dy] in [[1, 0], [-1, 0], [0, 1], [0, -1]]:
                        if isL(c + dx, r + dy):
                            continue
                        a: let
                        b: let
                        if dx == 1:
                            a = [x1, z0]
                            b = [x1, z1]
                        elif dx == -1:
                            a = [x0, z0]
                            b = [x0, z1]
                        elif dy == 1:
                            a = [x0, z1]
                            b = [x1, z1]
                        else:
                            a = [x0, z0]
                            b = [x1, z0]
                        quad(
                            Gs,
                            [[a[0], BOT, a[1]], [b[0], BOT, b[1]], [b[0], TOP, b[1]], [a[0], TOP, a[1]]],
                            [dx, 0, dy],
                            lambda v: [(v[0] + v[2]) / 60, v[1] / 60],
                        )
            lt: const = GM(Gt, MT.dirtT)
            lt.castShadow = False
            holeGroup.add(lt, GM(Gs, MT.rockT))
        with scope():
            op: const = h.open or construct(Set)
            pcs: const = []
            for r in range(0, ROWS):
                for c in range(0, COLS):
                    if LV(c, r) != 0:
                        continue
                    for [dx, dy] in [[1, 0], [-1, 0], [0, 1], [0, -1]]:
                        nc: const = c + dx
                        nr: const = r + dy
                        if F(nc, nr):
                            continue
                        ek: const = (
                            "h" + c + "," + (r + 1 if dy > 0 else r)
                            if dy
                            else "v" + (c + 1 if dx > 0 else c) + "," + r
                        )
                        if op.has(ek):
                            continue

                        def _callback_60(_arg_61):
                            [a, b] = unpack(_arg_61)
                            return a == nc and b == nr

                        if (h.reserve or []).some(_callback_60):
                            continue
                        if dy:
                            pcs.push(
                                {
                                    "o": "h",
                                    "l": (r + 1 if dy > 0 else r) * CELL,
                                    "a": c * CELL,
                                    "b": (c + 1) * CELL,
                                    "n": dy,
                                }
                            )
                        else:
                            pcs.push(
                                {
                                    "o": "v",
                                    "l": (c + 1 if dx > 0 else c) * CELL,
                                    "a": r * CELL,
                                    "b": (r + 1) * CELL,
                                    "n": dx,
                                }
                            )
            pcs.sort(
                lambda p, q: -1 if p.o < q.o else 1 if p.o > q.o else (p.l - q.l or p.n - q.n) or p.a - q.a
            )
            runs: const = []
            for p in pcs:
                L: const = runs[runs.length - 1]
                if (((L and L.o == p.o) and L.l == p.l) and L.n == p.n) and Math.abs(L.b - p.a) < 0.1:
                    L.b = p.b
                else:
                    runs.push(Object.assign({}, p))
            rim(h, runs, table)
        if h.sig.includes("honey"):
            honeyBanks(h, rnd)
        else:
            setTable(h, table, rnd, covered, key, F)
        with scope():
            tc: const = Math.floor(h.tee.x / CELL)
            tr: const = Math.floor(h.tee.y / CELL)
            C: const = [
                [0, -1],
                [-1, 0],
                [1, 0],
                [-1, -1],
                [1, -1],
                [0, 1],
                [-1, 1],
                [1, 1],
                [0, -2],
                [-2, 0],
                [2, 0],
            ]
            at: let = None
            for [dx, dy] in C:
                c: const = tc + dx
                r: const = tr + dy
                if (not F(c, r) and land.has(key(c, r))) and (not covered.has(key(c, r))):
                    at = [c, r]
                    break
            if at:
                covered.add(key(at[0], at[1]))

                def _callback_62(g, w, hh):
                    gr: const = g.createLinearGradient(0, 0, 0, hh)
                    gr.addColorStop(0, "#b07a46")
                    gr.addColorStop(1, "#8a5a30")
                    g.fillStyle = gr
                    rrect(g, 4, 4, w - 8, hh - 8, 22)
                    g.fill()
                    g.strokeStyle = "rgba(70,40,15,.45)"
                    g.lineWidth = 2
                    for y in range(40, hh - 20, 38):
                        g.beginPath()
                        g.moveTo(16, y)
                        g.lineTo(w - 16, y + 3)
                        g.stroke()
                    g.strokeStyle = "#5a3416"
                    g.lineWidth = 8
                    rrect(g, 8, 8, w - 16, hh - 16, 18)
                    g.stroke()
                    g.textAlign = "center"
                    g.textBaseline = "middle"
                    g.font = "900 62px sans-serif"
                    g.lineWidth = 9
                    g.strokeStyle = "#3b210c"
                    g.strokeText("HOLE " + (h.idx + 1), w / 2, 74)
                    g.fillStyle = "#fff6dc"
                    g.fillText("HOLE " + (h.idx + 1), w / 2, 74)
                    g.font = "900 54px sans-serif"
                    g.strokeText("PAR " + h.par, w / 2, 146)
                    g.fillStyle = "#ffd23a"
                    g.fillText("PAR " + h.par, w / 2, 146)

                tx: const = mkTex(320, 200, _callback_62)
                sg: const = construct(THREE.Group)
                sg.position.set((at[0] + 0.5) * CELL, 0, (at[1] + 0.5) * CELL)
                for sx in [-15, 15]:
                    po: const = mesh(construct(THREE.CylinderGeometry, 1.6, 1.8, 36, 8), MT.rail)
                    po.position.set(sx, 18, -1.5)
                    sg.add(po)
                bd: const = mesh(
                    construct(THREE.BoxGeometry, 48, 30, 2.4),
                    [
                        MT.rail,
                        MT.rail,
                        MT.rail,
                        MT.rail,
                        construct(THREE.MeshStandardMaterial, {"map": tx, "roughness": 0.7}),
                        MT.rail,
                    ],
                )
                bd.position.y = 34
                bd.rotation.x = -0.32
                sg.add(bd)
                holeGroup.add(sg)
                regFade(sg)
        for z in h.zones:
            sand: const = z.type == "sand"
            cocoa: const = z.type == "chocolate"
            mat: const = (MT.crumb if sand else drinkMap(cocoa or not not z.candy)).clone()
            if sand:
                mat.map = mat.map.clone()
                mat.map.needsUpdate = True
                mat.map.repeat.set(z.w / 60, z.h / 60)
            if cocoa:
                mat.color.set(11959650)
                mat.roughness = 0.28
            cx: const = z.x + z.w / 2
            cy: const = z.y + z.h / 2
            geometry: let
            if isSpill(z):
                points: const = spillOutline(z)
                vertices: const = [0, 0, 0]
                uv: const = [0.5, 0.5]
                indices: const = []
                for [i, p] in points.entries():
                    vertices.push(p.x - cx, 0, p.y - cy)
                    uv.push((p.x - z.x) / z.w, 1 - (p.y - z.y) / z.h)
                    indices.push(0, (i + 1) % points.length + 1, i + 1)
                geometry = construct(THREE.BufferGeometry)
                geometry.setAttribute("position", construct(THREE.Float32BufferAttribute, vertices, 3))
                geometry.setAttribute("uv", construct(THREE.Float32BufferAttribute, uv, 2))
                geometry.setIndex(indices)
                geometry.computeVertexNormals()
                rim: const = construct(
                    THREE.Mesh,
                    geometry,
                    construct(
                        THREE.MeshStandardMaterial,
                        {
                            "color": 12358231
                            if sand
                            else 5450007
                            if cocoa
                            else 13544064
                            if z.candy
                            else 14379278,
                            "roughness": 0.94 if sand else 0.36,
                        },
                    ),
                )
                rim.position.set(cx, 0.33, cy)
                rim.receiveShadow = True
                holeGroup.add(rim)
            else:
                geometry = construct(THREE.PlaneGeometry, z.w, z.h).rotateX(-Math.PI / 2)
            m: const = construct(THREE.Mesh, geometry, mat)
            m.position.set(cx, 0.4, cy)
            if isSpill(z):
                m.scale.set(0.98, 1, 0.98)
            m.receiveShadow = True
            holeGroup.add(m)
            if sand:
                for i in range(0, 8):
                    x: const = z.x + rnd() * z.w
                    y: const = z.y + rnd() * z.h
                    if not inZone(z, x, y):
                        continue
                    b: const = boxM(
                        3 + rnd() * 5,
                        2.5,
                        3 + rnd() * 5,
                        [
                            MT.crackerSide,
                            MT.crackerSide,
                            MT.cracker,
                            MT.crackerSide,
                            MT.crackerSide,
                            MT.crackerSide,
                        ],
                    )
                    b.position.set(x, 1.4, y)
                    b.rotation.set(rnd() * 0.5, rnd() * 6.28, rnd() * 0.5)
                    holeGroup.add(b)
        for p in h.boosts:
            horiz: const = Math.abs(p.dx) > 0.5
            L: const = p.w if horiz else p.h
            Wd: const = p.h if horiz else p.w
            tx: const = MT.arrow.map.clone()
            tx.needsUpdate = True
            tx.repeat.set(L / 32, 1)
            mat: const = MT.arrow.clone()
            mat.map = tx
            g: const = construct(THREE.Group)
            g.position.set(p.x + p.w / 2, 0.5, p.y + p.h / 2)
            g.add(construct(THREE.Mesh, construct(THREE.PlaneGeometry, L, Wd).rotateX(-Math.PI / 2), mat))
            g.rotation.y = -Math.atan2(p.dy, p.dx)
            holeGroup.add(g)
            boostTex.push(tx)
        bk: const = ["grape", "tomato", "orange"]

        def _callback_63(b, i):
            g: const = construct(THREE.Group)
            g.position.set(b.x, 0, b.y)
            if b.k == "post":
                if i % 2 == 0:
                    c: const = mesh(
                        construct(THREE.CylinderGeometry, b.r, b.r, 34, 20), [MT.can, MT.alu, MT.alu]
                    )
                    c.position.y = 17
                    g.add(c)
                else:
                    at(g, berries("apple", b.r), 0, b.r, 0)
            else:
                at(g, berries(["blue", "apple", "orange"][i % 3], b.r), 0, b.r, 0).rotation.x = 0.35
            holeGroup.add(g)
            regFade(g)
            bump3.push({"g": g, "p": 0})

        h.bumpers.forEach(_callback_63)
        for m in h.mills:
            g: const = construct(THREE.Group)
            g.position.set(m.x, 0, m.y)
            a: const = m.arm
            hub: const = mesh(construct(THREE.CylinderGeometry, 5, 5.5, 14, 14), MT.hub)
            hub.position.y = 7
            g.add(hub)
            sp: const = construct(THREE.Group)
            blade: const = boxM(a * 1.3, 2.4, 9, MT.steel)
            blade.position.set(a * 0.25, 11, 0)
            spine: const = boxM(a * 1.3, 3.5, 1.6, MT.steel)
            spine.position.set(a * 0.25, 12, -4.4)
            hd: const = boxM(a * 0.7, 5, 6.5, MT.handle)
            hd.position.set(-a * 0.65, 11, 0)
            sp.add(blade, spine, hd)
            g.add(sp)
            mills3.push({"g": sp, "m": m})
            holeGroup.add(g)
            regFade(g)

        def _callback_64(p, pi):
            mStraw: const = MT.strawC[pi % PIPECOL.length]
            mMouth: const = MT.mouthC[pi % PIPECOL.length]
            top: const = 110
            A: const = construct(THREE.Vector3, p.ax, 1, p.ay)
            B: const = construct(THREE.Vector3, p.bx, 1, p.by)
            M: const = construct(THREE.Vector3, p.wx, top, p.wy)
            curve: const = construct(
                THREE.CatmullRomCurve3,
                [
                    A,
                    construct(THREE.Vector3, p.ax - p.dx * 6, top * 0.55, p.ay - p.dy * 6),
                    construct(THREE.Vector3, (p.ax + p.wx) / 2, top * 0.95, (p.ay + p.wy) / 2),
                    M,
                    construct(THREE.Vector3, (p.bx + p.wx) / 2, top * 0.95, (p.by + p.wy) / 2),
                    construct(THREE.Vector3, p.bx + p.dx * 6, top * 0.55, p.by + p.dy * 6),
                    B,
                ],
            )
            pipeCurves.push(curve)
            tube: const = mesh(construct(THREE.TubeGeometry, curve, 64, 7.5, 12, False), mStraw)
            holeGroup.add(tube)
            curve.sleeve = mStraw.clone()
            tube.material = curve.sleeve
            curve.rib = mMouth.clone()
            curve.rib.transparent = True
            curve.rib.depthWrite = False
            curve.samples = curve.getPoints(36)
            for t in [0.12, 0.18, 0.36, 0.42, 0.58, 0.64, 0.82, 0.88]:
                collar: const = mesh(construct(THREE.TorusGeometry, 7.6, 1.25, 6, 18), curve.rib)
                collar.position.copy(curve.getPoint(t))
                collar.quaternion.setFromUnitVectors(construct(THREE.Vector3, 0, 0, 1), curve.getTangent(t))
                holeGroup.add(collar)
            for [x, z, exit] in [[p.ax, p.ay, 0], [p.bx, p.by, 1]]:
                ring: const = mesh(
                    construct(THREE.TorusGeometry, p.r + 1, 3.2, 10, 28).rotateX(Math.PI / 2), mMouth
                )
                ring.position.set(x, 1.4, z)
                holeGroup.add(ring)
                hole2: const = construct(
                    THREE.Mesh, construct(THREE.CircleGeometry, p.r, 24).rotateX(-Math.PI / 2), MT.cup
                )
                hole2.position.set(x, 0.5, z)
                holeGroup.add(hole2)
                if exit:
                    ar: const = mesh(construct(THREE.ConeGeometry, 5, 9, 10).rotateZ(-Math.PI / 2), mMouth)
                    g: const = construct(THREE.Group)
                    g.position.set(x + p.dx * (p.r + 12), 2, z + p.dy * (p.r + 12))
                    g.rotation.y = -Math.atan2(p.dy, p.dx)
                    ar.rotation.x = 0
                    g.add(ar)
                    holeGroup.add(g)

        h.pipes.forEach(_callback_64)

        def _callback_65(k):
            L: const = k.w if Math.abs(k.dx) > 0.5 else k.h
            Wd: const = k.h if Math.abs(k.dx) > 0.5 else k.w
            g: const = construct(THREE.Group)
            g.position.set(k.x + k.w / 2, 0, k.y + k.h / 2)
            g.rotation.y = -Math.atan2(k.dy, k.dx)
            sh: const = construct(THREE.Shape)
            sh.moveTo(-L / 2, 0)
            sh.lineTo(L / 2, 0)
            sh.lineTo(L / 2, 9)
            sh.closePath()
            geo: const = construct(THREE.ExtrudeGeometry, sh, {"depth": Wd - 2, "bevelEnabled": False})
            geo.translate(0, 0, -(Wd - 2) / 2)
            wedge: const = mesh(geo, [MT.cracker, MT.crackerSide])
            g.add(wedge)
            holeGroup.add(g)
            regFade(g)

        h.kickers.forEach(_callback_65)

        def _callback_66(z):
            tx: const = T.tray.clone()
            tx.needsUpdate = True
            along: const = Math.abs(z.ax) > Math.abs(z.ay)
            tx.repeat.set(z.w / 40 if along else z.h / 40, 1)
            slopeTex.push(tx)
            mat: const = MT.tray.clone()
            mat.map = tx
            g: const = construct(THREE.Group)
            g.position.set(z.x + z.w / 2, 0.6, z.y + z.h / 2)
            g.rotation.y = -Math.atan2(z.ay, z.ax)
            Lx: const = z.w if along else z.h
            Lz: const = z.h if along else z.w
            pl: const = construct(
                THREE.Mesh, construct(THREE.PlaneGeometry, Lx, Lz).rotateX(-Math.PI / 2), mat
            )
            pl.receiveShadow = True
            pl.rotation.z = -0.05
            pl.position.y = Lx * 0.025
            g.add(pl)
            lip: const = boxM(3, 4, Lz, MT.steel)
            lip.position.set(Lx / 2 - 1.5, 2, 0)
            g.add(lip)
            holeGroup.add(g)

        h.slopes.forEach(_callback_66)

        def _callback_67(s):
            d: const = mesh(
                construct(THREE.CylinderGeometry, s.r, s.r + 1, 2.2, 40), [MT.cream, MT.spin, MT.cream]
            )
            d.position.set(s.x, 1.1, s.y)
            holeGroup.add(d)
            kn: const = mesh(construct(THREE.CylinderGeometry, 4, 4, 3, 12), MT.icing)
            kn.position.set(s.x, 2.8, s.y)
            holeGroup.add(kn)
            spin3.push({"m": d, "s": s})

        h.spinners.forEach(_callback_67)

        def _callback_68(gt):
            hx: const = gt.ha if gt.lx else gt.hb
            hy: const = gt.hb if gt.lx else gt.ha
            top: const = MT.choco.clone()
            top.map = T.choco.clone()
            top.map.needsUpdate = True
            top.map.repeat.set(2 * hx / 36 if gt.lx else 1, 1 if gt.lx else 2 * hy / 36)
            b: const = boxM(
                2 * hx,
                16,
                2 * hy,
                [MT.chocoSide, MT.chocoSide, top, MT.chocoSide, MT.chocoSide, MT.chocoSide],
            )
            b.position.y = 8
            holeGroup.add(b)
            gates3.push({"m": b, "g": gt})
            regFade(b)

        h.gates.forEach(_callback_68)

        def _callback_69(k):
            g: const = construct(THREE.Group)
            g.rotation.y = -Math.atan2(-k.lx, k.ly)
            wheel: const = construct(THREE.Group)
            wheel.position.y = k.r
            g.add(wheel)
            sandwich(wheel, k.r)
            holeGroup.add(g)
            regFade(g)
            cookies3.push({"g": g, "wheel": wheel, "k": k})

        (h.cookies or []).forEach(_callback_69)
        jaw3 = None
        if h.jaw:
            buildJaw(h.jaw)
        if h.shortcut:
            S: const = h.shortcut
            ch0: const = hAt(h, h.cup.x, h.cup.y)
            pd: const = construct(
                THREE.Mesh, construct(THREE.CircleGeometry, S.r + 4, 32).rotateX(-Math.PI / 2), MT.pad
            )
            pd.position.set(S.x, 0.45, S.y)
            holeGroup.add(pd)
            v: const = construct(THREE.Group)
            aerostat(v)
            P: const = lambda x, y, z: construct(THREE.Vector3, x, y, z)
            scut = {
                "v": v,
                "curve": construct(
                    THREE.CatmullRomCurve3,
                    [
                        P(S.x, 62, S.y),
                        P(S.x, 14, S.y),
                        P(S.x, 80, S.y),
                        P((S.x + h.cup.x) / 2, 190, (S.y + h.cup.y) / 2),
                        P(h.cup.x, 90, h.cup.y),
                        P(h.cup.x, ch0 + 14, h.cup.y),
                    ],
                ),
                "pick": 0.2,
            }
            p0: const = scut.curve.getPoint(0)
            v.position.copy(p0)
            holeGroup.add(v)
            regFade(v)

        def _callback_70(k):
            g: const = construct(THREE.Group)
            g.position.set(k.x, 0, k.y)
            g.rotation.y = -Math.atan2(k.uy, k.ux)
            W2: const = 2 * k.half
            plate: const = boxM(30, 0.8, W2, MT.chrome)
            plate.position.y = 0.4
            plate.castShadow = False
            g.add(plate)
            for so in k.slots:
                sl: const = boxM(4.2, 0.3, W2 - 4, MT.chromeDark)
                sl.position.set(so, 0.85, 0)
                g.add(sl)
            side: const = 1 if rnd() < 0.5 else -1
            body: const = construct(THREE.Group)
            for e in [-1, 1]:
                end: const = construct(THREE.Group)
                end.position.z = e * (k.half + 10)
                big: const = e == side
                hh: const = 20 if big else 14
                bx: const = boxM(34, hh, 16, MT.chrome)
                bx.position.y = hh / 2
                rl: const = mesh(
                    construct(THREE.CylinderGeometry, 8, 8, 34, 18).rotateZ(Math.PI / 2), MT.chrome
                )
                rl.scale.set(1, 0.45, 1)
                rl.position.y = hh
                end.add(bx, rl)
                for so in k.slots:
                    sl: const = boxM(4.2, 1, 12, MT.chromeDark)
                    sl.position.set(so, hh + 3.4, 0)
                    end.add(sl)
                ft: const = boxM(36, 2.4, 18, MT.chromeDark)
                ft.position.y = 1.2
                end.add(ft)
                if big:
                    slot: const = boxM(3, 12, 1.2, MT.chromeDark)
                    slot.position.set(8, hh * 0.55, e * 8.4)
                    lever: const = boxM(8, 4, 4, MT.chromeDark)
                    lever.position.set(8, hh * 0.75, e * 10)
                    dial: const = mesh(
                        construct(THREE.CylinderGeometry, 3.4, 3.4, 2, 16).rotateX(Math.PI / 2),
                        MT.chromeDark,
                    )
                    dial.position.set(-9, hh * 0.5, e * 8.6)
                    end.add(slot, lever, dial)
                body.add(end)
            g.add(body)

            def _callback_71(so):
                s3: const = at(g, construct(THREE.Group), so, -16, 0)
                count: const = Math.ceil(W2 / 45)
                for j in range(0, count):
                    s: const = at(s3, loafSlice(True), 0, 0, (j - (count - 1) / 2) * W2 / count)
                    s.scale.set((W2 / count - 1) / 57, 0.51, 0.67)
                    s.rotation.y = Math.PI / 2
                return s3

            slices: const = k.slots.map(_callback_71)
            holeGroup.add(g)
            regFade(body)
            toast3.push({"k": k, "slices": slices})

        (h.toasters or []).forEach(_callback_70)

        def _callback_72(c, i):
            d: const = peppermint(c.r - 1.5, c.col)
            d.position.set(c.x, -6, c.y)
            d.rotation.y = i * 1.3
            d.castShadow = False
            holeGroup.add(d)
            candy3.push({"m": d, "c": c, "dy": i % 4 * 0.06})

        (h.candies or []).forEach(_callback_72)
        h.bears.forEach(buildDen)

        def _callback_73(w):
            g: const = construct(THREE.Group)
            g.position.set(w.bx, 0, w.by)
            g.rotation.y = -Math.atan2(w.ny, w.nx)
            jar: const = mesh(construct(THREE.CylinderGeometry, 15, 16, 22, 20), MT.jar)
            jar.position.set(-CELL * 0.5, 11, 0)
            g.add(jar)
            lid: const = construct(THREE.Mesh, construct(THREE.CircleGeometry, 8, 20), MT.caveDark)
            lid.rotation.y = Math.PI / 2
            lid.position.set(-CELL * 0.5 + 16.2, 9, 0)
            g.add(lid)
            m: const = gummy(g, w)
            holeGroup.add(g)
            regFade(g)
            worms3.push({"g": g, "m": m, "w": w})

        (h.worms or []).forEach(_callback_73)
        if h.holeWarp:
            w: const = h.holeWarp
            ch1: const = hAt(h, w.bx, w.by)
            ring: const = mesh(
                construct(THREE.TorusGeometry, CUPR + 1, 3, 10, 28).rotateX(Math.PI / 2), MT.hwRing
            )
            ring.position.set(w.ax, 1.4, w.ay)
            holeGroup.add(ring)
            hl: const = construct(
                THREE.Mesh, construct(THREE.CircleGeometry, CUPR, 24).rotateX(-Math.PI / 2), MT.cup
            )
            hl.position.set(w.ax, 0.5, w.ay)
            holeGroup.add(hl)
            mound: const = mesh(
                construct(THREE.TorusGeometry, CUPR + 1.5, 3.4, 8, 24).rotateX(Math.PI / 2), MT.dirt
            )
            mound.scale.y = 0.7
            mound.position.set(w.bx, ch1 + 1.2, w.by)
            holeGroup.add(mound)
            ex: const = construct(
                THREE.Mesh, construct(THREE.CircleGeometry, CUPR, 24).rotateX(-Math.PI / 2), MT.cup
            )
            ex.position.set(w.bx, ch1 + 0.5, w.by)
            holeGroup.add(ex)
            for i in range(0, 6):
                a: const = i / 6 * Math.PI * 2 + 0.4
                cr: const = sph(1.6 + Math.random() * 1.2, MT.dirt, 6)
                cr.position.set(w.bx + Math.cos(a) * (CUPR + 6), ch1 + 0.8, w.by + Math.sin(a) * (CUPR + 6))
                holeGroup.add(cr)
            while pipeCurves.length <= h.pipes.length:
                pipeCurves.push(None)
            sign: const = construct(THREE.Group)
            sign.position.set(w.ax + 14, 0, w.ay - 14)
            post: const = mesh(construct(THREE.CylinderGeometry, 0.8, 0.8, 22, 6), MT.white)
            post.position.y = 11
            fl: const = mesh(construct(THREE.PlaneGeometry, 14, 9).translate(7, 0, 0), MT.hwRing)
            fl.position.y = 19
            sign.add(post, fl)
            holeGroup.add(sign)
        if h.well:
            ch0: const = hAt(h, h.cup.x, h.cup.y)
            d: const = construct(
                THREE.Mesh,
                construct(THREE.PlaneGeometry, h.well.r * 2.1, h.well.r * 2.1).rotateX(-Math.PI / 2),
                MT.funnel if h.well.s > 0 else MT.crown,
            )
            d.position.set(h.cup.x, ch0 + 0.22, h.cup.y)
            holeGroup.add(d)
        if h.tunnel:
            tn: const = h.tunnel
            g: const = construct(THREE.Group)
            g.position.set(tn.x, 0, tn.y)
            g.rotation.y = -Math.atan2(tn.uy, tn.ux)
            geo: const = construct(
                THREE.CylinderGeometry, tn.half + 3, tn.half + 3, tn.len, 24, 1, True, 0, Math.PI
            )
            geo.rotateZ(Math.PI / 2)
            sh: const = mesh(
                geo,
                construct(
                    THREE.MeshStandardMaterial, {"map": T.bread, "roughness": 0.9, "side": THREE.DoubleSide}
                ),
            )
            sh.scale.y = 0.8
            g.add(sh)
            for e in [-1, 1]:
                rim: const = mesh(
                    construct(THREE.TorusGeometry, tn.half + 3, 2.5, 8, 24, Math.PI).rotateY(Math.PI / 2),
                    MT.crumb,
                )
                rim.position.x = e * tn.len / 2
                rim.scale.y = 0.8
                g.add(rim)
            holeGroup.add(g)
            regFade(g)
            if tunnelCoversGimmick(h, tn):
                # regFade cloned the shared rim materials. Keep the tunnel translucent
                # even when no ball or cup ray hits it.
                for material in fades[g.userData.fi].mats:
                    material.transparent = True
                    material.depthWrite = False
                    material.opacity = 0.32
                    material.side = THREE.FrontSide
        for run in h.obRuns or []:
            len: const = Math.hypot(run.x1 - run.x0, run.y1 - run.y0)
            mx: const = (run.x0 + run.x1) / 2
            mz: const = (run.y0 + run.y1) / 2
            g: const = construct(THREE.Group)
            g.position.set(mx, 0, mz)
            g.rotation.y = -Math.atan2(run.y1 - run.y0, run.x1 - run.x0)
            tp: const = construct(
                THREE.Mesh,
                construct(THREE.PlaneGeometry, len, 5).rotateX(-Math.PI / 2),
                construct(THREE.MeshStandardMaterial, {"color": 14689850, "roughness": 0.6}),
            )
            tp.position.y = 0.45
            tp.receiveShadow = True
            g.add(tp)
            holeGroup.add(g)
            for e in [0, 1]:
                sx: const = run.x1 if e else run.x0
                sz: const = run.y1 if e else run.y0
                st: const = construct(THREE.Group)
                st.position.set(sx + run.nx * 9, 0, sz + run.ny * 9)
                post: const = mesh(construct(THREE.CylinderGeometry, 1.6, 1.6, 30, 8), MT.white)
                post.position.y = 15
                cap: const = mesh(construct(THREE.CylinderGeometry, 1.8, 1.8, 6, 8), MT.flag)
                cap.position.y = 29
                st.add(post, cap)
                holeGroup.add(st)
            lbl: const = construct(
                THREE.Mesh, construct(THREE.PlaneGeometry, 22, 11).rotateX(-Math.PI / 2), MT.ob
            )
            lbl.position.set(mx + run.nx * 20, 0.5, mz + run.ny * 20)
            lbl.rotation.y = -Math.atan2(run.y1 - run.y0, run.x1 - run.x0)
            holeGroup.add(lbl)
        th: const = hAt(h, h.tee.x, h.tee.y)
        ch: const = hAt(h, h.cup.x, h.cup.y)
        tee: const = mesh(construct(THREE.CylinderGeometry, 11, 11, 0.7, 24), MT.tee)
        tee.position.set(h.tee.x, th + 0.4, h.tee.y)
        holeGroup.add(tee)
        star: const = construct(
            THREE.Mesh, construct(THREE.PlaneGeometry, 41, 41).rotateX(-Math.PI / 2), MT.star
        )
        star.position.set(h.cup.x, ch + 0.3, h.cup.y)
        star.receiveShadow = True
        holeGroup.add(star)
        cup: const = construct(THREE.Mesh, construct(THREE.CylinderGeometry, CUPR, CUPR, 0.6, 28), MT.cup)
        cup.position.set(h.cup.x, ch + 0.5, h.cup.y)
        holeGroup.add(cup)
        ring: const = construct(
            THREE.Mesh, construct(THREE.TorusGeometry, CUPR, 1.3, 8, 32).rotateX(Math.PI / 2), MT.white
        )
        ring.position.set(h.cup.x, ch + 0.9, h.cup.y)
        holeGroup.add(ring)
        pole: const = at(holeGroup, construct(THREE.Group), h.cup.x, ch, h.cup.y)
        for i in range(0, 5):
            at(
                pole,
                mesh(
                    construct(THREE.CylinderGeometry, 0.9, 0.97, 11, 12),
                    shade("#d2132a" if i % 2 else "#fff5d8", 0.37),
                ),
                0,
                5.5 + i * 11,
                0,
            )
        at(pole, sph(1.85, shade("#edac45", 0.21), 14), 0, 56, 0)
        cupFlag = at(pole, nylonFlag(h.idx + 1), 0, 42, 0)
        breeze(cupFlag, 0)
        for y in [30, 54]:
            at(pole, mesh(construct(THREE.CylinderGeometry, 1.3, 1.3, 1.6, 12), MT.white), 0, y, 0)
        regFade(pole)
        pole.userData.flag = 1
        focus: const = construct(
            THREE.Mesh,
            construct(THREE.RingGeometry, 14, 16, 40).rotateX(-Math.PI / 2),
            construct(
                THREE.MeshBasicMaterial,
                {"color": 16777215, "transparent": True, "opacity": 0.9, "depthWrite": False},
            ),
        )
        holeGroup.add(focus)
        holeGroup.userData.focus = focus
        holeGroup.userData.fresh = True
        holeGroup.userData.moving = [
            h.toasters,
            h.cookies,
            h.gates,
            h.bears,
            h.worms,
            h.mills,
            h.spinners,
        ].some(lambda a: optional(a).length) or not not h.shortcut or not not h.jaw
        x0: let = 1000000000
        x1: let = -1000000000
        z0: let = 1000000000
        z1: let = -1000000000
        for c in h.cells:
            x0 = Math.min(x0, c.x - CELL)
            x1 = Math.max(x1, c.x + CELL)
            z0 = Math.min(z0, c.y - CELL)
            z1 = Math.max(z1, c.y + CELL)
        bbox = {"x0": x0, "x1": x1, "z0": z0, "z1": z1}
        ctr = {"x": (x0 + x1) / 2, "z": (z0 + z1) / 2}
        camT = {"x": ctr.x, "z": ctr.z}
        zoomT = assign(zoomC, 1)
        ext: const = Math.max(x1 - x0, z1 - z0) / 2 + 130
        sun.position.set(ctr.x - ext * 0.55, ext * 1.7, ctr.z + ext * 0.45)
        sun.target.position.set(ctr.x, 0, ctr.z)
        sc2: const = sun.shadow.camera
        sc2.left = -ext
        sc2.right = ext
        sc2.top = ext
        sc2.bottom = -ext
        sc2.near = 10
        sc2.far = ext * 5
        sc2.updateProjectionMatrix()
        movingSun.position.copy(sun.position)
        movingSun.shadow.camera.copy(sc2)
        setShadowLayers()
        fitCam()

    _ax: const = construct(THREE.Vector3)
    _fr: const = construct(THREE.Ray)
    _tv: const = construct(THREE.Vector3)
    _hit: const = construct(THREE.Vector3)
    pbx: let = 0
    pbz: let = 0

    def fadeHits(x, y, z, cup):
        _tv.set(x, y, z)
        d: const = _tv.distanceTo(camera.position)
        _rc.set(camera.position, _hit.copy(_tv).sub(camera.position).normalize())
        _rc.near = 1
        _rc.far = Math.max(1, d - (2 if cup else R * 0.6))
        for it in _rc.intersectObjects(fadeGroups, True):
            o: let = it.object
            while o and o.userData.fi == undefined:
                o = o.parent
            if o and (not (cup and o.userData.flag)):
                fades[o.userData.fi].t = 0.3 if cup else 0.2

    def update3D(dt, t, S):
        if not holeGroup:
            return
        for tx in boostTex:
            tx.offset.x = -t * 0.9 % 1
        for mm in mills3:
            mm.g.rotation.y = -(mm.m.ph + mm.m.w * t)
        for g in gates3:
            p: const = gatePos(g.g, t)
            g.m.position.x = p.x
            g.m.position.z = p.y
        for wq in worms3:
            flexGummy(wq, t)
        bears3.forEach(lambda v, i: animateDen(v, i, t, S.grab))
        if jaw3:
            lift: const = jawOpen(jaw3.j, t)
            jaw3.hinge.rotation.x = -1.22 * lift
            warning: const = phaseAt(jaw3.j,t) > 0.76
            jaw3.ring.color.setHex(0xE94F32 if lift < 0.45 or (warning and Math.sin(t*22)>0) else 0xFFE590)
        for tq in toast3:
            e: const = toastUp(tq.k, t)
            u: const = ((t + tq.k.ph) % tq.k.P + tq.k.P) % tq.k.P / tq.k.P
            bo: const = Math.sin((u - 0.54) / 0.08 * Math.PI) * 3 if u > 0.54 and u < 0.62 else 0

            def _callback_74(s3, j):
                s3.position.y = -17 + e * (31 + j * 1.5) + bo
                s3.rotation.z = (-0.13 if j else 0.13) * e

            tq.slices.forEach(_callback_74)
        for cq in candy3:
            e: const = candyUp(cq.c, t)
            cq.m.position.y = -6 + e * 7.6 + cq.dy + (Math.sin(t * 3 + cq.c.col) * 0.25 if e > 0.99 else 0)
        if seaTex:
            seaTex.offset.x = t * 0.006 % 1
            seaTex.offset.y = t * 0.004 % 1
        for tx in riverTex:
            tx.offset.x = t * 0.05 % 1
        for i in count_while(splashes.length - 1, lambda: i >= 0, lambda: decrement(i)):
            sp: const = splashes[i]
            sp.t += dt
            u: const = sp.t / 0.7
            if u >= 1:
                holeGroup.remove(sp.g)
                splashes.splice(i, 1)
                continue
            sp.ring.scale.setScalar(1 + u * 3.2)
            sp.ring.material.opacity = 0.85 * (1 - u)

            def _callback_75(d, j):
                a: const = j / sp.drops.length * 6.28
                d.position.set(
                    Math.cos(a) * u * 16,
                    Math.sin(u * Math.PI) * 14 * (0.7 + j % 3 * 0.2),
                    Math.sin(a) * u * 16,
                )
                d.visible = u < 0.85

            sp.drops.forEach(_callback_75)
        for bq in bump3:
            if bq.p > 0:
                bq.p = Math.max(0, bq.p - dt * 5)
                bq.g.scale.setScalar(1 + 0.28 * Math.sin(bq.p * Math.PI))
        if scut and (not S.ride):
            scut.v.position.copy(scut.curve.getPoint(0))
            scut.v.position.y += Math.sin(t * 1.6) * 3
        for c in cookies3:
            p: const = gatePos(c.k, t)
            c.g.position.set(p.x, 0, p.y)
            c.wheel.rotation.x = c.k.amp * Math.sin(c.k.ph + c.k.w * t) / c.k.r
        for sp in spin3:
            sp.m.rotation.y = -(sp.s.ph + sp.s.w * t)
        for tx in slopeTex:
            tx.offset.x = -t * 0.6 % 1
        if cupFlag:
            breeze(cupFlag, t)
        MT.strawC.forEach(lambda m, i: assign(m.map.offset.x, -t * 0.43 % 1))
        b: const = S.ball
        base: const = hAt(curH, b.x, b.y) if curH else 0
        sc3: let = 1
        by: let = base + R
        if curH and curH.jaw and not b.air:
            j: const = curH.jaw
            by += 2.65 * clamp((j.r + R - Math.hypot(b.x-j.x,b.y-j.y))/R,0,1)
        if S.state == "sunk":
            sc3 = Math.max(0.01, 1 - S.sinkT / 0.4)
            by = base + R * sc3 - S.sinkT * 8
        if b.air:
            u: const = b.airT / b.air
            by += 4 * (b.airH or 10) * u * (1 - u)
            if b.toastFlight:
                by -= 15 * u * u
        elif b.spawnTime != None and t < b.spawnTime + 0.35:
            spawn: const = easeBear((t - b.spawnTime) / 0.35)
            sc3 = spawn
            by += 16 * Math.sin(spawn * Math.PI)
        if (((S.heavy and curH) and (not b.air)) and (not S.grab)) and (not S.warp):
            surface: const = zoneAt(curH, b.x, b.y)
            if surface == "sand":
                by -= R * 0.65
            if surface == "chocolate" and b.chocolateWait:
                by -= R * b.chocolateWait * DT
        bx3: let = b.x
        bz3: let = b.y
        if S.grab and bears3[S.grab.i]:
            den: const = bears3[S.grab.i]
            wp: const = construct(THREE.Vector3)
            den.paw.getWorldPosition(wp)
            u: const = S.grab.t / S.grab.d
            lift: const = easeBear((u - 0.18) / 0.05)
            out: const = easeBear((u - 0.68) / 0.32)
            bx3 = b.x + (wp.x - b.x) * lift
            bz3 = b.y + (wp.z - b.y) * lift
            by = R + lift * (wp.y - 5 - R)
            sc3 = 1 - easeBear((u - 0.47) / 0.12)
            if u > 0.66:
                bx3 = curH.tee.x
                bz3 = curH.tee.y
                by = R + Math.abs(Math.sin(out * Math.PI * 2)) * (1 - out) * 28
                sc3 = easeBear((u - 0.66) / 0.09)
        if S.ride and scut:
            u: const = Math.min(1, S.ride.t / S.ride.d)
            q: const = scut.curve.getPoint(u)
            scut.v.position.copy(q)
            if u >= scut.pick:
                bx3 = q.x
                by = q.y + R
                bz3 = q.z
        if S.warp and pipeCurves[S.warp.i]:
            q: const = pipeCurves[S.warp.i].getPoint(Math.min(1, S.warp.t / S.warp.d))
            bx3 = q.x
            by = q.y + R
            bz3 = q.z
        elif ((S.warp and curH) and curH.holeWarp) and S.warp.i == curH.pipes.length:
            w: const = curH.holeWarp
            u: const = Math.min(1, S.warp.t / S.warp.d)
            if u < 0.3:
                k: const = u / 0.3
                bx3 = w.ax
                bz3 = w.ay
                sc3 = Math.max(0.01, 1 - k * 0.6)
                by = R - k * 14
            elif u < 0.8:
                bx3 = w.bx
                bz3 = w.by
                sc3 = 0.01
                by = -30
            else:
                k: const = (u - 0.8) / 0.2
                hb: const = hAt(curH, w.bx, w.by)
                bx3 = w.bx
                bz3 = w.by
                by = hb - R + k * 2 * R + Math.sin(k * Math.PI) * 10
        ballMesh.position.set(bx3, by, bz3)
        ballMesh.scale.setScalar(sc3 * 1.17)
        focus: const = holeGroup.userData.focus
        focus.visible = S.state == "play" and (not S.aim)
        focus.position.set(bx3, base + 1.2, bz3)
        focus.scale.setScalar(1 + 0.13 * Math.sin(t * 4))
        dx: const = b.x - pbx
        dz: const = b.y - pbz
        s: const = Math.hypot(dx, dz)
        if s > 0.001 and s < 30:
            _ax.set(dz, 0, -dx).normalize()
            ballMesh.rotateOnWorldAxis(_ax, s / R)
        pbx = b.x
        pbz = b.y
        A: const = S.aim
        sw: const = S.swing
        aimGrp.visible = not not A and (not sw)
        dotPts.visible = False
        if A and (not sw):
            L: const = 14 + A.p * 76
            aimGrp.position.set(b.x, base, b.y)
            aimGrp.rotation.y = -A.ang
            aimBar.scale.x = L
            aimBar.position.x = R + 4 + L / 2
            aimCone.position.x = R + 4 + L + 4
            aimBar.material.color.setHex(11012393)
            if S.preview and S.preview.length:
                arr: const = dotPts.geometry.attributes.position.array
                n: let = 0
                for i in count_while(
                    0,
                    lambda: i < S.preview.length and n < 300,
                    lambda: sequence(add_to(i, 2), increment(n)),
                ):
                    arr[n * 3] = S.preview[i]
                    arr[n * 3 + 1] = hAt(curH, S.preview[i], S.preview[i + 1]) + 2
                    arr[n * 3 + 2] = S.preview[i + 1]
                dotPts.geometry.attributes.position.needsUpdate = True
                dotPts.geometry.setDrawRange(0, n)
                dotPts.visible = True
        if sw or A:
            ang: const = sw.ang if sw else A.ang
            d: const = sw.d if sw else R + 3 + A.p * 40
            putter.visible = True
            putter.position.set(
                b.x - Math.cos(ang) * d,
                hAt(curH, b.x - Math.cos(ang) * d, b.y - Math.sin(ang) * d),
                b.y - Math.sin(ang) * d,
            )
            putter.rotation.y = -ang
        else:
            putter.visible = False
        zoomC += (zoomT - zoomC) * Math.min(1, dt * 8)
        tf: const = clamp((zoomC - 1) / 1.1, 0, 1)
        k: const = tf * tf * (3 - 2 * tf)
        tx: const = ctr.x + (b.x - ctr.x) * k if camLocked else camFree.x
        tz: const = ctr.z + (b.y - ctr.z) * k if camLocked else camFree.z
        fl: const = 6 if camLocked else 14
        camT.x += (tx - camT.x) * Math.min(1, dt * fl)
        camT.z += (tz - camT.z) * Math.min(1, dt * fl)
        placeCam(camT.x, camT.z, fitD / zoomC)
        if S.state == "title":
            a: const = 0.34 + 0.04 * Math.sin(t * 0.36)
            d: const = fitD * (1.07 if camera.aspect > 1 else 1.24)
            e: const = 0.86
            camera.position.set(
                ctr.x + d * Math.cos(e) * Math.sin(a),
                d * Math.sin(e),
                ctr.z + d * Math.cos(e) * Math.cos(a),
            )
            camera.lookAt(ctr.x, 0, ctr.z)
            camera.updateMatrixWorld()
        with scope():
            D: const = fitD / zoomC
            scene.fog.near = D * 1.15 + 300
            scene.fog.far = D * 2.8 + 900
        if pipeCurves.length:
            eye: const = camera.position
            ray: const = construct(THREE.Ray)
            point: const = construct(THREE.Vector3)

            def _callback_76(q, x, y, z, r):
                point.set(x, y, z)
                d: const = eye.distanceTo(point)
                ray.set(eye, point.sub(eye).normalize())
                return q.samples.some(
                    lambda v: v.distanceTo(eye) < d - 3 and ray.distanceSqToPoint(v) < r * r
                )

            hides: const = _callback_76
            for q in pipeCurves:
                if q and q.sleeve:
                    c: const = curH.cup
                    dim: const = hides(q, bx3, by, bz3, 15) or hides(
                        q, c.x, hAt(curH, c.x, c.y) + 3, c.y, 17
                    )
                    q.sleeve.opacity += ((0.105 if dim else 0.57) - q.sleeve.opacity) * Math.min(1, dt * 17)
                    q.rib.opacity = Math.min(1, q.sleeve.opacity * 1.9)
        now3D: const = performance.now()
        refresh: const = holeGroup.userData.fresh or lastRenderState != S.state
        lastRenderState = S.state
        if curH:
            if refresh or now3D - lastFadeTime >= 32:
                lastFadeTime = now3D
                for f in fades:
                    f.t = 1
                if S.state != "sunk" and S.state != "title":
                    _cr.setFromMatrixColumn(camera.matrixWorld, 0)
                    fadeHits(bx3, by, bz3)
                    fadeHits(bx3, by + R * 0.9, bz3)
                    fadeHits(bx3 + _cr.x * R * 0.8, by, bz3 + _cr.z * R * 0.8)
                    fadeHits(bx3 - _cr.x * R * 0.8, by, bz3 - _cr.z * R * 0.8)
                with scope():
                    cx: const = curH.cup.x
                    cz: const = curH.cup.y
                    cy: const = hAt(curH, cx, cz)
                    fadeHits(cx, cy + 1, cz, True)
                    fadeHits(cx, cy + 9, cz, True)
                    fadeHits(cx + _cr.x * CUPR, cy + 1, cz + _cr.z * CUPR, True)
                    fadeHits(cx - _cr.x * CUPR, cy + 1, cz - _cr.z * CUPR, True)
            for f in fades:
                o: let = f.o + (f.t - f.o) * Math.min(1, dt * 10)
                if Math.abs(o - f.t) < 0.01:
                    o = f.t
                if o != f.o:
                    f.o = o
                    tr: const = o < 1
                    for m in f.mats:
                        base: const = m.userData.orig or assign(
                            m.userData.orig, [m.opacity, m.transparent, m.depthWrite]
                        )
                        m.opacity = base[0] * o
                        if m.transparent != (tr or base[1]):
                            m.transparent = tr or base[1]
                            m.needsUpdate = True
                        m.depthWrite = base[2] and o > 0.9
        dynamicShadow: const = (
            (not ["play", "title"].includes(S.state) or S.aim) or holeGroup.userData.moving
        ) or S.swing
        if refresh or (dynamicShadow and now3D - lastShadowTime >= 32):
            renderer.shadowMap.needsUpdate = True
            lastShadowTime = now3D
        renderer.render(scene, camera)
        holeGroup.userData.fresh = False

    _ray: const = construct(THREE.Raycaster)
    _nd: const = construct(THREE.Vector2)

    def groundPt(cx, cy, py):
        r: const = stageEl.getBoundingClientRect()
        _nd.set((cx - r.left) / r.width * 2 - 1, -((cy - r.top) / r.height) * 2 + 1)
        _ray.setFromCamera(_nd, camera)
        o: const = _ray.ray.origin
        d: const = _ray.ray.direction
        t: const = ((py or R) - o.y) / d.y
        return {"x": o.x + d.x * t, "y": o.z + d.z * t}

    selectElement: const = lambda s: document.querySelector(s)
    cv: const = selectElement("#cv")
    ov: const = selectElement("#ov")

    def _callback_77():
        resize3D()

    addEventListener("resize", _callback_77)
