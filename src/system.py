"""Python source for the system browser module. Compile with build.py."""


def browser_module():
    bgmBus: let = None
    sfxBus: let = None
    bgmOn: let = False
    SETKEY: const = "mgr_settings_v1"
    SAVEKEY: const = "coach_round_v6"
    vol: let = {"bgm": 0.5, "sfx": 0.8}
    try:
        Object.assign(vol, JSON.parse(localStorage.getItem(SETKEY) or "{}"))
    except Exception as e:
        pass

    def audio():
        if not AC:
            AC = construct(window.AudioContext or window.webkitAudioContext)
            bgmBus = AC.createGain()
            sfxBus = AC.createGain()
            bgmBus.connect(AC.destination)
            sfxBus.connect(AC.destination)
            applyVol()
        if AC.state == "suspended":
            AC.resume()
        return AC

    def applyVol():
        if not AC:
            return
        m: const = 1 if snd else 0
        bgmBus.gain.setTargetAtTime(vol.bgm * m * 0.55, AC.currentTime, 0.05)
        sfxBus.gain.setTargetAtTime(vol.sfx * m, AC.currentTime, 0.05)

    def saveSettings():
        try:
            localStorage.setItem(SETKEY, JSON.stringify(vol))
        except Exception as e:
            pass

    BGM: const = {"bpm": 112, "step": 0, "next": 0, "timer": None, "noise": None}
    MEL: const = [
        [76, 79, 84, 79, 81, 79, 76, 74],
        [72, 76, 81, 79, 76, 0, 74, 76],
        [77, 81, 84, 81, 79, 77, 76, 77],
        [79, 0, 71, 74, 79, 77, 76, 74],
        [76, 76, 79, 84, 83, 84, 79, 76],
        [81, 79, 76, 72, 74, 76, 72, 69],
        [77, 79, 81, 84, 86, 84, 81, 77],
        [79, 81, 83, 86, 84, 0, 0, 0],
    ]
    BELL: const = [
        [0, 0, 88, 0, 0, 0, 91, 0],
        [0, 0, 88, 0, 84, 0, 0, 0],
        [0, 0, 89, 0, 0, 0, 93, 0],
        [0, 0, 91, 0, 86, 0, 0, 0],
    ]
    CH: const = [[60, 64, 67], [57, 60, 64], [53, 57, 60], [55, 59, 62]]
    ROOT: const = [36, 33, 29, 31]
    hz: const = lambda n: 440 * Math.pow(2, (n - 69) / 12)

    def tone(t, f, type, v, dec, att):
        o: const = AC.createOscillator()
        g: const = AC.createGain()
        o.type = type
        o.frequency.setValueAtTime(f, t)
        g.gain.setValueAtTime(0.0001, t)
        g.gain.linearRampToValueAtTime(v, t + (att or 0.005))
        g.gain.exponentialRampToValueAtTime(0.0001, t + dec)
        o.connect(g)
        g.connect(bgmBus)
        o.start(t)
        o.stop(t + dec + 0.02)

    def noiseHit(t, v, dec, freq, type):
        if not BGM.noise:
            b: const = AC.createBuffer(1, AC.sampleRate * 0.5, AC.sampleRate)
            d: const = b.getChannelData(0)
            for i in range(0, d.length):
                d[i] = Math.random() * 2 - 1
            BGM.noise = b
        s: const = AC.createBufferSource()
        f: const = AC.createBiquadFilter()
        g: const = AC.createGain()
        s.buffer = BGM.noise
        f.type = type
        f.frequency.value = freq
        g.gain.setValueAtTime(v, t)
        g.gain.exponentialRampToValueAtTime(0.0001, t + dec)
        s.connect(f)
        f.connect(g)
        g.connect(bgmBus)
        s.start(t)
        s.stop(t + dec + 0.02)

    def kick(t):
        o: const = AC.createOscillator()
        g: const = AC.createGain()
        o.frequency.setValueAtTime(130, t)
        o.frequency.exponentialRampToValueAtTime(45, t + 0.12)
        g.gain.setValueAtTime(0.32, t)
        g.gain.exponentialRampToValueAtTime(0.0001, t + 0.16)
        o.connect(g)
        g.connect(bgmBus)
        o.start(t)
        o.stop(t + 0.18)

    def marimba(t, n, v):
        f: const = hz(n)
        tone(t, f, "sine", v, 0.42)
        tone(t, f * 4, "sine", v * 0.13, 0.12)

    def bgmStep(i, t):
        bar: const = Math.floor(i / 8) % 8
        e: const = i % 8
        loop: const = Math.floor(i / 64)
        c: const = bar % 4
        m: const = MEL[bar][e]
        if m:
            marimba(t, m - 12 if loop % 2 else m, 0.11 if loop % 2 else 0.13)
        if loop % 2:
            bl: const = BELL[c][e]
            if bl:
                tone(t, hz(bl), "triangle", 0.05, 0.5)
        if e == 2 or e == 6:
            for n in CH[c]:
                tone(t + 0.004 * (n % 3), hz(n), "triangle", 0.035, 0.22)
        r: const = ROOT[c]
        if e == 0 or e == 3:
            tone(t, hz(r), "triangle", 0.16, 0.32)
        if e == 4:
            tone(t, hz(r + 7), "triangle", 0.13, 0.28)
        if e == 6:
            tone(t, hz(r + 12), "triangle", 0.1, 0.2)
        if e == 0 or e == 4:
            kick(t)
        noiseHit(t, 0.05 if e % 2 else 0.025, 0.045, 7500, "highpass")
        if e == 2 or e == 6:
            noiseHit(t, 0.07, 0.12, 1800, "bandpass")

    def bgmStart():
        audio()
        if bgmOn:
            return
        bgmOn = True
        BGM.next = AC.currentTime + 0.1

        def _callback_1():
            if not AC or AC.state != "running":
                return
            st: const = 60 / BGM.bpm / 2
            while BGM.next < AC.currentTime + 0.18:
                bgmStep(increment(BGM.step), BGM.next)
                BGM.next += st

        BGM.timer = setInterval(_callback_1, 25)

    def _callback_2():
        if not AC:
            return
        if document.hidden:
            AC.suspend()
        else:
            AC.resume()
            BGM.next = AC.currentTime + 0.1

    document.addEventListener("visibilitychange", _callback_2)

    def _callback_3():
        try:
            bgmStart()
        except Exception as e:
            pass

    document.addEventListener("pointerdown", _callback_3, {"once": True, "capture": True})

    def canSave():
        return (not not run and ["play", "intro", "result", "perk", "ready"].includes(state)) and (
            not (state == "play" and (ball.vx or ball.vy))
        )

    def openSettings():
        drag = assign(aim, assign(preview, None))
        p: const = selectElement("#settings")
        inRun: const = (not not run and state != "title") and state != "end"
        p.innerHTML = interpolate(
            '<div class="card"><h2>Settings</h2>\n  ',
            interpolate(
                '<div class="sub" id="activeUser"></div>\n    <button class="big" id="excel">Download Excel report</button>\n    <button class="link" id="logout" ',
                "disabled" if (inRun and (not canSave())) and (not run.practice) else "",
                ">Sign out</button>",
            )
            if account
            else "",
            '\n  <button class="big alt" id="designHistory">AI course stats</button>\n  <label class="sl">Music <b id="bv">',
            Math.round(vol.bgm * 100),
            '</b><input type="range" id="sBgm" min="0" max="100" value="',
            Math.round(vol.bgm * 100),
            '"></label>\n  <label class="sl">Sound effects <b id="fv">',
            Math.round(vol.sfx * 100),
            '</b><input type="range" id="sSfx" min="0" max="100" value="',
            Math.round(vol.sfx * 100),
            '"></label>\n  ',
            '<button class="big" id="leavePractice">Pick a hole</button>'
            if optional(run).practice
            else interpolate(
                '<button class="big" id="saveExit" ',
                "" if canSave() else "disabled",
                '>Save and exit</button><div class="sub" id="saveMsg">',
                "Save your progress and return home."
                if canSave()
                else "Finish generating the course to save."
                if state == "gen"
                else "Wait for the ball to stop before saving.",
                "</div>",
            )
            if inRun
            else "",
            "\n  ",
            coachStats() + '<button id="resetStats" class="link">Reset putting profile</button>'
            if not inRun and model.shots
            else "",
            '\n  <button class="big alt" id="sClose">Close</button></div>',
        )
        p.style.display = "flex"
        bindAccountButtons()
        selectElement("#designHistory").onclick = openDesignHistory

        def _callback_4(e):
            vol.bgm = e.target.value / 100
            selectElement("#bv").textContent = e.target.value
            bgmStart()
            applyVol()
            saveSettings()

        selectElement("#sBgm").oninput = _callback_4

        def _callback_5(e):
            vol.sfx = e.target.value / 100
            selectElement("#fv").textContent = e.target.value
            applyVol()
            saveSettings()

        selectElement("#sSfx").oninput = _callback_5
        selectElement("#sSfx").onchange = lambda: beep(660, 0.1)
        selectElement("#sClose").onclick = closeSettings
        if selectElement("#resetStats"):

            async def _callback_6():
                if confirm("Reset your putting profile? Scores and token history will stay."):
                    if account:
                        try:
                            await flushPlays()
                            await accountRequest("/reset", {})
                        except Exception as _unused_7:
                            alert("Check your connection.")
                            return
                    model = {**M0, "trouble": {}}
                    saveModel()
                    learnedHoles = []
                    persistList("golfHolesV1", learnedHoles)
                    for r in designReports:
                        r.personal = []
                    persistList("golfDesignsV1", designReports)
                    openSettings()

            selectElement("#resetStats").onclick = _callback_6
        if selectElement("#leavePractice"):
            selectElement("#leavePractice").onclick = pickHole
        se: const = selectElement("#saveExit")
        if se:

            async def _callback_8():
                se.disabled = True
                selectElement("#saveMsg").textContent = "Saving…"
                ok: const = await saveGame()
                selectElement("#saveMsg").textContent = "Saved!" if ok else "Could not save."
                if ok:

                    def _callback_9():
                        closeSettings()
                        titleScreen()

                    setTimeout(_callback_9, 450)
                else:
                    se.disabled = False

            se.onclick = _callback_8

    def closeSettings():
        p: const = selectElement("#settings")
        p.style.display = "none"
        p.innerHTML = ""

    KEEP: const = [
        "ai",
        "balanced",
        "par",
        "idx",
        "L",
        "w",
        "P",
        "ramp",
        "tee",
        "cup",
        "zones",
        "bumpers",
        "boosts",
        "mills",
        "pipes",
        "kickers",
        "slopes",
        "spinners",
        "gates",
        "cookies",
        "jaw",
        "shortcut",
        "well",
        "tunnel",
        "island",
        "types",
        "sig",
        "obRuns",
        "teeTrap",
        "E",
        "Esd",
        "bears",
        "worms",
        "holeWarp",
        "reserve",
        "toasters",
        "candies",
    ]

    def packHole(h):
        o: const = {}
        for k in KEEP:
            if h[k] != undefined:
                o[k] = h[k]
        o.grid = Array.kw__from(h.grid).join("")
        o.lv = Array.kw__from(h.lv).join("")
        o.open = [*h.open] if h.open else []
        return o

    def unpackHole(o):
        h: const = Object.assign({}, o)
        h.grid = Uint8Array.kw__from(o.grid, lambda ch: +ch)
        h.lv = Uint8Array.kw__from(o.lv, lambda ch: +ch)
        h.claim = construct(Uint8Array, COLS * ROWS)
        h.open = construct(Set, o.open or [])
        for k in [
            "zones",
            "bumpers",
            "boosts",
            "mills",
            "pipes",
            "kickers",
            "slopes",
            "spinners",
            "gates",
            "cookies",
            "types",
            "sig",
            "obRuns",
            "bears",
            "worms",
            "reserve",
        ]:
            h[k] = h[k] or []
        h.zones = h.zones.filter(lambda z: z.type != "ice")
        if optional(h.well).s > 0:
            h.well = None
        h.types = h.types.filter(lambda k: k != "ice" and k != "funnel")
        h.sig = h.sig.filter(lambda k: k != "ice" and k != "funnel")
        if optional(h.shortcut).kind == "boat":
            h.shortcut = {**h.shortcut, "kind": "balloon"}
            for k in ["types", "sig"]:
                h[k] = h[k].map(lambda type: "balloon" if type == "boat" else type)
        h.cells = []
        for r in range(0, ROWS):
            for c in range(0, COLS):
                if h.grid[r * COLS + c]:
                    h.cells.push({"x": (c + 0.5) * CELL, "y": (r + 0.5) * CELL})
        makeSegs(h)
        bfsDist(h)
        return h

    def snapshot():
        s: const = {
            "v": 1,
            "round": run.round,
            "mode": run.mode,
            "share": not not run.share,
            "collect": not not run.collect,
            "savedAt": Date.now(),
            "seed": run.seed,
            "pars": run.pars,
            "scores": run.scores,
            "usedPerks": run.usedPerks or [],
            "perks": run.perks,
            "mull": run.mull,
            "seen": [*run.seen],
            "curr": CURR,
            "holes": run.holes.map(packHole),
            "i": run.i,
            "phase": "start",
        }
        if state == "play":
            s.phase = "hole"
            s.strokes = strokes
            s.ball = {"x": ball.x, "y": ball.y}
            s.lastShot = lastShot
            s.shots = run.shots.slice(0, strokes)
            s.recordId = run.recordId
        elif state == "result":
            s.i = run.i + 1
            s.phase = "perk" if s.i % 6 == 0 else "start"
        elif state == "perk" and (not Object.keys(run.perks).length):
            s.phase = "perk"
        elif state == "ready":
            s.i = 0
            s.phase = "perk"
        return s

    def saveGame():
        if optional(run).practice or not canSave():
            return False
        try:
            localStorage.setItem(accountKey(SAVEKEY), JSON.stringify(snapshot()))
            return True
        except Exception as _unused_10:
            return False

    def readLocal():
        try:
            s: const = JSON.parse(localStorage.getItem(accountKey(SAVEKEY)))
            return (
                s
                if (((s and s.v == 1) and optional(s.holes).length == 18) and s.i >= 0) and s.i < 18
                else None
            )
        except Exception as _unused_11:
            return None

    def deleteSave():
        checkpoint = ""
        try:
            localStorage.removeItem(accountKey(SAVEKEY))
        except Exception as _unused_12:
            pass

    def resumeGame(s):
        CURR = s.curr.slice()
        run = {
            "round": s.round,
            "mode": s.mode,
            "share": not not s.share,
            "collect": not not s.collect,
            "seed": s.seed,
            "pars": s.pars,
            "i": s.i,
            "scores": s.scores,
            "usedPerks": PERKS.filter(lambda p: optional(s.usedPerks).includes(p.id)).map(lambda p: p.id),
            "perks": Object.fromEntries(
                PERKS.filter(lambda p: optional(s.perks)[p.id]).slice(0, 1).map(lambda p: [p.id, 1])
            ),
            "mull": 0,
            "seen": construct(Set, s.seen or []),
            "holes": s.holes.map(unpackHole),
        }
        if not s.round:
            logCourse("tour" if not s.mode or s.mode == "tour" else "local")
        hud()
        if s.phase == "hole":
            hole = run.holes[run.i]
            build3D(hole)
            startHole()
            if s.shots:
                run.shots = s.shots
                run.recordId = s.recordId
            strokes = s.strokes or 0
            ball.x = s.ball.x
            ball.y = s.ball.y
            ball.vx = assign(ball.vy, 0)
            lastShot = s.lastShot or None
            hud()
            say("#toast", "Resuming your round", 2)
        elif s.i % 6 == 0 and (
            (s.phase == "perk" or s.phase == "routes") or not Object.keys(run.perks).length
        ):
            perkScreen()
        else:
            genNext()
