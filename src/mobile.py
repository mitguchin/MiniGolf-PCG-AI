"""Python source for the mobile browser module. Compile with build.py."""


def browser_module():
    picnic: const = BAKED_DATA
    icon: const = lambda d: (
        '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round">'
        + d
        + "</svg>"
    )
    flagIcon: const = icon('<path d="M5 21V3l15 5-15 5" fill="#ff6544"/><path d="M2 21h7"/>')
    gear: const = icon(
        '<circle cx="12" cy="12" r="7" stroke-width="4"/><circle cx="12" cy="12" r="2"/>'
        + Array.kw__from(
            {"length": 8},
            lambda _, i: '<path transform="rotate(' + i * 45 + ' 12 12)" stroke-width="4" d="M12 3v-1"/>',
        ).join("")
    )
    cards: const = icon('<rect x="4" y="4" width="16" height="16" rx="3"/><path d="M8 9h8M8 13h8M8 16h3"/>')
    lockIcon: const = lambda free: icon(
        '<rect x="5" y="10" width="14" height="11" rx="3"/><path d="M8 10V7a4 4 0 0 1 8 0'
        + ("" if free else "v3")
        + 'M12 15v2"/>'
    )
    volumeIcon: const = lambda: icon(
        '<path d="M3 9h4l5-4v14l-5-4H3z" fill="currentColor"/><path d="'
        + ("M16 9q3 3 0 6M19 5q6 7 0 14" if snd else "M16 10l5 5m0-5-5 5")
        + '"/>'
    )

    def titleScreen():
        state = "title"
        hole = None
        run = None
        hideBanner()
        closeSettings()
        drag = assign(aim, assign(preview, assign(swing, assign(warp, assign(ride, assign(grab, None))))))
        ptrs.clear()
        panPt = assign(pinch, None)
        document.body.classList.add("home")
        selectElement("#toast").style.opacity = 0
        saved: let = readLocal()
        if rdy:
            h: const = unpackHole(picnic.holes[0])
            build3D(h)
            ball = {**h.tee, "vx": 0, "vy": 0}
        showOv(
            interpolate(
                '<div id="welcome">\n    <button class="round" id="options" aria-label="Settings">',
                gear,
                '</button>\n    <div class="brand"><div>Mini Mini</div><strong>GOLF</strong><i>✦</i><i>✦</i>\n    <span>Snack World</span></div>\n    <div class="start"><div class="eyebrow">',
                "HOLE " + (saved.i + 1) + " / 18" if saved else "18 HOLES\u3000•\u3000PAR 72",
                '</div>\n    <button class="big" id="go"><span>▶</span> ',
                "Resume" if saved else "Play",
                '</button>\n    <button id="denPlay">Practice · Holes 1–18</button> <button id="custom">',
                "New round" if saved else "Random course",
                "\u3000›</button></div></div>",
            )
        )
        selectElement("#options").onclick = openSettings
        selectElement("#denPlay").onclick = pickHole

        def _callback_1():
            beep(520, 0.08)
            document.body.classList.remove("home")
            if saved:
                resumeGame(saved)
            elif onlineGolf:
                chooseRound(None)
            else:
                resumeGame({**picnic, "phase": "perk", "i": 0})
                selectElement("#toast").style.opacity = 0

        selectElement("#go").onclick = _callback_1
        selectElement("#custom").onclick = lambda: chooseRound(saved)

    def chooseRound(saved):
        state = "menu"
        document.body.classList.remove("home")
        showOv(
            interpolate(
                '<div class="card"><div class="zone">18 HOLES\u3000·\u3000PAR 72</div><h2>New round</h2><p class="tag">',
                "Random courses use your putting history."
                if not onlineGolf
                else "With AI enabled, OpenAI receives summaries of your last "
                + learnedHoles.length
                + " holes by par, obstacle and perk, plus aggregate stats from other players, to plan all 18 holes.",
                "</p>\n  ",
                ""
                if not onlineGolf
                else '<label class="newg" style="display:block"><input type="checkbox" id="shareStats"> Share stats this round (optional)<br><small>Share averages by par to help design courses for others. Random rounds also require permission to record new shots.</small></label>\n  <p class="sub">Each AI course uses one API request billed to the host.</p>',
                '\n  <button class="big" id="tour">Snack World</button><button class="big alt" id="fresh">Generate random course</button>\n  <button class="link" id="back">Back</button></div>',
            )
        )

        def begin(tour):
            share: const = not not optional(selectElement("#shareStats")).checked

            def go():
                if not tour:
                    return notice(share)
                deleteSave()
                resumeGame({**picnic, "share": share, "phase": "perk", "i": 0})
                selectElement("#toast").style.opacity = 0

            if not saved:
                return go()
            showOv(
                '<div class="card"><h2>Start over?</h2><p>This replaces your saved round.</p><div class="yn"><button class="big alt" id="no">No</button><button class="big danger" id="yes">Yes</button></div></div>'
            )
            selectElement("#yes").onclick = go
            selectElement("#no").onclick = lambda: chooseRound(saved)

        def notice(share):
            details: const = (
                "Opt in to save shot angles, power, resets, scores, obstacles and perks to your account and workbook. Opting out prevents new play data collection and sharing. Either way, AI planning uses existing summaries. The server records your choice, course and API usage."
                if account else
                "Opt in to save new performance data on this device. Otherwise, only previous results inform the course."
            )
            showOv(
                '<div class="card"><div class="zone">Random course · 18 holes</div><h2>Shot history</h2>'
                + '<p class="tag">' + details + '</p>'
                + '<p class="sub">Resume data stays on this device. Choose one option for this round.</p>'
                + '<label class="newg" style="display:block"><input type="checkbox" id="collectPlay"> Save new results</label>'
                + '<label class="newg" style="display:block"><input type="checkbox" id="skipCollection"> Use existing history only</label>'
                + '<button class="big" id="generateMap" disabled>Generate 18 holes</button>'
                + '<button class="link" id="cancelMap">Back</button></div>'
            )
            yes: const = selectElement("#collectPlay")
            no: const = selectElement("#skipCollection")
            generate: const = selectElement("#generateMap")

            def choose(selected, other):
                if selected.checked:
                    other.checked = False
                generate.disabled = yes.checked == no.checked

            def createRound():
                if yes.checked == no.checked:
                    return
                deleteSave()
                startRun(10000 + Math.floor(Math.random() * 90000), share and yes.checked, yes.checked)

            yes.onchange = lambda: choose(yes, no)
            no.onchange = lambda: choose(no, yes)
            generate.onclick = createRound
            selectElement("#cancelMap").onclick = lambda: chooseRound(saved)

        selectElement("#tour").onclick = lambda: begin(True)
        selectElement("#fresh").onclick = lambda: begin(False)
        selectElement("#back").onclick = titleScreen

    def practiceLabel(h):
        return (
            {
                4: "Pipe putt",
                8: "Chomping Cookie",
                9: "Jump & paw",
                10: "Balloon",
                12: "Candy maze",
                13: "Honey cave",
                16: "Chocolate gate",
                17: "Gummies & pipes",
            }[h.idx]
            or TN[h.types[0]]
        ) or "First putt"

    def pickHole():
        state = "menu"
        closeSettings()
        hideBanner()
        document.body.classList.remove("home")
        selectElement("#toast").style.opacity = 0
        showOv(
            interpolate(
                '<div class="card picker"><div class="zone">SNACK WORLD · PRACTICE</div><h2>Select a hole</h2><div class="levels">Early 1–6 · Middle 7–12 · Late 13–18</div>\n <div class="tiles">',
                picnic.holes.map(
                    lambda h, i: interpolate(
                        '<button data-hole="',
                        i + 1,
                        '"><b>',
                        String(i + 1).padStart(2, "0"),
                        "</b> PAR ",
                        h.par,
                        "<small>",
                        practiceLabel(h),
                        "</small></button>",
                    )
                ).join(""),
                '</div>\n <p>Practice does not affect your saved round.</p><button class="link" id="back">Home</button></div>',
            )
        )
        document.querySelectorAll("[data-hole]").forEach(
            lambda el: assign(el.onclick, lambda: practiceHole(+el.dataset.hole - 1))
        )
        selectElement("#back").onclick = titleScreen

    def practiceHole(i):
        document.body.classList.remove("home")
        closeSettings()
        hideOv()
        checkpoint = ""
        gt = 0
        ptrs.clear()
        panPt = assign(pinch, None)
        run = {
            "practice": True,
            "seed": picnic.seed,
            "i": i,
            "pars": picnic.pars,
            "scores": [],
            "perks": {},
            "mull": 0,
            "seen": construct(Set),
            "holes": picnic.holes.map(unpackHole),
        }
        hole = run.holes[i]
        build3D(hole)
        startHole()
        if hole.bears.length:
            say("#toast", "Stay clear of the bear paw!", 2.6)

    def practiceResult(pickup):
        state = "result"
        showOv(
            interpolate(
                '<div class="card"><div class="zone">',
                run.i + 1,
                " · Practice · PAR ",
                hole.par,
                "</div><h2>",
                "Practice complete" if pickup else rating(strokes, hole.par)[0],
                " · ",
                strokes,
                ' strokes</h2><button class="big" id="retryDen">Retry</button><button class="big alt" id="choose">Pick a hole</button><button class="link" id="denHome">Home</button></div>',
            )
        )
        selectElement("#retryDen").onclick = lambda: practiceHole(run.i)
        selectElement("#choose").onclick = pickHole
        selectElement("#denHome").onclick = titleScreen

    def scorePanel():
        if optional(run).practice:
            if not drag:
                pickHole()
            return
        if not run or drag:
            return
        p: const = selectElement("#settings")
        p.innerHTML = interpolate(
            '<div class="card"><div class="zone">',
            ZONES[Math.floor(run.i / 6)],
            '</div><h2>Scorecard</h2>\n  <div class="grid">',
            run.pars.map(
                lambda par, i: interpolate(
                    '<div class="sc ',
                    "active" if i == run.i else "",
                    '"><small>H',
                    i + 1,
                    "</small><b>",
                    coalesce(optional(run.scores[i]).strokes, strokes if run.i == i else "–"),
                    "</b><small>P",
                    par,
                    " " + holeDelta(run.scores[i].strokes - par) if run.scores[i] else "",
                    "</small></div>",
                )
            ).join(""),
            "</div>\n  <b>Completed ",
            run.scores.length,
            " / 18\u3000·\u3000",
            fmt(totalRel()),
            '</b>\n  <div class="tag">',
            aiText(hole.ai),
            "<br> Hole ",
            run.i + 1,
            "\u3000",
            holeName(hole.sig),
            "</div>\n  ",
            hole.types.filter(lambda k: GDESC[k])
            .map(lambda k: '<div class="newg">' + GDESC[k] + "</div>")
            .join(""),
            '\n  <p class="sub">Drag back on empty space to aim and release to shoot.<br>Pinch to zoom or unlock to pan.<br>Out of bounds or in juice? Return to your last spot without penalty.</p>\n  <button class="big" id="closeCard">Continue</button></div>',
        )
        p.style.display = "flex"
        selectElement("#closeCard").onclick = closeSettings

    checkpoint: let = ""
    displayKey: let = ""

    def mobileFrame():
        if not run or not hole:
            return
        if (camLocked and window.innerHeight > 540) and state == "play":
            loc: const = construct(THREE.Vector3, ball.x, hAt(hole, ball.x, ball.y) + R, ball.y).project(
                camera
            )
            target: const = construct(
                THREE.Vector3, hole.cup.x, hAt(hole, hole.cup.x, hole.cup.y), hole.cup.y
            ).project(camera)
            right: const = lambda v: (v.x > 0.61 and v.y < -0.25) and v.y > -1
            shift: const = right(loc) or (right(target) and loc.x > -0.6)
            selectElement("#zoom").classList.toggle("west", shift)
        power: const = Math.round(aim.p * 100) if aim else 0
        key: const = [state, power, camLocked, strokes, run.i, run.mull].join("/")
        if key != displayKey:
            displayKey = key
            selectElement("#hint").textContent = (
                "Pan mode · Lock to shoot"
                if not camLocked
                else "Release to shoot · Return to cancel"
                if aim
                else ("Drag back and release to shoot" if run.practice else "Drag back and release")
                if state == "play"
                else "In the cup!"
                if state == "sunk"
                else "Wait for the ball to stop"
            )
            selectElement("#fill").style.width = power + "%"
            selectElement("#pct").textContent = power + "%"
            selectElement("#course").textContent = (
                run.i + 1 + " · Practice · " + practiceLabel(hole)
                if run.practice
                else ZONES[Math.floor(run.i / 6)] + "  ·  " + holeName(hole.sig)
            )
            hud()
        if (state == "play" and (not drag)) and (not run.practice):
            k: const = [run.seed, run.i, strokes, ball.x, ball.y, run.mull].join("/")
            if k != checkpoint:
                checkpoint = k
                saveGame()

    def setupMobile():
        selectElement("#bSet").innerHTML = gear
        selectElement("#scores").innerHTML = cards
        selectElement("#scores").onclick = scorePanel
        selectElement("#bSnd").innerHTML = volumeIcon()

        def _callback_4():
            snd = not snd
            selectElement("#bSnd").innerHTML = volumeIcon()
            applyVol()

        selectElement("#bSnd").onclick = _callback_4
        selectElement("#fit").innerHTML = icon(
            '<path d="M4 9V4h5m6 0h5v5m0 6v5h-5m-6 0H4v-5"/><circle cx="12" cy="12" r="2"/>'
        )

        def _callback_5():
            setCamLock(True)
            zoomT = 1
            syncCamUI()

        selectElement("#fit").onclick = _callback_5
        syncCamUI()

        def _callback_6():
            drag = assign(aim, assign(preview, assign(pinch, assign(panPt, None))))
            ptrs.clear()

        addEventListener("blur", _callback_6)
        if rdy:
            if window.ResizeObserver:
                construct(ResizeObserver, resize3D).observe(stageEl)
            else:
                window.addEventListener("resize", resize3D)
            requestAnimationFrame(frame)
        beginSession()

    setupMobile()
