"""Python source for the ui browser module. Compile with build.py."""


def browser_module():
    AC: let = None
    snd: let = True

    def pinball(v):
        if not snd:
            return
        try:
            audio()
            t: const = AC.currentTime
            vol: const = Math.min(0.13, 0.05 + v / 3000)
            o: const = AC.createOscillator()
            g: const = AC.createGain()
            o.type = "square"
            o.frequency.setValueAtTime(900, t)
            o.frequency.exponentialRampToValueAtTime(1900, t + 0.05)
            o.frequency.exponentialRampToValueAtTime(1400, t + 0.15)
            g.gain.setValueAtTime(vol, t)
            g.gain.exponentialRampToValueAtTime(0.0001, t + 0.24)
            o.connect(g)
            g.connect(sfxBus)
            o.start(t)
            o.stop(t + 0.25)
            o2: const = AC.createOscillator()
            g2: const = AC.createGain()
            o2.type = "triangle"
            o2.frequency.setValueAtTime(260, t)
            o2.frequency.exponentialRampToValueAtTime(90, t + 0.12)
            g2.gain.setValueAtTime(vol * 1.3, t)
            g2.gain.exponentialRampToValueAtTime(0.0001, t + 0.16)
            o2.connect(g2)
            g2.connect(sfxBus)
            o2.start(t)
            o2.stop(t + 0.17)
            o3: const = AC.createOscillator()
            g3: const = AC.createGain()
            o3.type = "sine"
            o3.frequency.setValueAtTime(2600, t + 0.06)
            g3.gain.setValueAtTime(0.0001, t)
            g3.gain.setValueAtTime(vol * 0.6, t + 0.06)
            g3.gain.exponentialRampToValueAtTime(0.0001, t + 0.2)
            o3.connect(g3)
            g3.connect(sfxBus)
            o3.start(t)
            o3.stop(t + 0.21)
        except Exception as e:
            pass

    def noiseBuf():
        if not AC._nb:
            b: const = AC.createBuffer(1, AC.sampleRate, AC.sampleRate)
            d: const = b.getChannelData(0)
            for i in range(0, d.length):
                d[i] = Math.random() * 2 - 1
            AC._nb = b
        return AC._nb

    def swoosh(v, dur):
        if not snd:
            return
        try:
            audio()
            t: const = AC.currentTime
            d: const = dur or 0.38
            src: const = AC.createBufferSource()
            f: const = AC.createBiquadFilter()
            g: const = AC.createGain()
            src.buffer = noiseBuf()
            f.type = "bandpass"
            f.Q.value = 1.6
            f.frequency.setValueAtTime(450, t)
            f.frequency.exponentialRampToValueAtTime(2600, t + d * 0.55)
            f.frequency.exponentialRampToValueAtTime(1300, t + d)
            g.gain.setValueAtTime(0.0001, t)
            g.gain.exponentialRampToValueAtTime(0.32 * v, t + d * 0.35)
            g.gain.exponentialRampToValueAtTime(0.0001, t + d)
            src.connect(f)
            f.connect(g)
            g.connect(sfxBus)
            src.start(t)
            src.stop(t + d + 0.02)
        except Exception as e:
            pass

    def partyHorn(v):
        if not snd:
            return
        try:
            audio()
            t: const = AC.currentTime
            d: const = 0.75
            vol: const = 0.075 * v
            o: const = AC.createOscillator()
            o2: const = AC.createOscillator()
            lfo: const = AC.createOscillator()
            lg: const = AC.createGain()
            am: const = AC.createOscillator()
            ag: const = AC.createGain()
            f: const = AC.createBiquadFilter()
            g: const = AC.createGain()
            trem: const = AC.createGain()
            o.type = "sawtooth"
            o2.type = "square"
            o.frequency.setValueAtTime(430, t)
            o.frequency.linearRampToValueAtTime(560, t + 0.14)
            o.frequency.setValueAtTime(560, t + 0.5)
            o.frequency.linearRampToValueAtTime(470, t + d)
            o2.frequency.setValueAtTime(433, t)
            o2.frequency.linearRampToValueAtTime(564, t + 0.14)
            o2.frequency.setValueAtTime(564, t + 0.5)
            o2.frequency.linearRampToValueAtTime(474, t + d)
            lfo.type = "triangle"
            lfo.frequency.setValueAtTime(9, t)
            lfo.frequency.linearRampToValueAtTime(15, t + d)
            lg.gain.value = 38
            lfo.connect(lg)
            lg.connect(o.frequency)
            lg.connect(o2.frequency)
            am.type = "square"
            am.frequency.setValueAtTime(9, t)
            am.frequency.linearRampToValueAtTime(15, t + d)
            ag.gain.value = 0.35
            am.connect(ag)
            trem.gain.value = 0.65
            ag.connect(trem.gain)
            f.type = "bandpass"
            f.frequency.value = 1500
            f.Q.value = 1.2
            g.gain.setValueAtTime(0.0001, t)
            g.gain.exponentialRampToValueAtTime(vol, t + 0.04)
            g.gain.setValueAtTime(vol, t + d - 0.12)
            g.gain.exponentialRampToValueAtTime(0.0001, t + d)
            o.connect(f)
            o2.connect(f)
            f.connect(trem)
            trem.connect(g)
            g.connect(sfxBus)
            for x in [o, o2, lfo, am]:
                x.start(t)
                x.stop(t + d + 0.02)
        except Exception as e:
            pass

    def rumble(dur):
        if not snd:
            return
        try:
            audio()
            t: const = AC.currentTime
            src: const = AC.createBufferSource()
            f: const = AC.createBiquadFilter()
            g: const = AC.createGain()
            src.buffer = noiseBuf()
            src.loop = True
            f.type = "lowpass"
            f.frequency.setValueAtTime(260, t)
            f.frequency.linearRampToValueAtTime(120, t + dur)
            g.gain.setValueAtTime(0.0001, t)
            g.gain.exponentialRampToValueAtTime(0.22, t + 0.1)
            g.gain.exponentialRampToValueAtTime(0.0001, t + dur)
            src.connect(f)
            f.connect(g)
            g.connect(sfxBus)
            src.start(t)
            src.stop(t + dur + 0.02)
        except Exception as e:
            pass

    def toasterPop(v):
        if not snd:
            return
        try:
            audio()
            t: const = AC.currentTime
            src: const = AC.createBufferSource()
            f: const = AC.createBiquadFilter()
            g: const = AC.createGain()
            src.buffer = noiseBuf()
            f.type = "highpass"
            f.frequency.value = 1800
            g.gain.setValueAtTime(0.25 * v, t)
            g.gain.exponentialRampToValueAtTime(0.0001, t + 0.06)
            src.connect(f)
            f.connect(g)
            g.connect(sfxBus)
            src.start(t)
            src.stop(t + 0.07)
            o: const = AC.createOscillator()
            g2: const = AC.createGain()
            o.type = "triangle"
            o.frequency.setValueAtTime(700, t)
            o.frequency.exponentialRampToValueAtTime(220, t + 0.12)
            g2.gain.setValueAtTime(0.12 * v, t)
            g2.gain.exponentialRampToValueAtTime(0.0001, t + 0.14)
            o.connect(g2)
            g2.connect(sfxBus)
            o.start(t)
            o.stop(t + 0.15)
            d: const = AC.createOscillator()
            g3: const = AC.createGain()
            d.type = "sine"
            d.frequency.value = 1760
            g3.gain.setValueAtTime(0.0001, t)
            g3.gain.setValueAtTime(0.06 * v, t + 0.05)
            g3.gain.exponentialRampToValueAtTime(0.0001, t + 0.6)
            d.connect(g3)
            g3.connect(sfxBus)
            d.start(t)
            d.stop(t + 0.62)
        except Exception as e:
            pass

    def plop():
        if not snd:
            return
        try:
            audio()
            t: const = AC.currentTime
            o: const = AC.createOscillator()
            g: const = AC.createGain()
            o.type = "sine"
            o.frequency.setValueAtTime(520, t)
            o.frequency.exponentialRampToValueAtTime(110, t + 0.18)
            g.gain.setValueAtTime(0.14, t)
            g.gain.exponentialRampToValueAtTime(0.0001, t + 0.22)
            o.connect(g)
            g.connect(sfxBus)
            o.start(t)
            o.stop(t + 0.23)
            src: const = AC.createBufferSource()
            f: const = AC.createBiquadFilter()
            g2: const = AC.createGain()
            src.buffer = noiseBuf()
            f.type = "lowpass"
            f.frequency.value = 900
            g2.gain.setValueAtTime(0.18, t)
            g2.gain.exponentialRampToValueAtTime(0.0001, t + 0.3)
            src.connect(f)
            f.connect(g2)
            g2.connect(sfxBus)
            src.start(t)
            src.stop(t + 0.31)
        except Exception as e:
            pass

    cueHole: let = None
    cueW: let = []
    cueB: let = []
    cueT: let = []

    def gimmickCues(t):
        if not hole or not ball:
            return
        if cueHole != hole:
            cueHole = hole
            cueW = []
            cueB = []
            cueT = []

        def _callback_1(k, i):
            on: const = toastRising(k, t)
            if on and cueT[i] == False:
                toasterPop(Math.max(0.3, 1 - Math.hypot(k.x - ball.x, k.y - ball.y) / 520))
            cueT[i] = on

        (hole.toasters or []).forEach(_callback_1)
        near: const = lambda x, y: Math.max(0.3, 1 - Math.hypot(x - ball.x, y - ball.y) / 520)

        def _callback_2(w, i):
            on: const = wormExt(w, t) > 0
            if on and cueW[i] == False:
                partyHorn(near(w.bx, w.by))
            cueW[i] = on

        (hole.worms or []).forEach(_callback_2)

    def beep(f, d, type, v):
        if not snd:
            return
        try:
            audio()
            o: const = AC.createOscillator()
            g: const = AC.createGain()
            o.type = type or "sine"
            o.frequency.value = f
            g.gain.setValueAtTime(v or 0.07, AC.currentTime)
            g.gain.exponentialRampToValueAtTime(0.0001, AC.currentTime + d)
            o.connect(g)
            g.connect(sfxBus)
            o.start()
            o.stop(AC.currentTime + d)
        except Exception as e:
            pass

    M0: const = {
        "shots": 0,
        "bad": 0,
        "samples": 0,
        "tests": 0,
        "misses": 0,
        "holes": 0,
        "nl": 0,
        "aimErr": 2,
        "pwErr": 0.15,
        "ovr": 1,
        "skill": 0,
        "trouble": {},
    }

    def loadModel():
        try:
            m: const = Object.assign(
                {}, M0, JSON.parse(localStorage.getItem(accountKey("putt_adaptive_v1")) or "{}")
            )
            m.trouble = m.trouble or {}
            return m
        except Exception as e:
            return Object.assign({}, M0, {"trouble": {}})

    def saveModel():
        try:
            localStorage.setItem(accountKey("putt_adaptive_v1"), JSON.stringify(model))
        except Exception as e:
            pass

    model: let = loadModel()

    def learnShot(h, x, y, ang, v):
        if not collectingPlay():
            return
        updateAim(model, h, x, y, ang, v)
        saveModel()

    def recordRisk(fail):
        if (not run or run.practice) or not hole:
            return
        if fail and optional(run.shots)[strokes - 1]:
            run.shots[strokes - 1][3] = 1
        if not collectingPlay():
            return
        updateRisk(model, hole.types, fail)
        saveModel()

    def aiText(a):
        return (
            coalesce(a.level, a.stage + 1)
            + " · Aim assist "
            + (a.angle * 180 / Math.PI).toFixed(1)
            + "° · Obstacle speed "
            + Math.round(a.pace * 100)
            + "%"
        )

    PERKS: const = [
        {
            "id": "heavy",
            "e": "🏋️",
            "n": "Heavy Ball",
            "d": "80% power. Stops faster on sand. Shoot within 2 seconds in chocolate.",
        },
        {
            "id": "light",
            "e": "🪶",
            "n": "Light Ball",
            "d": "120% power. No extra sand drag. Shoot within 5 seconds in chocolate.",
        },
        {
            "id": "aim",
            "e": "🎯",
            "n": "Path Guide",
            "d": "A dotted line previews rolls and rebounds as you aim.",
        },
        {
            "id": "magnet",
            "e": "🧲",
            "n": "Cup Magnet",
            "d": "From shot two, the cup attracts nearby balls.",
        },
    ]
    grab: let = None
    ride: let = None
    warp: let = None
    run: let = None
    hole: let = None
    ball: let = {"x": 0, "y": 0, "vx": 0, "vy": 0}
    strokes: let = 0
    state: let = "title"
    gt: let = 0
    lastShot: let = None
    drag: let = None
    sinkT: let = 0
    lifeUsed: let = False
    aim: let = None
    swing: let = None
    preview: let = None

    def popt():
        return shotOptions(run.perks)

    def totalRel():
        return run.scores.reduce(lambda s, x: s + x.strokes - x.par, 0)

    fmt: const = lambda n: "E" if n == 0 else "+" + n if n > 0 else "" + n

    def hud():
        if not run:
            return
        selectElement("#hHole").textContent = run.i + 1 + "/18"
        selectElement("#hPar").textContent = hole.par if hole else "-"
        selectElement("#hStr").textContent = strokes
        selectElement("#hTot").textContent = fmt(totalRel())
        selectElement("#perks").textContent = (
            PERKS.filter(lambda p: run.perks[p.id]).map(lambda p: p.e).join(" ")
        )
        m: const = selectElement("#bMull")
        m.style.display = "grid" if run.mull > 0 else "none"
        selectElement("#mCnt").textContent = run.mull

    def say(el, txt, sec):
        e: const = selectElement(el)
        e.textContent = txt
        e.style.opacity = 1
        clearTimeout(e._t)

        def _callback_3():
            e.style.opacity = 0

        e._t = setTimeout(_callback_3, sec * 1000)

    TN: const = {
        "honey": "Honey cave",
        "toaster": "Pop-up Toaster",
        "candy": "Candy Crossing",
        "pipemaze": "Straw Maze",
        "bumper": "Fruit Bumpers",
        "post": "Cans & Apples",
        "sand": "Cracker Crumbs",
        "water": "Juice Pool",
        "boost": "Speed Pad",
        "mill": "Windmill",
        "jaw": "Chomping Cookie",
        "cookie": "Rolling Cookie",
        "bear": "Bear Cave",
        "worm": "Gummy Worm",
        "holewarp": "Tunnel Warp",
        "balloon": "Balloon Shortcut",
        "ramp": "Cutting Board",
        "ob": "Out of Bounds",
        "pipe": "Straw Warp",
        "jump": "Juice Jump",
        "slope": "Tilted Tray",
        "spinner": "Cake Spinner",
        "gate": "Sliding Chocolate",
        "crown": "Raised Green",
        "island": "Fork",
    }
    GDESC: const = {
        "honey": "The bear grabs balls near the cave. Aim along the opposite wall.",
        "toaster": "When the toast pops, the ball flies out and respawns at the tee without penalty.",
        "candy": "Cross the milk on rising mints. If you fall in, retry from your last spot without penalty.",
        "pipemaze": "Use the straws to cross walls. Match the colors at each end.",
        "bear": "The golden paw sends your ball back to the tee. Keep clear of the cave.",
        "worm": "Beat the gummy worm across the lane before it pushes you out.",
        "holewarp": "Enter the blue ring to emerge near the cup. Available from shot one on par 3 and 4, shot two on par 5.",
        "balloon": "Stop on GO for a ride to the cup. Available from shot one on par 3 and 4, shot two on par 5.",
        "jaw": "Cream slows the ball. Escape before the cookie closes or return to the tee without penalty.",
        "cookie": "Wait for the rolling cookie to clear the lane.",
        "bumper": "Fruit gives a strong rebound. Plan your angle.",
        "slope": "The tray bends your shot in the direction of the arrows.",
        "ramp": "Use enough power to reach the cup on the cutting board.",
        "pipe": "Enter the green straw to cross the wall.",
        "mill": "Time your shot between the blades.",
        "jump": "Hit the cracker ramp fast enough to clear the juice.",
        "spinner": "The spinning cake stand redirects your ball.",
        "gate": "Watch for a gap between sliding chocolate blocks.",
        "crown": "The raised green pushes the ball away. Control your power.",
        "island": "The lane splits. Choose your route.",
        "sand": "Sand quickly slows the ball.",
        "chocolate": "Shoot within 3 seconds of stopping or return to the tee without penalty. Heavy balls get 2 seconds and light balls get 5.",
    }
    TN.sand = "Sand Bunker"
    TN.chocolate = "Chocolate Bunker"
    SIGS: const = [
        "cookie",
        "bumper",
        "slope",
        "ramp",
        "pipe",
        "mill",
        "jump",
        "spinner",
        "gate",
        "crown",
        "island",
    ]
    HEAVY: const = ["ramp", "pipe", "pipemaze", "jump"]

    def addPipeMazes(C, pars, r):

        def _callback_4(lo, hi):
            ids: const = []
            for i in range(lo, hi + 1):
                ids.push(i)
            return ids[Math.floor(r() * ids.length)] if ids.length else -1

        pick: const = _callback_4
        a: const = pick(3, 8)
        if a >= 0:
            C[a] = ["pipemaze"]
        b: const = pick(10, 16)
        if b >= 0:
            o: const = (C[b] or []).find(lambda k: not HEAVY.includes(k) and k != "island")
            C[b] = ["pipemaze", o] if o else ["pipemaze"]
        return C

    def buildCurriculum(r):
        w: const = lambda k: (
            (GD.gimmick_weights.gate or 0) * 0.9 if k == "cookie" else GD.gimmick_weights[k] or 0
        )
        pool: const = SIGS.filter(lambda k: w(k) > 0.05)
        intro: const = []
        while intro.length < 8 and pool.length:
            t: let = pool.reduce(lambda s, k: s + w(k), 0)
            x: let = r() * t
            i: let = 0
            for i in count_while(None, lambda: i < pool.length - 1, lambda: increment(i)):
                x -= w(pool[i])
                if x <= 0:
                    break
            intro.push(pool.splice(i, 1)[0])
        C: const = [[]].concat(intro.map(lambda k: [k]))
        used: const = construct(Set)
        ok: const = lambda a, b: (
            (a != b and (not (["funnel", "crown"].includes(a) and ["funnel", "crown"].includes(b))))
            and (not (a == "island" and b == "island"))
        )
        for h in range(0, 8):
            pairs: const = []
            for i in range(0, intro.length):
                for j in range(i + 1, intro.length):
                    a: const = intro[i]
                    b: const = intro[j]
                    key: const = a + "+" + b
                    if ok(a, b) and (not used.has(key)):
                        pairs.push([a, b, w(a) * w(b)])
            t: let = pairs.reduce(lambda s, p: s + p[2], 0)
            x: let = r() * t
            p: let = pairs[pairs.length - 1]
            for q in pairs:
                x -= q[2]
                if x <= 0:
                    p = q
                    break
            used.add(p[0] + "+" + p[1])
            C.push([p[1], p[0]] if HEAVY.includes(p[1]) and (not HEAVY.includes(p[0])) else [p[0], p[1]])
        C.push(
            intro.slice()
            .sort(lambda a, b: w(b) - w(a))
            .filter(lambda k: k != "funnel" and k != "crown")
            .slice(0, 3)
        )
        return C

    CURR: let = []
    ZONES: const = ["Morning Kitchen", "Dessert Café", "Midnight Diner"]
    holeName: const = lambda s: s.map(lambda k: TN[k]).join(" & ") if s.length else "First Putt"

    def showOv(html):
        ov.innerHTML = html
        ov.style.display = "flex"

    def hideOv():
        ov.style.display = "none"
        ov.innerHTML = ""

    def coachStats():
        return interpolate(
            '<div class="stats"><div><b>',
            model.aimErr.toFixed(1),
            "°</b><small>Aim error σ</small></div><div><b>",
            (model.pwErr * 100).toFixed(0),
            "%</b><small>Distance error σ</small></div><div><b>",
            ("+" if (model.ovr - 1) * 100 >= 0 else "") + ((model.ovr - 1) * 100).toFixed(0),
            "%</b><small>Power bias</small></div><div><b>",
            model.shots,
            "</b><small>Shots tracked</small></div></div>",
        )

    def hideBanner():
        selectElement("#banner").style.opacity = 0

    def randomId():
        return Array.kw__from(
            crypto.getRandomValues(construct(Uint8Array, 16)), lambda n: n.toString(16).padStart(2, "0")
        ).join("")

    async def golfPost(path, data):
        response: const = await fetch(
            path,
            {
                "method": "POST",
                "headers": {"Content-Type": "application/json"},
                "body": JSON.stringify({**data, "player": account.id}),
                "keepalive": path == "/record" or path == "/progress",
                "signal": AbortSignal.timeout(65000),
            },
        )
        if not response.ok:
            raise Error(String(response.status))
        if response.status != 204:
            return response.json()

    async def startRun(seed, share=False, collect=True):
        beep(520, 0.1)
        r: const = mulberry(seed)
        CURR = buildCurriculum(mulberry(seed * 7 + 13))
        run = {
            "seed": seed,
            "round": randomId(),
            "mode": "random",
            "collect": collect,
            "share": share,
            "pars": planPars(r),
            "i": 0,
            "scores": [],
            "perks": {},
            "mull": 0,
            "seen": construct(Set),
            "holes": [],
        }
        addPipeMazes(CURR, run.pars, mulberry(seed * 13 + 5))
        hud()
        current: const = run
        if account:
            queueSave("/consent", {"round": run.round, "collect": collect})
        if onlineGolf:
            state = "gen"
            showOv(
                '<div class="card"><h2>Planning 18 holes</h2><p>Reviewing your putts and community stats by par.</p></div>'
            )
            try:
                personal: const = personalStats()
                data: const = await golfPost(
                    "/round", {"round": run.round, "seed": seed, "pars": run.pars, "personal": personal}
                )
                data.report = rememberDesign(seed, data, personal)
                if run != current:
                    return
                if not data.plans:
                    run.failedUsage = data.usage
                    raise Error("No plan")
                run.design = data
                CURR = data.plans.map(lambda p: [p.gimmick])
            except Exception as e:
                current.designFailed = True
        if run == current:
            preloadCourse()

    def preloadCourse():
        state = "gen"
        T0: const = Date.now()
        showOv(
            interpolate(
                '<div class="card"><div class="sub">🧠 Course Designer</div><h2>Building 18 holes</h2>\n  <div class="pbar"><i id="pb"></i></div><div id="pt" class="sub">Preparing…</div>\n  <div class="mini18">',
                run.pars.map(
                    lambda p, i: interpolate(
                        '<div id="mh',
                        i,
                        '"><canvas width="48" height="80"></canvas><small>',
                        i + 1,
                        "·P",
                        p,
                        "</small></div>",
                    )
                ).join(""),
                '</div>\n  <div id="hn" class="hname" style="font-size:15px;margin:6px 0 0"></div><div id="log" class="log"></div>\n  <div class="sub">Checking obstacle placement and routes to the cup.</div></div>',
            )
        )
        i: let = 0
        att: let = 0
        best: let = None
        bestAll: let = None
        t0: let = Date.now()
        logs: let = []

        def _callback_5(k, h):
            c: const = selectElement("#mh" + k + " canvas")
            if not c:
                return
            g: const = c.getContext("2d")
            g.setTransform(1, 0, 0, 1, 0, 0)
            g.clearRect(0, 0, 48, 80)
            g.setTransform(48 / W, 0, 0, 48 / W, 0, 0)
            drawHole(g, h, 0)

        thumb: const = _callback_5

        def begin():
            att = 0
            best = None
            bestAll = None
            t0 = Date.now()
            logs = []
            el: const = selectElement("#mh" + i)
            if el:
                el.classList.add("cur")
            selectElement("#hn").textContent = interpolate(
                "HOLE ", i + 1, " · ", holeName(CURR[i] or []), ""
            )

        def tick():
            par: const = run.pars[i]
            sig: const = CURR[i] or []
            att += 1
            c: const = attemptOnce(par, i, run.seed, att, model, sig, optional(run.design).plans[i])
            if c.h:
                thumb(i, c.h)
            line: let
            if not c.h:
                line = "Candidate " + att + ": placement failed"
            elif not c.ok:
                line = "Candidate " + att + ": trying another route"
            else:
                c.score = sig.length - c.h.sig.length
                line = "Candidate " + att + " · route verified"
                if not bestAll or c.score < bestAll.score:
                    bestAll = c
                if c.score == 0:
                    best = c
            logs.push(line)
            lg: const = selectElement("#log")
            if lg:
                lg.innerHTML = logs.slice(-3).map(lambda s: "<div>" + s + "</div>").join("")
            el: const = Date.now() - t0
            pick: let = (
                best
                if best and ((best.score <= 0.6 or att >= 10) or el > 6000)
                else bestAll
                if bestAll and (att >= 30 or el > 12000)
                else None
            )
            if (not pick and att >= 60) and att % 10 == 0:
                alt: const = picnic.holes.filter(lambda h: h.par == par and band(h) == band({"idx": i}))
                fallbacks: const = alt.map(lambda data: {**unpackHole(data), "idx": i})
                fallback: const = fallbacks.find(
                    lambda h, j: playableAtLevel(h, model, mulberry(run.seed + i * 104729 + j))
                )
                if fallback:
                    pick = {"h": fallback}
            frac: const = (i + (1 if pick else Math.min(0.9, att / 12))) / 18
            spent: const = (Date.now() - T0) / 1000
            eta: const = spent / i * (18 - i) if i > 0 else None
            selectElement("#pb").style.width = (frac * 100).toFixed(1) + "%"
            selectElement("#pt").textContent = interpolate(
                "", i + (1 if pick else 0), "/18 holes ready · ", Math.round(frac * 100), "%"
            ) + (
                interpolate(" · ETA ", Math.max(1, Math.round(eta)), "s")
                if loose_ne(eta, None)
                else ""
            )
            if pick:
                run.holes[i] = pick.h
                thumb(i, pick.h)
                e: const = selectElement("#mh" + i)
                if e:
                    e.classList.remove("cur")
                    e.classList.add("done")
                i += 1
                if i >= 18:
                    setTimeout(courseReady, 300)
                    return
                begin()
            setTimeout(tick, 15)

        begin()
        setTimeout(tick, 200)

    def courseReady():
        state = "ready"
        logCourse("ai" if run.design else "local")
        saveGame()
        beep(660, 0.12)
        setTimeout(lambda: beep(880, 0.15), 120)
        tot: const = run.pars.reduce(lambda a, b: a + b, 0)
        design: const = run.design

        def _callback_6(h, i):
            p: const = optional(design).plans[i]
            return ((p and p.legs == h.L) and p.width == h.w) and h.sig.includes(p.gimmick)

        exact: const = run.holes.filter(_callback_6).length
        if design:
            completeReport(design.report, exact)

        def _callback_7(p):
            a: const = design.community[p]
            angle: const = a.angle30deg.indexOf(Math.max(*a.angle30deg)) * 30
            return (
                "PAR "
                + p
                + " · "
                + (
                    a.players
                    + " players · "
                    + a.finished
                    + " holes finished · Avg "
                    + coalesce(a.meanStrokes, "–")
                    + " strokes<br>Main direction "
                    + angle
                    + "~"
                    + (angle + 29)
                    + "° · Avg power "
                    + a.meanPower
                    + "%"
                    if a.holes
                    else "No community data"
                )
            )

        info: const = (
            interpolate(
                "OpenAI · ",
                tokenLine(design.usage),
                "<br>Plan match ",
                exact,
                "/18 holes · History ",
                learnedHoles.length,
                " holes used<br>Community stats<br>",
            )
            + [3, 4, 5].map(_callback_7).join("<br>")
            if design
            else tokenLine(run.failedUsage) + "<br>AI plan rejected · Local course"
            if run.failedUsage
            else "AI unavailable · Local course generated"
            if run.designFailed
            else "Local course · Run Start-AI.cmd for AI planning."
        )
        showOv(
            interpolate(
                '<div class="card"><div class="sub">RUN #',
                run.seed,
                "</div><h2>Course ready! · PAR ",
                tot,
                '</h2>\n  <div class="sub">',
                info,
                '</div>\n  <div class="clist">',
                run.holes.map(
                    lambda h, i: interpolate(
                        "",
                        interpolate('<div class="zh">ZONE ', i / 6 + 1, " · ", ZONES[i / 6], "</div>")
                        if i % 6 == 0
                        else "",
                        "<div><b>",
                        i + 1,
                        "</b><span>",
                        holeName(h.sig),
                        "</span><em>P",
                        h.par,
                        "</em></div>",
                    )
                ).join(""),
                '</div>\n  <div class="sub">Each six-hole stage has two of each par. Aim, power and reset history shape the next hole.</div>\n  <button class="big" id="tee">Tee off ⛳</button></div>',
            )
        )

        def _callback_8():
            run.i = 0
            perkScreen()

        attachSaveStatus()
        selectElement("#tee").onclick = _callback_8

    def genNext():
        i: const = run.i
        hole = run.holes[i]
        build3D(hole)
        fresh: const = [*construct(Set, [*hole.sig, *hole.types])].filter(
            lambda k: GDESC[k] and (not run.seen.has(k))
        )
        zone: const = i % 6 == 0
        if not fresh.length and (not zone):
            hideOv()
            startHole()
            return
        state = "intro"
        showOv(
            interpolate(
                '<div class="card">',
                interpolate('<div class="zone">ZONE ', i / 6 + 1, " · ", ZONES[i / 6], "</div>")
                if zone
                else "",
                "<h2>HOLE ",
                i + 1,
                " · PAR ",
                hole.par,
                '</h2><div class="hname">',
                holeName(hole.sig),
                "</div>\n  ",
                fresh.map(
                    lambda k: interpolate('<div class="newg"><b>NEW</b> ', TN[k], " — ", GDESC[k], "</div>")
                ).join(""),
                '\n  <canvas id="th" width="150" height="250"></canvas><button class="big" id="play">Play</button></div>',
            )
        )
        tc: const = selectElement("#th").getContext("2d")
        tc.setTransform(150 / W, 0, 0, 150 / W, 0, 0)
        drawHole(tc, hole, 0)

        def _callback_9():
            hideOv()
            startHole()

        selectElement("#play").onclick = _callback_9

    def startHole():
        run.shots = []
        run.recordId = randomId()
        set_default(run.round, randomId())
        set_default(run.mode, "tour")
        configure(hole, model if run.practice else modelForHole(hole, model))
        if hole.sig.includes("honey"):
            gt = 0
        selectElement("#scores").setAttribute(
            "aria-label", "Pick a hole" if run.practice else "Scorecard"
        )
        displayKey = ""
        if not camLocked:
            setCamLock(True)
            syncCamUI()
        ride = None
        grab = None
        hideOv()
        state = "play"
        strokes = 0
        lastShot = None
        lifeUsed = False
        ball = {"x": hole.tee.x, "y": hole.tee.y, "vx": 0, "vy": 0}
        aim = None
        swing = None
        drag = None
        warp = None
        hud()
        hole.types.forEach(lambda k: run.seen.add(k))
        b: const = selectElement("#banner")
        b.innerHTML = interpolate(
            "HOLE ",
            run.i + 1,
            " · PAR ",
            hole.par,
            "<em>",
            holeName(hole.sig),
            "</em><small>",
            aiText(hole.ai),
            "</small>",
        )
        b.style.opacity = 1
        clearTimeout(b._t)
        b._t = setTimeout(hideBanner, 2200)

    def holeDelta(d):
        return "(" + ("+" if d > 0 else "") + d + ")"

    def rating(s, par):
        d: const = s - par
        diff: const = " " + holeDelta(d)
        if s == 1:
            return ["Hole in one" + diff + " 🎉", d]
        if d == -3:
            return ["Albatross" + diff, d]
        if d == -2:
            return ["Eagle" + diff, d]
        if d == -1:
            return ["Birdie" + diff + " 🐦", d]
        if d == 0:
            return ["Par" + diff + " ⛳", d]
        if d == 1:
            return ["Bogey" + diff, d]
        if d == 2:
            return ["Double bogey" + diff, d]
        return [holeDelta(d), d]

    def finishHole(pickup):
        logPlay(pickup)
        if run.practice:
            practiceResult(pickup)
            return
        if collectingPlay() and (run.shots.length == strokes and strokes >= 2) and Array.kw__from(run.shots).every(Boolean):
            rememberHole(run, hole, pickup)
        par: const = hole.par
        [txt, rel] = unpack(rating(strokes, par))
        run.scores.push({"strokes": strokes, "par": par})
        if collectingPlay():
            model.holes += 1
            saveModel()
        hud()
        next: const = run.i + 1
        last: const = next >= 18
        perkDue: const = not last and next % 6 == 0
        pred: const = (
            "Round complete"
            if last
            else "Next hole · " + aiText(profile(next, modelForHole(run.holes[next], model)))
        )
        state = "result"
        aim = None
        if not last:
            saveGame()
        else:
            deleteSave()
        showOv(
            interpolate(
                '<div class="card"><div class="big2">',
                "Pickup (+" + (strokes - par) + ")" if pickup else txt,
                '</div><div class="sub">HOLE ',
                run.i + 1,
                " · ",
                holeName(hole.sig),
                " · PAR ",
                par,
                " · ",
                strokes,
                ' strokes</div>\n  <p class="tag">',
                pred,
                '</p><div class="sub">Your putting profile</div>',
                coachStats(),
                '\n  <div class="sub">Recent reset rate ',
                Math.round(100 * model.bad / (model.samples or 1)),
                '%</div>\n  <button class="big" id="nx">',
                "Scorecard" if last else "Choose perk" if perkDue else "Next hole →",
                "</button></div>",
            )
        )

        def _callback_10():
            if last:
                endScreen()
                return
            run.i = next
            if perkDue:
                perkScreen()
            else:
                genNext()

        attachSaveStatus()
        selectElement("#nx").onclick = _callback_10

    def perkScreen():
        state = "perk"
        round: const = run
        used: const = set_default(run.usedPerks, [])
        for p in PERKS:
            if run.perks[p.id] and (not used.includes(p.id)):
                used.push(p.id)
        stage: const = run.i / 6
        while used.length < stage:
            used.push(PERKS.find(lambda p: not used.includes(p.id)).id)
        run.perks = {}
        hud()
        saveGame()
        pool: const = PERKS.filter(lambda p: not used.includes(p.id))
        solo: const = pool.length == 1
        showOv(
            interpolate(
                '<div class="card drawBox">\n    <h2 id="drawTitle" aria-live="polite">',
                "Final perk"
                if solo
                else "Choose one of four"
                if pool.length == 4
                else "Choose one of three"
                if pool.length == 3
                else "Choose one of two",
                '</h2>\n    <div class="drawRow">',
                pool.map(
                    lambda p: interpolate(
                        '<button disabled class="drawSlot"><span class="drawFace"><span>',
                        p.e,
                        "</span>",
                        p.n,
                        "</span></button>",
                    )
                ).join(""),
                '</div>\n    <p hidden id="drawInfo" class="sub"></p><button hidden class="big" id="drawAction"></button></div>',
            )
        )
        row: const = selectElement("#drawTitle").nextElementSibling
        title: const = selectElement("#drawTitle")
        info: const = selectElement("#drawInfo")
        action: const = selectElement("#drawAction")
        live: const = lambda: (round == run and state == "perk") and row.isConnected
        cards: const = Array.kw__from(row.children)
        picking: let = False

        def equip(p):
            if not live() or used.length != stage:
                return
            used.push(p.id)
            run.perks = {p.id: 1}
            hud()
            beep(660, 0.12)
            title.textContent = "Final perk" if solo else p.n + " unlocked!"
            info.hidden = False
            info.textContent = p.d
            action.hidden = False
            action.textContent = "Start hole " + (run.i + 1)

            def _callback_11():
                if live():
                    genNext()

            action.onclick = _callback_11
            saveGame()

        if solo:
            equip(pool[0])
            return
        faces: const = cards.map(lambda card: card.innerHTML)

        def _callback_12():
            if not live() or not picking:
                return
            picking = False
            for other in cards:
                other.disabled = True
            card.classList.remove("covered")
            card.classList.add("picked")
            card.removeAttribute("aria-label")
            card.innerHTML = faces[i]
            equip(pool[i])

        cards.forEach(lambda card, i: assign(card.onclick, _callback_12))

        async def _callback_13():
            if not live():
                return
            reduced: const = window.matchMedia("(prefers-reduced-motion: reduce)").matches

            async def move(card, frames, ms):
                if not card.animate or reduced:
                    return

                def _callback_14():
                    pass

                await card.animate(frames, {"duration": ms, "easing": "ease-in-out"}).finished.catch(
                    _callback_14
                )

            await Promise.all(
                cards.map(
                    lambda c: move(c, [{"transform": "rotateY(0)"}, {"transform": "rotateY(90deg)"}], 75)
                )
            )
            if not live():
                return
            for c in cards:
                c.innerHTML = '<span class="drawFace">?</span>'
                c.classList.add("covered")
            center: const = (cards.length - 1) / 2
            stack: const = lambda i: "translateX(" + (center - i) * 100 + "%)"
            for n in range(0, 3):
                if not live():
                    return
                await Promise.all(
                    cards.map(
                        lambda c, i: move(
                            c,
                            [
                                {"transform": "none"},
                                {"transform": stack(i) + " translateY(" + (i - center) * 18 + "px)"},
                                {"transform": stack(i)},
                            ],
                            95,
                        )
                    )
                )
                if not live():
                    return
                shuffleCards(cards, Math.random)
                row.append(*cards)
                await Promise.all(
                    cards.map(lambda c, i: move(c, [{"transform": stack(i)}, {"transform": "none"}], 85))
                )
            if not live():
                return

            def _callback_15(c, i):
                c.setAttribute("aria-label", "Card " + (i + 1))
                c.disabled = False

            cards.forEach(_callback_15)
            picking = True

        setTimeout(_callback_13, 850)

    def endScreen():
        deleteSave()
        state = "end"
        rel: const = totalRel()
        tot: const = run.scores.reduce(lambda s, x: s + x.strokes, 0)
        par: const = run.pars.reduce(lambda a, b: a + b, 0)
        best: let = None
        try:
            best = localStorage.getItem(accountKey("mgr_best"))
            if best == None or rel < +best:
                localStorage.setItem(accountKey("mgr_best"), rel)
        except Exception as e:
            pass
        isBest: const = best == None or rel < +best

        def _callback_16(s, i):
            d: const = s.strokes - s.par
            return interpolate(
                '<div class="sc d',
                clamp(d, -2, 2),
                '"><small>',
                i + 1,
                "</small><b>",
                s.strokes,
                "</b><small>P",
                s.par,
                " ",
                holeDelta(d),
                "</small></div>",
            )

        showOv(
            interpolate(
                '<div class="card"><div class="sub">RUN #',
                run.seed,
                '  Complete</div><div class="big2">',
                tot,
                " strokes (",
                fmt(rel),
                ')</div>\n  <div class="sub">PAR ',
                par,
                "",
                " · Best " + fmt(+best)
                if best != None and (not isBest)
                else " · 🏆 Personal best!"
                if isBest
                else "",
                '</div>\n  <div class="grid">',
                run.scores.map(_callback_16).join(""),
                '</div>\n  <div class="sub">Your putting profile</div>',
                coachStats(),
                '<button class="big" id="again">New round</button></div>',
            )
        )
        selectElement("#again").onclick = titleScreen

    ptrs: const = construct(Map)
    pinch: let = None
    panPt: let = None

    def stageSize():
        return Math.min(stageEl.clientWidth, stageEl.clientHeight)

    with scope():
        st: const = selectElement("#stage")

        def _callback_17(e):
            if e.target.closest and e.target.closest("button"):
                return
            ptrs.set(e.pointerId, {"x": e.clientX, "y": e.clientY})
            try:
                st.setPointerCapture(e.pointerId)
            except Exception as _:
                pass
            if ptrs.size == 2:
                panPt = None
                drag = None
                aim = None
                [a, b] = unpack([*ptrs.values()])
                pinch = {"d0": Math.hypot(a.x - b.x, a.y - b.y) or 1, "z0": zoomT}
                return
            if not camLocked:
                panPt = {"x": e.clientX, "y": e.clientY}
                return
            if (state != "play" or ball.vx) or ball.vy:
                return
            drag = {"id": e.pointerId, "sx": e.clientX, "sy": e.clientY, "cx": e.clientX, "cy": e.clientY}

        st.addEventListener("pointerdown", _callback_17)

        def _callback_18(e):
            if ptrs.has(e.pointerId):
                ptrs.set(e.pointerId, {"x": e.clientX, "y": e.clientY})
            if pinch and ptrs.size >= 2:
                [a, b] = unpack([*ptrs.values()])
                zoomT = clamp(pinch.z0 * Math.hypot(a.x - b.x, a.y - b.y) / pinch.d0, ZMIN, ZMAX)
                return
            if (panPt and (not camLocked)) and ptrs.size == 1:
                a: const = groundPt(panPt.x, panPt.y, 0)
                b: const = groundPt(e.clientX, e.clientY, 0)
                panBy(a.x - b.x, a.y - b.y)
                panPt = {"x": e.clientX, "y": e.clientY}
                return
            if drag and drag.id == e.pointerId:
                drag.cx = e.clientX
                drag.cy = e.clientY

        st.addEventListener("pointermove", _callback_18)

        def _callback_19(e, fire):
            ptrs.delete(e.pointerId)
            if ptrs.size < 2:
                pinch = None
            if not ptrs.size:
                panPt = None
            if not drag or drag.id != e.pointerId:
                return
            if fire:
                drag.cx = e.clientX
                drag.cy = e.clientY
                computeAim()
            d: const = drag
            drag = None
            a: const = aim
            aim = None
            preview = None
            if (
                ((((not fire or not a) or ptrs.size > 0) or state != "play") or not camLocked) or ball.vx
            ) or ball.vy:
                return
            startSwing(a)

        up: const = _callback_19
        st.addEventListener("pointerup", lambda e: up(e, True))
        st.addEventListener("pointercancel", lambda e: up(e, False))

        def _callback_20(e):
            e.preventDefault()
            zoomBy(1.14 if e.deltaY < 0 else 1 / 1.14)

        st.addEventListener("wheel", _callback_20, {"passive": False})
    selectElement("#zIn").onclick = lambda: zoomBy(1.35)
    selectElement("#zOut").onclick = lambda: zoomBy(1 / 1.35)

    def syncCamUI():
        b: const = selectElement("#camBtn")
        b.innerHTML = lockIcon(not camLocked)
        displayKey = ""
        b.classList.toggle("free", not camLocked)
        selectElement("#hint").textContent = (
            "Drag to shoot · Pinch to zoom · 🔒 Pan"
            if camLocked
            else "Pan and zoom · Tap 🔓 to lock and shoot"
        )

    def _callback_21():
        setCamLock(not camLocked)
        drag = None
        aim = None
        preview = None
        syncCamUI()
        beep(520 if camLocked else 420, 0.06)

    selectElement("#camBtn").onclick = _callback_21

    def computeAim():
        if not drag or state != "play":
            aim = None
            preview = None
            return
        sl: const = Math.hypot(drag.sx - drag.cx, drag.sy - drag.cy)
        if sl < 12:
            aim = None
            preview = None
            return
        py: const = hAt(hole, ball.x, ball.y) + R
        pt: const = construct(THREE.Vector3, ball.x, py, ball.y).project(camera)
        box: const = stageEl.getBoundingClientRect()
        x: const = box.left + (1 + pt.x) * box.width / 2
        y: const = box.top + (1 - pt.y) * box.height / 2
        gs: const = groundPt(x, y, py)
        gc: const = groundPt(x + (drag.cx - drag.sx) / sl * 8, y + (drag.cy - drag.sy) / sl * 8, py)
        aim = {"ang": Math.atan2(gs.y - gc.y, gs.x - gc.x), "p": Math.min(1, sl / (0.3 * stageSize()))}
        raw: const = aim
        aim = {**guideShot(hole, ball, raw), "raw": raw}
        preview = None
        if run.perks.aim:
            preview = []
            simShot(
                hole,
                ball.x,
                ball.y,
                aim.ang,
                shotSpeed(aim.p, run.perks),
                {**popt(), "opening": strokes == 0, "shot": strokes + 1, "checkBear": True, "t": gt + 0.13},
                preview,
            )

    def startSwing(a):
        ball.chocolateWait = None
        d0: const = R + 3 + a.p * 40
        swing = {"raw": a.raw, "ang": a.ang, "p": a.p, "d0": d0, "d": d0, "t": 0, "fired": False}
        state = "swing"

    def fireShot():
        if not swing or state != "swing":
            return
        s: const = swing
        v: const = shotSpeed(s.p, run.perks)
        with scope():
            raw: const = s.raw or s
            delta: const = raw.ang - Math.atan2(hole.cup.y - ball.y, hole.cup.x - ball.x)
            run.shots.length = strokes
            run.shots.push(
                [
                    (Math.round(raw.ang * 180 / Math.PI) + 360) % 360,
                    Math.round(raw.p * 100),
                    Math.round(Math.abs(Math.atan2(Math.sin(delta), Math.cos(delta))) * 180 / Math.PI),
                ]
            )
        if not run.practice:
            learnShot(
                hole, ball.x, ball.y, coalesce(optional(s.raw).ang, s.ang), s.raw.p * VMAX if s.raw else Math.max(50, s.p * VMAX)
            )
        lastShot = {"x": ball.x, "y": ball.y, "s": strokes}
        strokes += 1
        logPlay(False,True)
        ball.sx = ball.x
        ball.sy = ball.y
        ball.rolling = 0
        ball.vx = Math.cos(s.ang) * v
        ball.vy = Math.sin(s.ang) * v
        state = "roll"
        s.fired = True
        beep(260 + s.p * 220, 0.08, "triangle")
        hud()

    def _callback_22():
        if (((state == "play" and lastShot) and run.mull > 0) and (not ball.vx)) and (not ball.vy):
            run.mull -= 1
            ball.air = 0
            ball.chocolateWait = None
            ball.x = lastShot.x
            ball.y = lastShot.y
            strokes = lastShot.s
            lastShot = None
            beep(400, 0.1)
            hud()

    selectElement("#bMull").onclick = _callback_22

    def _callback_23():
        if selectElement("#settings").style.display == "flex":
            closeSettings()
        else:
            openSettings()

    selectElement("#bSet").onclick = _callback_23

    def drawHole(c, h, t):
        c.fillStyle = "#f3f1ea"
        c.fillRect(0, 0, W, H)
        for r in range(0, ROWS):
            for q in range(0, COLS):
                if h.grid[r * COLS + q]:
                    l: const = h.lv[r * COLS + q]
                    c.fillStyle = (
                        "#3fa346"
                        if l == 1
                        else "#4bb052"
                        if l == 2
                        else "#2f8a34"
                        if q + r & 1
                        else "#32913a"
                    )
                    c.fillRect(q * CELL - 0.5, r * CELL - 0.5, CELL + 1, CELL + 1)
                else:
                    adj: let = False
                    for dy in range(-1, 1 + 1):
                        for dx in range(-1, 1 + 1):
                            rr: const = r + dy
                            qq: const = q + dx
                            if (((rr >= 0 and qq >= 0) and rr < ROWS) and qq < COLS) and h.grid[
                                rr * COLS + qq
                            ]:
                                adj = True
                    if adj:
                        c.fillStyle = "#8a6240"
                        c.fillRect(q * CELL, r * CELL, CELL, CELL)
        for z in h.zones:
            c.fillStyle = {
                "sand": "#ead39b",
                "water": "#a76844" if z.candy else "#fca027",
                "chocolate": "#713b24",
            }[z.type]
            if not isSpill(z):
                c.fillRect(z.x, z.y, z.w, z.h)
                continue
            points: const = spillOutline(z)
            c.beginPath()
            c.moveTo(points[0].x, points[0].y)
            for p in points.slice(1):
                c.lineTo(p.x, p.y)
            c.closePath()
            c.fill()
        for p in h.boosts:
            c.fillStyle = "#ffd21f"
            c.fillRect(p.x, p.y, p.w, p.h)
        for b in h.bumpers:
            c.fillStyle = "#c0242c" if b.k == "post" else "#5a2a8a"
            c.beginPath()
            c.arc(b.x, b.y, b.r, 0, 6.3)
            c.fill()
        for m in h.mills:
            c.strokeStyle = "#888"
            c.lineWidth = 5
            c.beginPath()
            c.moveTo(m.x - m.arm, m.y)
            c.lineTo(m.x + m.arm, m.y)
            c.stroke()
        for z in h.slopes:
            c.fillStyle = "#c9ced6"
            c.fillRect(z.x, z.y, z.w, z.h)
        for k in h.kickers:
            c.fillStyle = "#d98614"
            c.fillRect(k.x, k.y, k.w, k.h)
        for s in h.spinners:
            c.fillStyle = "#ffc2d6"
            c.beginPath()
            c.arc(s.x, s.y, s.r, 0, 6.3)
            c.fill()
        if h.jaw:
            c.fillStyle = "#fff0bd"
            c.strokeStyle = "#482319"
            c.lineWidth = 4
            c.beginPath()
            c.arc(h.jaw.x,h.jaw.y,h.jaw.r,0,6.3)
            c.fill()
            c.stroke()
        for k in h.cookies or []:
            c.fillStyle = "#2a1a12"
            hx: const = k.r if k.lx else k.th / 2
            hy: const = k.th / 2 if k.lx else k.r
            c.fillRect(k.x - hx, k.y - hy, 2 * hx, 2 * hy)
        for g in h.gates:
            c.fillStyle = "#55311c"
            c.fillRect(
                g.x - (g.ha if g.lx else g.hb),
                g.y - (g.hb if g.lx else g.ha),
                2 * (g.ha if g.lx else g.hb),
                2 * (g.hb if g.lx else g.ha),
            )

        def _callback_24(p, i):
            pc: const = PIPECOL[i % PIPECOL.length]
            c.strokeStyle = pc
            c.lineWidth = 8
            c.beginPath()
            c.moveTo(p.ax, p.ay)
            c.lineTo(p.bx, p.by)
            c.stroke()
            c.fillStyle = pc
            for [x, y] in [[p.ax, p.ay], [p.bx, p.by]]:
                c.beginPath()
                c.arc(x, y, p.r + 3, 0, 6.3)
                c.fill()

        h.pipes.forEach(_callback_24)
        for o in h.obRuns or []:
            c.strokeStyle = "#e0263a"
            c.lineWidth = 7
            c.setLineDash([10, 7])
            c.beginPath()
            c.moveTo(o.x0, o.y0)
            c.lineTo(o.x1, o.y1)
            c.stroke()
            c.setLineDash([])
        for bb in h.bears or []:
            [c2, r2] = unpack(bb.cell)
            c.fillStyle = "#5a3a24"
            c.beginPath()
            c.arc((c2 + 0.5) * CELL, (r2 + 0.5) * CELL, CELL * 0.55, 0, 6.3)
            c.fill()
        for w in h.worms or []:
            c.strokeStyle = "#ff4f6d"
            c.lineWidth = 9
            c.beginPath()
            c.moveTo(w.bx, w.by)
            c.lineTo(w.bx + w.nx * w.len, w.by + w.ny * w.len)
            c.stroke()
        for k in h.toasters or []:
            c.fillStyle = "#c9ced6"
            a: const = 15
            b: const = k.half
            c.fillRect(
                k.x - (a if k.ux else b),
                k.y - (b if k.ux else a),
                2 * (a if k.ux else b),
                2 * (b if k.ux else a),
            )
        for cd in h.candies or []:
            c.fillStyle = "#ff8a1f" if cd.col % 2 else "#e3263b"
            c.beginPath()
            c.arc(cd.x, cd.y, cd.r * 0.8, 0, 6.3)
            c.fill()
        if h.holeWarp:
            w: const = h.holeWarp
            c.fillStyle = "#2f8fdc"
            c.beginPath()
            c.arc(w.ax, w.ay, CUPR + 3, 0, 6.3)
            c.fill()
            c.fillStyle = "#6b4a2e"
            c.beginPath()
            c.arc(w.bx, w.by, CUPR + 3, 0, 6.3)
            c.fill()
        if h.shortcut:
            c.fillStyle = "#e8532b"
            c.beginPath()
            c.arc(h.shortcut.x, h.shortcut.y, h.shortcut.r + 4, 0, 6.3)
            c.fill()
            c.strokeStyle = "#e8532b"
            c.lineWidth = 3
            c.setLineDash([8, 8])
            c.beginPath()
            c.moveTo(h.shortcut.x, h.shortcut.y)
            c.lineTo(h.cup.x, h.cup.y)
            c.stroke()
            c.setLineDash([])
        c.fillStyle = "#bfe3ff"
        c.beginPath()
        c.arc(h.tee.x, h.tee.y, 10, 0, 6.3)
        c.fill()
        c.fillStyle = "#111"
        c.beginPath()
        c.arc(h.cup.x, h.cup.y, CUPR, 0, 6.3)
        c.fill()

    last: let = performance.now()
    acc: let = 0
    rdy: let = False

    def cookieRespawn():
        recordRisk(True)
        ball = {"x": hole.tee.x, "y": hole.tee.y, "sx": hole.tee.x, "sy": hole.tee.y,
                "vx": 0, "vy": 0, "spawnTime": gt}
        lastShot = {"x": ball.x, "y": ball.y, "s": strokes}
        drag = None
        swing = None
        aim = None
        preview = None
        state = "play"
        beep(145, 0.12, "triangle")
        say("#toast", "🍪 Chomp! Back to the tee · No penalty", 2.2)
        hud()
        if strokes >= 10:
            finishHole(True)

    def frame(now):
        dt: const = Math.min(0.05, (now - last) / 1000)
        last = now
        if (selectElement("#settings").style.display == "flex" or document.hidden) or not [
            "play",
            "title",
            "swing",
            "sunk",
            "grab",
            "roll",
            "ride",
        ].includes(state):
            requestAnimationFrame(frame)
            return
        if state == "title":
            gt += dt
        if (hole and run) and (
            (
                (((state == "play" or state == "roll") or state == "sunk") or state == "swing")
                or state == "ride"
            )
            or state == "grab"
        ):
            acc = Math.min(0.1, acc + dt)
            while acc >= DT:
                acc -= DT
                if (state == "play" or state == "swing") and jawCaught(hole,ball,gt):
                    cookieRespawn()
                    gt += DT
                    continue
                if state == "grab":
                    grab.t += DT
                    if grab.t >= grab.d:
                        grab = None
                        ball.x = hole.tee.x
                        ball.y = hole.tee.y
                        ball.vx = assign(ball.vy, 0)
                        ball.sx = ball.x
                        ball.sy = ball.y
                        lastShot = {"x": ball.x, "y": ball.y, "s": strokes}
                        state = "play"
                        hud()
                        beep(690, 0.1)
                        say("#toast", "Back to tee · No penalty", 1.45)
                        if strokes >= 10:
                            finishHole(True)
                    gt += DT
                    continue
                if (
                    (
                        (
                            (state == "play" or state == "roll")
                            or ((state == "swing" and swing) and (not swing.fired))
                        )
                        and (not warp)
                    )
                    and (not ball.air)
                ) and hole.bears.length:
                    gi: const = bearGrab(hole, ball, gt)
                    if gi >= 0:
                        recordRisk(True)
                        bb: const = hole.bears[gi]
                        vx: const = ball.x - bb.mx
                        vy: const = ball.y - bb.my
                        grab = {
                            "i": gi,
                            "t": 0,
                            "d": 0.86,
                            "dist": Math.hypot(vx, vy),
                            "phi": Math.atan2(vx * -bb.ny + vy * bb.nx, vx * bb.nx + vy * bb.ny),
                        }
                        state = "grab"
                        ball.vx = assign(ball.vy, 0)
                        drag = None
                        aim = None
                        preview = None
                        swing = None
                        beep(158, 0.12, "triangle", 0.13)
                        swoosh(1.15, 0.54)
                        say("#toast", "The bear caught you!", 1.2)
                        gt += DT
                        continue
                if (
                    (
                        (
                            (
                                (state == "play" or ((state == "swing" and swing) and (not swing.fired)))
                                and (not ball.vx)
                            )
                            and (not ball.vy)
                        )
                        and (not ball.air)
                    )
                    and zoneAt(hole, ball.x, ball.y) == "water"
                ) and (not onCandy(hole, ball.x, ball.y, gt, popt())):
                    plop()
                    splash3(ball.x, ball.y, 0)
                    ls: const = (
                        lastShot
                        if lastShot and zoneAt(hole, lastShot.x, lastShot.y) != "water"
                        else hole.tee
                    )
                    ball.x = ls.x
                    ball.y = ls.y
                    ball.vx = assign(ball.vy, 0)
                    ball.sx = ball.x
                    ball.sy = ball.y
                    state = "play"
                    drag = None
                    aim = None
                    preview = None
                    swing = None
                    say("#toast", "🍬 The mint sank! Retry your shot · No penalty", 2.2)
                    hud()
                    gt += DT
                    continue
                if (
                    (state == "play" or ((state == "swing" and swing) and (not swing.fired)))
                    and (not ball.vx)
                ) and (not ball.vy):
                    pushed: const = kinematicPush(ball, hole, gt)
                    if pushed:
                        ball.chocolateWait = None
                        ball.rolling = 1
                        state = "roll"
                        drag = None
                        aim = None
                        preview = None
                        swing = None
                        lastShot = lastShot or {"x": ball.x, "y": ball.y, "s": strokes}
                        ball.sx = ball.x
                        ball.sy = ball.y
                        beep(240, 0.06, "square", 0.05)
                        say("#toast", "🍞 Popped out of bounds!" if ball.toastFlight else "⚠️ Wait for the ball to stop", 1.6)
                        gt += DT
                        continue
                if ((state == "play" and (not ball.air)) and (not ball.vx)) and (not ball.vy):
                    if zoneAt(hole, ball.x, ball.y) != "chocolate":
                        ball.chocolateWait = None
                    elif camLocked:
                        ball.chocolateWait = coalesce(ball.chocolateWait, -1) + 1
                        limit: const = chocolateLimit(run.perks)
                        if ball.chocolateWait == 0:
                            say("#toast", interpolate("Chocolate bunker! Shoot within ", limit, " seconds."), limit)
                        if ball.chocolateWait >= Math.round(limit / DT):
                            ball = {"x": hole.tee.x, "y": hole.tee.y, "vx": 0, "vy": 0}
                            drag = None
                            aim = None
                            preview = None
                            say("#toast", "Time expired · Back to tee · No penalty", 2.5)
                            hud()
                if state == "ride":
                    ride.t += DT
                    if ride.t >= ride.d:
                        ball.x = hole.cup.x
                        ball.y = hole.cup.y
                        ball.vx = assign(ball.vy, 0)
                        ride = None
                        state = "sunk"
                        sinkT = 0
                        beep(880, 0.25, "sine", 0.1)
                        setTimeout(lambda: beep(1175, 0.3, "sine", 0.1), 120)
                    gt += DT
                    continue
                if state == "roll" and warp:
                    warp.t += DT
                    if warp.t >= warp.d:
                        warp = None
                        beep(990, 0.08, "triangle")
                    gt += DT
                    continue
                if state == "roll":
                    ball.rolling += 1
                    wasAir: const = not not ball.air
                    toasted: const = ball.toastFlight
                    r: const = step(ball, hole, gt, {**popt(), "opening": strokes == 1, "shot": strokes})
                    if r == 5:
                        cookieRespawn()
                        gt += DT
                        continue
                    if toasted and not ball.toastFlight:
                        splash3(ball.obx, ball.oby, -8.5)
                        plop()
                        ball = {"x": hole.tee.x, "y": hole.tee.y, "vx": 0, "vy": 0, "sx": hole.tee.x, "sy": hole.tee.y, "spawnTime": gt}
                        state = "play"
                        say("#toast", "New ball at the tee · No penalty", 1.6)
                        hud()
                        if strokes >= 10:
                            finishHole(True)
                        gt += DT
                        continue
                    if not wasAir and ball.air:
                        if ball.toastFlight:
                            say("#toast", "🍞 Popped out of bounds!", 1.6)
                        beep(520, 0.18, "sine", 0.06)
                    if r == 4:
                        recordRisk(True)
                        state = "play"
                        say("#toast", "🥛 Out of bounds! Retry · No penalty", 2.4)
                        plop()
                        if loose_ne(ball.obx, None):
                            splash3(ball.obx, ball.oby, -8.5)
                        hud()
                        if strokes >= 10:
                            finishHole(True)
                        gt += DT
                        continue
                    hw: const = (r == 3 and ball.warp == hole.pipes.length) and hole.holeWarp
                    if hw:
                        say("#toast", "🕳️ Taking the tunnel to the green", 2)
                        rumble(1.05)
                        setTimeout(lambda: beep(620, 0.12, "sine", 0.08), 1000)
                    if r == 3:
                        warp = {"i": ball.warp, "t": 0, "d": 1.2 if hw else 0.6}
                        if not hw:
                            beep(330, 0.12, "sine", 0.07)
                            setTimeout(lambda: beep(440, 0.1, "sine", 0.07), 90)
                    if ball.hit:
                        if ball.hit > 30:
                            beep(180 + Math.min(300, ball.hit), 0.04, "square", 0.04)
                        ball.hit = 0
                    if ball.pin:
                        pinball(ball.pin)
                        bumpPop(ball.pinIdx)
                        ball.pin = 0
                    if r == 1:
                        recordRisk(False)
                        state = "sunk"
                        sinkT = 0
                        beep(880, 0.25, "sine", 0.1)
                        setTimeout(lambda: beep(1175, 0.3, "sine", 0.1), 120)
                    elif r == 2:
                        recordRisk(True)
                        plop()
                        splash3(ball.x, ball.y, 0)
                        say("#toast", "🥛 Splash! Retry · No penalty", 2)
                        ball.x = lastShot.x
                        ball.y = lastShot.y
                        ball.vx = assign(ball.vy, 0)
                        ball.air = 0
                        state = "play"
                        hud()
                        if strokes >= 10:
                            strokes = 10
                            finishHole(True)
                    elif (not ball.air and ball.vx == 0) and ball.vy == 0:
                        if hole.jaw and inJaw(hole.jaw,ball.x,ball.y):
                            say("#toast", "🍪 Escape the cream before the cookie closes!", 1.8)
                        else:
                            recordRisk(False)
                        S: const = hole.shortcut
                        atBalloon: const = S and Math.hypot(ball.x - S.x, ball.y - S.y) < S.r
                        if atBalloon and not shortcutReady(hole, strokes):
                            say("#toast", "On par 5 the balloon opens on your second shot.", 2.5)
                        if atBalloon and shortcutReady(hole, strokes):
                            state = "ride"
                            ride = {"t": 0, "d": 3.2}
                            say("#toast", "🎈 Balloon ride to the cup!", 2.6)
                            beep(660, 0.12)
                            setTimeout(lambda: beep(990, 0.15), 130)
                        else:
                            state = "play"
                            if strokes >= 10:
                                finishHole(True)
                    elif not warp and ball.rolling >= Math.round(10 / DT):
                        _fields_25: const = reliefLie(hole, ball)
                        x: const = _fields_25.x
                        y: const = _fields_25.y
                        ball = {"x": x, "y": y, "vx": 0, "vy": 0}
                        state = "play"
                        say("#toast", "Ball moved to safety · No penalty", 2.5)
                        hud()
                        if strokes >= 10:
                            finishHole(True)
                gt += DT
            if swing:
                swing.t += dt
                T1: const = 0.13
                T2: const = 0.3
                if swing.t < T1:
                    u: const = swing.t / T1
                    swing.d = swing.d0 - (swing.d0 - (R + 2.5)) * u * u
                else:
                    if not swing.fired and state == "swing":
                        fireShot()
                    u: const = Math.min(1, (swing.t - T1) / (T2 - T1))
                    swing.d = R + 2.5 - u * 14
                if swing.t > T2 + 0.12:
                    swing = None
            if state == "sunk":
                sinkT += dt
                if sinkT > 0.9 and (not ov.innerHTML):
                    finishHole(False)
            if state != "sunk":
                gimmickCues(gt)
        computeAim()
        tuneResolution(dt)
        mobileFrame()
        try:
            update3D(
                dt,
                gt,
                {
                    "heavy": optional(run).perks.heavy,
                    "ball": ball,
                    "state": state,
                    "sinkT": sinkT,
                    "aim": aim,
                    "swing": swing,
                    "preview": preview,
                    "warp": warp,
                    "ride": ride,
                    "grab": grab,
                },
            )
        except Exception as e:
            if not window._e3:
                window._e3 = 1
                console.error("render", e)
        requestAnimationFrame(frame)

    try:
        init3D()
        rdy = True
    except Exception as e:
        document.body.insertAdjacentHTML(
            "beforeend",
            '<div style="position:fixed;inset:0;display:flex;align-items:center;justify-content:center;background:#10331f;color:#fff;padding:24px;text-align:center">WebGL is unavailable on this device.</div>',
        )
