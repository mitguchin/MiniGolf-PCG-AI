"""Python source for the accounts browser module. Compile with build.py."""


def browser_module():
    account: let = None
    onlineGolf: const = location.protocol != "file:" and not location.hostname.endsWith(".github.io")

    def accountKey(key):
        return "sw:" + (optional(account).id or "signed-out") + ":" + key if onlineGolf else key

    async def accountRequest(path, data):
        response: const = await fetch(
            path,
            {
                "method": "POST",
                "headers": {"Content-Type": "application/json"},
                "body": JSON.stringify({**data, "player": optional(account).id}),
            },
        )
        if not response.ok:
            raise Error(String(response.status))
        return response

    def accountForm(signup=False, message=""):
        state = "login"
        document.body.classList.add("home")
        showOv(
            interpolate(
                '<form class="card signIn" id="loginForm">\n    <div class="sub">MINI MINI GOLF · SNACK WORLD</div>\n    <h2>',
                "Sign up" if signup else "Sign in",
                '</h2>\n    <label>Username<input id="accountName" autocomplete="username" required minlength="3" maxlength="24" placeholder="3–24 English or Korean letters, digits, _ or -"></label>\n    <label>Password<input id="password" type="password" required minlength="10" maxlength="128" autocomplete="',
                "new-password" if signup else "current-password",
                '" placeholder="10–128 characters"></label>\n    ',
                '<label>Confirm password<input id="confirmPassword" type="password" required autocomplete="new-password"></label><p class="sub">This server stores shots, scores, difficulty settings and token usage. It creates an Excel workbook for each player.</p>'
                if signup
                else "",
                '\n    <div role="alert" id="loginError"></div>\n    <button class="big" id="signSubmit" type="submit">',
                "Create account" if signup else "Sign in",
                '</button>\n    <button class="link" id="switchForm" type="button">',
                "Back to sign in" if signup else "New here? Sign up",
                "</button>\n  </form>",
            )
        )
        error: const = selectElement("#loginError")
        error.textContent = message
        selectElement("#switchForm").onclick = lambda: accountForm(not signup)

        async def _callback_1(e):
            e.preventDefault()
            name: const = selectElement("#accountName").value.trim()
            password: const = selectElement("#password").value
            if signup and password != selectElement("#confirmPassword").value:
                error.textContent = "Passwords do not match."
                return
            btn: const = selectElement("#signSubmit")
            btn.disabled = True
            selectElement("#switchForm").disabled = True
            try:
                r: const = await accountRequest(
                    "/signup" if signup else "/login", {"name": name, "password": password}
                )
                await enterAccount(await r.json())
            except Exception as e:
                error.textContent = {
                    400: "Check your username and password length.",
                    409: "That username is taken.",
                    401: "Check your username or password.",
                    429: "Please try again later.",
                }[e.message] or "Check the server connection."
                btn.disabled = False
                selectElement("#switchForm").disabled = False

        selectElement("#loginForm").onsubmit = _callback_1

    async def enterAccount(profile):
        account = profile
        model = loadModel()
        learnedHoles = []
        for h in [*profile.holes].reverse():
            rememberHole(
                {"recordId": h.id, "shots": h.shots, "perk": h.perk or "unknown"}, {"par": h.par, "sig": [h.mechanic]}, h.pickup
            )
        for pending in readList("pendingGolf"):
            if (pending.path or "/record") == "/record" and pending.mode != "practice":
                rememberHole({"recordId":pending.id,"shots":pending.shots,"perk":pending.perk or "unknown"},
                             {"par":pending.par,"sig":[pending.mechanic]},pending.pickup)
        designReports = profile.reports.map(
            lambda r: {
                "time": Date.parse(r.time),
                "seed": r.seed,
                "model": r.model,
                "usage": r.usage,
                "personal": r.personal.filter(lambda a: RegExp("^par[345]$", "").test(a.group)),
                "community": [3, 4, 5].map(lambda par: {"par": par, **r.community[par]}),
            }
        )
        local: const = readList("golfDesignsV1")
        for r in designReports:
            r.exact = optional(
                local.find(lambda x: x.seed == r.seed and Math.abs(x.time - r.time) < 120000)
            ).exact
        if rdy:
            titleScreen()
        else:
            state = "title"
            showOv(
                '<div class="card"><h2>My account</h2><p>WebGL is required to play.</p><p id="activeUser"></p><button class="big" id="excel">Download Excel report</button><button class="link" id="logout">Sign out</button></div>'
            )
            bindAccountButtons()
        retryPending()

    async def beginSession():
        if not onlineGolf:
            if rdy:
                titleScreen()
            return
        try:
            r: const = await fetch("/session", {"cache": "no-store"})
            if not r.ok:
                raise Error()
            data: const = await r.json()
            if data:
                return enterAccount(data)
            accountForm()
        except Exception as _unused_2:
            accountForm(False, "Check the server connection.")

    def showSaveStatus(message):
        saveStatus = message
        node: const = document.getElementById("saveStatus")
        if node:
            node.textContent = message

    def attachSaveStatus():
        card: const = ov.querySelector(".card")
        if not card:
            return
        node: const = document.createElement("p")
        node.id = "saveStatus"
        node.className = "sub"
        node.setAttribute("role","status")
        node.textContent = saveStatus
        card.append(node)

    saveStatus: let = ""
    retryTimer: let = None

    def retryPending():
        if account and readList("pendingGolf").length:
            flushPlays().catch(syncFailed)

    def syncFailed(error):
        showSaveStatus("Waiting to sync · saved locally")
        clearTimeout(retryTimer)
        if error.message == "401":
            say("#toast","Sign in with the same account to sync your scores.",5)
        else:
            say("#toast","Saved locally. Sync will resume when you reconnect.",4)
            retryTimer = setTimeout(retryPending, 15000)

    window.addEventListener("online", retryPending)
    savingPlays: let

    async def flushPlays():
        if not account:
            return
        if savingPlays:
            return savingPlays

        async def _callback_3():
            while True:
                [next] = unpack(readList("pendingGolf"))
                if not next:
                    return
                path: const = next.path or "/record"
                await golfPost(path, next)
                rest: const = readList("pendingGolf").filter(
                    lambda h: h.qid != next.qid if next.qid else (h.id != next.id or not not h.qid))
                if not persistList("pendingGolf",rest):
                    raise Error("storage")
                if not rest.length:
                    showSaveStatus("Synced")

        def _callback_4():
            savingPlays = None

        savingPlays = _callback_3().kw__finally(_callback_4)
        return savingPlays

    def queueSave(path,item):
        if not account:
            return
        showSaveStatus("Saving…")
        pending: let = readList("pendingGolf")
        if path == "/progress" or path == "/record":
            pending = pending.filter(lambda row: row.path != "/progress" or row.id != item.id)
        entry: const = {**item,"path":path,"qid":randomId()}
        if persistList("pendingGolf",[*pending,entry]):
            flushPlays().catch(syncFailed)
        else:
            golfPost(path,item).then(lambda:showSaveStatus("Synced")).catch(
                lambda:showSaveStatus("Save failed. Check storage and connection."))

    def logCourse(source):
        if run.practice or run.holes.length != 18:
            return
        set_default(run.round,randomId())
        set_default(run.mode,"tour")
        course: const = {"round":run.round,"seed":run.seed,"mode":run.mode,
                         "source":source,"holes":run.holes.map(packHole)}
        if account:
            queueSave("/course",course)
        else:
            showSaveStatus("Offline · saved in this browser")
            if not persistList("offlineCourses",[course,*readList("offlineCourses").slice(0,11)]):
                showSaveStatus("Save failed. Browser storage full.")

    def equippedItem():
        return Object.keys(run.perks).find(lambda k: run.perks[k]) or "none"

    def collectingPlay():
        return run.mode != "random" or run.collect == True

    def logPlay(pickup,progress=False):
        if not collectingPlay():
            return
        if ((not run.shots.length) or run.shots.length != strokes) or not Array.kw__from(
            run.shots
        ).every(Boolean):
            return
        item: const = {
            "id": run.recordId,
            "round": run.round,
            "seed": run.seed,
            "hole": run.i + 1,
            "par": hole.par,
            "shots": run.shots,
            "perk": equippedItem(),
            "mode": "practice" if run.practice else run.mode,
            "mechanic": hole.sig[0] or "plain",
            "ai": hole.ai,
            "pickup": not not pickup,
            "share": not not run.share,
        }
        if account:
            queueSave("/progress" if progress else "/record",item)
        else:
            showSaveStatus("Offline · saved in this browser")
            if not persistList("offlinePlays",[item,*readList("offlinePlays").filter(lambda h:h.id!=item.id).slice(0,539)]):
                showSaveStatus("Save failed. Browser storage full.")

    def bindAccountButtons():
        if not account:
            return
        selectElement("#activeUser").textContent = account.name + " "
        btn: const = selectElement("#excel")

        async def _callback_5():
            btn.disabled = True
            try:
                await flushPlays()
                r: const = await accountRequest("/report", {})
                a: const = document.createElement("a")
                a.href = URL.createObjectURL(await r.blob())
                a.download = "golf_" + account.name + ".xlsx"
                a.click()
                setTimeout(lambda: URL.revokeObjectURL(a.href), 30000)
            except Exception as _unused_6:
                btn.textContent = "Download failed · retry"
            finally:
                btn.disabled = False

        btn.onclick = _callback_5

        async def _callback_7():
            if run and canSave():
                saveGame()
            try:
                await flushPlays()
                await accountRequest("/logout", {})
                location.reload()
            except Exception as _unused_8:
                if confirm("Some scores may still be waiting to sync. Sign in again?"):
                    location.reload()

        selectElement("#logout").onclick = _callback_7
