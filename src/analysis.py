"""Python source for the analysis browser module. Compile with build.py."""


def browser_module():

    def readList(key):
        try:
            a: const = JSON.parse(localStorage.getItem(accountKey(key)))
            return a if Array.isArray(a) else []
        except Exception as _unused_1:
            return []

    learnedHoles: let = readList("golfHolesV1")
    designReports: let = readList("golfDesignsV1")

    def persistList(key, items):
        try:
            localStorage.setItem(accountKey(key), JSON.stringify(items))
            return True
        except Exception as _unused_2:
            return False

    def rememberHole(round, h, pickup):
        if learnedHoles.some(lambda x: x.id == round.recordId):
            return
        shots: const = round.shots
        row: const = {
            "id": round.recordId,
            "par": h.par,
            "perk": round.perk or (Object.keys(round.perks).find(lambda key: round.perks[key]) or "none" if round.perks else "unknown"),
            "mechanic": h.sig[0] or "plain",
            "pickup": not not pickup,
            "shots": shots.length,
            "power": 0,
            "power2": 0,
            "offset": 0,
            "returns": 0,
        }
        for [_unused_3, power, offset, failed] in shots:
            row.power += power
            row.power2 += power * power
            row.offset += offset
            row.returns += 1 if failed else 0
        learnedHoles = [row, *learnedHoles].slice(0, 90)
        persistList("golfHolesV1", learnedHoles)

    def personalStats():
        groups: const = []

        def add(group, rows):
            if not rows.length:
                return
            groups.push(personalSummary(group, rows))

        for p in [3, 4, 5]:
            add("par" + p, learnedHoles.filter(lambda r: r.par == p))
        for k in construct(Set, learnedHoles.map(lambda r: r.mechanic)):
            add(k, learnedHoles.filter(lambda r: r.mechanic == k))
        for perk in ["none","heavy","light","aim","magnet"]:
            add("perk_"+perk,learnedHoles.filter(lambda row: row.perk==perk))
        return groups

    def modelForHole(h, m):
        similar: const = learnedHoles.filter(lambda r: r.par == h.par or r.mechanic == h.sig[0]).slice(0, 6)
        risk: const = similar.reduce(lambda sum, r: sum + (1 if r.pickup else r.returns / r.shots), 0)
        return {**m, "samples": m.samples + similar.length, "bad": m.bad + risk}

    def rememberDesign(seed, data, personal):

        def _callback_4(p):
            a: const = data.community[p]
            return {
                "par": p,
                "players": a.players,
                "holes": a.holes,
                "meanStrokes": a.meanStrokes,
                "meanPower": a.meanPower,
            }

        row: const = {
            "seed": seed,
            "time": Date.now(),
            "usage": data.usage,
            "model": data.model,
            "personal": personal.filter(lambda a: RegExp("^par[345]$", "").test(a.group)),
            "community": [3, 4, 5].map(_callback_4),
        }
        designReports = [row, *designReports].slice(0, 50)
        persistList("golfDesignsV1", designReports)
        return row

    def completeReport(row, exact):
        row.exact = exact
        persistList("golfDesignsV1", designReports)

    def tokenLine(u):
        return (
            "Input "
            + u.input_tokens.toLocaleString()
            + " · Output "
            + u.output_tokens.toLocaleString()
            + " · Total "
            + u.total_tokens.toLocaleString()
            + " tokens"
        )

    def learningLine(a):
        return (
            "PAR "
            + a.group[3]
            + " · "
            + a.holes
            + " holes · Avg "
            + coalesce(a.meanStrokes, "–")
            + " strokes · Power "
            + a.meanPower
            + "%<br>Mean deviation "
            + a.meanCupDeviation
            + "° · Resets "
            + a.returnPct
            + "% · Pickups "
            + a.pickups
            + " times"
        )

    def openDesignHistory():
        settings: const = selectElement("#settings")
        total: const = designReports.reduce(lambda n, r: n + r.usage.total_tokens, 0)
        personal: const = personalStats().filter(lambda a: RegExp("^par[345]$", "").test(a.group))
        settings.innerHTML = interpolate(
            '<div class="card reports"><h2>AI course stats</h2>\n    <div class="sub">Last ',
            designReports.length,
            " runs · ",
            total.toLocaleString(),
            " tokens</div>\n    <h3>Your next course profile</h3>\n    ",
            personal.map(lambda a: "<p>" + learningLine(a) + "</p>").join("")
            or "<p>Finish a regular hole to see your stats.</p>",
            "\n    <h3>Course history</h3>\n    ",
            designReports.map(
                lambda r, i: interpolate(
                    "<details ",
                    "" if i else "open",
                    "><summary>",
                    construct(Date, r.time).toLocaleString("en-US"),
                    "<br>",
                    tokenLine(r.usage),
                    "</summary>\n      <p>RUN #",
                    r.seed,
                    " · ",
                    "No validation data" if loose_eq(r.exact, None) else "Plan match " + r.exact + "/18 holes",
                    "</p>\n      <b>Your stats at generation</b>\n      ",
                    r.personal.map(lambda a: "<p>" + learningLine(a) + "</p>").join("")
                    or "<p>Unknown</p>",
                    "\n      <b>Other players</b>\n      ",
                    r.community.map(
                        lambda a: (
                            "<p>PAR "
                            + a.par
                            + " · "
                            + (
                                a.players
                                + " players · "
                                + a.holes
                                + " holes · Avg "
                                + coalesce(a.meanStrokes, "–")
                                + " strokes · Power "
                                + a.meanPower
                                + "%"
                                if a.holes
                                else "Unknown"
                            )
                            + "</p>"
                        )
                    ).join(""),
                    "\n    </details>",
                )
            ).join("")
            or "<p>Generate an AI round to see token usage.</p>",
            '\n    <button class="big alt" id="reportsBack">Back to settings</button></div>',
        )
        selectElement("#reportsBack").onclick = openSettings
