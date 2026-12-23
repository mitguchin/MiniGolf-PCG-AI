"""Python source for the course browser module. Compile with build.py."""


def browser_module():
    """use strict"""
    GDP: const = (
        GD if type_of(GD) != "undefined" else kw__global.GD if type_of(kw__global) != "undefined" else None
    )

    def mulberry(a):

        def _callback_1():
            a |= 0
            a = a + 1831565813 | 0
            t: let = Math.imul(a ^ unsigned_shift(a, 15), 1 | a)
            t = t + Math.imul(t ^ unsigned_shift(t, 7), 61 | t) ^ t
            return unsigned_shift(t ^ unsigned_shift(t, 14), 0) / 4294967296

        return _callback_1

    def gauss(r):
        u: let = 0
        while not u:
            u = r()
        v: const = r()
        return Math.sqrt(-2 * Math.log(u)) * Math.cos(6.283185 * v)

    def pickW(r, items):
        t: let = 0
        for it in items:
            t += it[1]
        x: let = r() * t
        for it in items:
            x -= it[1]
            if x <= 0:
                return it[0]
        return items[items.length - 1][0]

    def spillOutline(z):

        def _callback_2(_, i):
            a: const = i * 2 * Math.PI / 96
            r: const = spillRadius(z, a)
            return {"x": z.x + z.w * (1 + Math.cos(a) * r) / 2, "y": z.y + z.h * (1 + Math.sin(a) * r) / 2}

        return Array.kw__from({"length": 96}, _callback_2)

    def lvAt(h, x, y):
        c: const = Math.floor(x / CELL)
        r: const = Math.floor(y / CELL)
        return h.lv[r * COLS + c] if ((c >= 0 and c < COLS) and r >= 0) and r < ROWS else 0

    def rampH(p, x, y):
        return clamp(((x - p.bx) * p.dx + (y - p.by) * p.dy) / p.len, 0, 1) * HB

    def hAt(h, x, y):
        if inRamp(h, x, y):
            return rampH(h.ramp, x, y)
        return HB if lvAt(h, x, y) == 1 else 0

    def easeBear(k):
        k = clamp(k, 0, 1)
        return k * k * (3 - 2 * k)

    def reliefLie(h, b):
        clearance: const = R + 1

        def _callback_3(x, y):
            for dx in [-clearance, clearance]:
                for dy in [-clearance, clearance]:
                    if not fairC(h, Math.floor((x + dx) / CELL), Math.floor((y + dy) / CELL)):
                        return False
            p: const = {"x": x, "y": y, "vx": 0, "vy": 0}
            walls(p, h)
            if (p.x != x or p.y != y) or bearGrab(h, p) >= 0:
                return False
            if h.zones.some(
                lambda z: (
                    (
                        (
                            ((z.type == "water" or z.type == "chocolate") and x >= z.x - clearance)
                            and x <= z.x + z.w + clearance
                        )
                        and y >= z.y - clearance
                    )
                    and y <= z.y + z.h + clearance
                )
            ):
                return False
            near: const = lambda cx, cy, r: Math.hypot(x - cx, y - cy) <= r + clearance
            if (
                (near(h.cup.x, h.cup.y, CUPR) or h.bumpers.some(lambda o: near(o.x, o.y, o.r)))
                or h.pipes.some(lambda o: near(o.ax, o.ay, o.r))
            ) or h.mills.some(lambda o: near(o.x, o.y, o.arm + 2.5)):
                return False
            if h.holeWarp and near(h.holeWarp.ax, h.holeWarp.ay, CUPR):
                return False
            if h.shortcut and near(h.shortcut.x, h.shortcut.y, h.shortcut.r):
                return False
            if (
                (
                    (inRamp(h, x, y) or h.boosts.some(lambda o: inR(o, x, y)))
                    or h.slopes.some(lambda o: inR(o, x, y))
                )
                or h.spinners.some(lambda o: near(o.x, o.y, o.r))
            ) or (h.well and near(h.well.x, h.well.y, h.well.r)):
                return False
            for o in h.gates.concat(h.cookies):
                ha: const = coalesce(o.ha, o.r)
                hb: const = coalesce(o.hb, o.th / 2)
                if (
                    Math.abs(x - o.x) <= (ha if o.lx else hb) + Math.abs(o.lx * o.amp) + clearance
                    and Math.abs(y - o.y) <= (hb if o.lx else ha) + Math.abs(o.ly * o.amp) + clearance
                ):
                    return False
            for o in h.worms:
                along: const = (x - o.bx) * o.nx + (y - o.by) * o.ny
                across: const = (y - o.by) * o.nx - (x - o.bx) * o.ny
                if (along >= -clearance and along <= o.len + o.r + clearance) and Math.abs(
                    across
                ) <= Math.max(o.r, o.th / 2) + clearance:
                    return False
            return not (h.toasters or []).some(
                lambda o: (
                    Math.abs((y - o.y) * o.ux - (x - o.x) * o.uy) <= o.half + clearance
                    and o.slots.some(
                        lambda s: Math.abs((x - o.x) * o.ux + (y - o.y) * o.uy - s) <= 2.6 + clearance
                    )
                )
            )

        safe: const = _callback_3
        level: const = lvAt(h, b.x, b.y)
        for distance in range(0, 3 * CELL + 1, R):
            count: const = Math.max(1, Math.ceil(2 * Math.PI * distance / R))
            for i in range(0, count):
                angle: const = 2 * Math.PI * i / count
                x: const = b.x + distance * Math.cos(angle)
                y: const = b.y + distance * Math.sin(angle)
                if (lvAt(h, x, y) == level and safe(x, y)) and los(h, b.x, b.y, x, y):
                    return {"x": x, "y": y}
        return {"x": b.sx, "y": b.sy} if safe(b.sx, b.sy) else h.tee

    def newBall(x, y, vx, vy):
        return {"x": x, "y": y, "vx": vx, "vy": vy, "sx": x, "sy": y}

    def teeBlocked(h, x, y):
        _fields_4: const = h.tee
        ax: const = _fields_4.x
        ay: const = _fields_4.y
        dx: const = x - ax
        dy: const = y - ay

        def _callback_5(_arg_6):
            [a, b, c, d] = unpack(_arg_6)
            vertical: const = a == c
            t: const = (a - ax) / dx if vertical else (b - ay) / dy
            if not (t > 0 and t < 1):
                return False
            z: const = ay + t * dy if vertical else ax + t * dx
            return z > (b if vertical else a) + R and z < (d if vertical else c) - R

        return h.segs.some(_callback_5)

    def followsCourse(h):
        # Each pipe replaces several rolling cells with one directed transfer.
        start: const = cellIdx(h.tee.x, h.tee.y)
        length: let = 0
        for i in range(1, h.P.length):
            a: const = h.P[i-1]
            b: const = h.P[i]
            length += Math.hypot(a.x-b.x,a.y-b.y)/CELL
        for pipe in h.pipes:
            length -= Math.abs(pipe.ca % COLS - pipe.cb % COLS) + Math.abs(
                Math.floor(pipe.ca/COLS)-Math.floor(pipe.cb/COLS)) - 1
        if h.dist[start] + 1 < length:
            return False
        # A two-cell detour covers the outside edge of a three-wide corner.
        dist: const = traffic(h).forward
        for i in range(0,COLS*ROWS):
            if h.grid[i] and dist[i]+h.dist[i] > h.dist[start]+4:
                return False
        return True

    def routeSamples(h, path):
        # Replay the actual aim and obstacle phase. Never join points across a warp.
        points: const = []
        for shot in path:
            ball: const = newBall(shot.x,shot.y,Math.cos(shot.angle)*shot.speed,Math.sin(shot.angle)*shot.speed)
            opt: const = {"opening":shot.opening,"shot":shot.number,"bonus":True,"mills":True,"sand":1,"capR":CAPR}
            t: let = shot.time
            for i in range(0,2000):
                if i % 3 == 0 and not ball.air:
                    points.push({"x":ball.x,"y":ball.y})
                code: const = step(ball,h,t,opt)
                t += DT
                if code == 1 or code == 2 or code == 4 or code == 5 or (not ball.air and not ball.vx and not ball.vy):
                    break
        return points

    def encounters(h, points):
        # Leave room for banking around a hazard. A nearby parallel lane does not count.
        margin: const = CELL * 0.75

        def close(p,x,y,radius):
            return Math.hypot(p.x-x,p.y-y) <= margin+radius and los(h,p.x,p.y,x,y)

        def circle(x,y,radius):
            return points.some(lambda p: close(p,x,y,radius))

        def touches(p,z):
            x: const = clamp(p.x,z.x+R,z.x+z.w-R)
            y: const = clamp(p.y,z.y+R,z.y+z.h-R)
            if not close(p,x,y,0):
                return False
            if not isSpill(z) or inZone(z,x,y):
                return True
            # Rounded puddle corners can be empty. Check an interior point too.
            cx: const = (x+z.x+z.w/2)/2
            cy: const = (y+z.y+z.h/2)/2
            return inZone(z,cx,cy) and close(p,cx,cy,0)

        def swept(x,y,ux,uy,reach,radius):
            def meets(p):
                offset: const = clamp((p.x-x)*ux+(p.y-y)*uy,-reach,reach)
                return close(p,x+ux*offset,y+uy*offset,radius)
            return points.some(meets)

        for z in [*h.zones,*h.boosts,*h.slopes,*h.kickers]:
            if not points.some(lambda p: touches(p,z)):
                return False
        for o in [*h.bumpers,*h.spinners]:
            if not circle(o.x,o.y,o.r+R):
                return False
        for m in h.mills:
            if not circle(m.x,m.y,m.arm+R):
                return False
        for g in [*h.cookies,*h.gates]:
            if not swept(g.x,g.y,g.lx,g.ly,g.amp+(g.r or g.ha),R+(g.hb or g.th/2)):
                return False
        if h.jaw and not circle(h.jaw.x,h.jaw.y,h.jaw.r):
            return False
        for t in h.toasters:
            if not swept(t.x,t.y,-t.uy,t.ux,t.half-R,10+R):
                return False
        for b in h.bears:
            reach: const = pawRange(b)
            if not circle(b.mx+b.nx*reach*.65,b.my+b.ny*reach*.65,reach*.42):
                return False
        for w in h.worms:
            if not swept(w.bx+w.nx*w.len/2,w.by+w.ny*w.len/2,w.nx,w.ny,w.len/2-R,w.r+R):
                return False
        # Test the playable edge of a fork, not the blocked cell at its center.
        if h.island:
            for y in range(1,ROWS-1):
                for x in range(1,COLS-1):
                    if not fairC(h,x,y) and fairN4(h,x,y)==4:
                        if not [[1,0],[-1,0],[0,1],[0,-1]].some(
                            lambda v: circle((x+.5+v[0]*.75)*CELL,(y+.5+v[1]*.75)*CELL,R)):
                            return False
        for edge in h.obRuns or []:
            if edge.tee:
                continue
            def nearEdge(p):
                x: const = clamp(p.x,edge.x0,edge.x1) - edge.nx*(R+1)
                y: const = clamp(p.y,edge.y0,edge.y1) - edge.ny*(R+1)
                return close(p,x,y,CELL*.85)
            if not points.some(nearEdge):
                return False
        if h.tunnel and not swept(h.tunnel.x,h.tunnel.y,h.tunnel.ux,h.tunnel.uy,h.tunnel.len/2,h.tunnel.half):
            return False
        for pipe in h.pipes:
            if not circle(pipe.ax,pipe.ay,pipe.r):
                return False
        if h.holeWarp and not circle(h.holeWarp.ax,h.holeWarp.ay,h.holeWarp.r):
            return False
        if h.shortcut and not circle(h.shortcut.x,h.shortcut.y,h.shortcut.r):
            return False
        return True

    def validRandomLayout(h):
        if h.jaw and not jawSite(h,h.jaw.x,h.jaw.y,h.jaw.r):
            return False
        return protectedLayout(h) and followsCourse(h) and not h.bears.some(lambda b: not safeBearSite(h,b))

    def shortcutSite(h, x, y, entryRadius):
        # Even the nearest point that activates the shortcut must clear half a full shot.
        return Math.hypot(x - h.tee.x, y - h.tee.y) >= MAXD / 2 + entryRadius and teeBlocked(h, x, y)

    def protectedLayout(h):
        return (
            teeBlocked(h, h.cup.x, h.cup.y)
            and (not h.shortcut or shortcutSite(h, h.shortcut.x, h.shortcut.y, h.shortcut.r))
        ) and (not h.holeWarp or shortcutSite(h, h.holeWarp.ax, h.holeWarp.ay, CAPR + 1))

    def adjV(h, x0, y0, x1, y1, v):
        a: const = lvAt(h, x0, y0)
        b: const = lvAt(h, x1, y1)
        if b == 1 and a != 1 or (b == 2 and a == 0):
            v = Math.min(VMAX, Math.sqrt(v * v + 2 * GR * HB))
        elif a == 1 and b != 1 or (a == 2 and b == 0):
            v = Math.sqrt(Math.max(1600, v * v - 1.2 * GR * HB))
        if h.kickers.length:
            d: const = Math.hypot(x1 - x0, y1 - y0)
            n: const = Math.ceil(d / 12)
            with label("outer"):
                for i in range(0, n + 1):
                    t: const = i / n
                    x: const = x0 + (x1 - x0) * t
                    y: const = y0 + (y1 - y0) * t
                    for k in h.kickers:
                        if inR(k, x, y):
                            v = Math.max(v, Math.min(VMAX, 330 + 1.3 * d * t))
                            label_break("outer")
        return v

    def makeSegs(h):
        segs: const = []
        op: const = h.open or construct(Set)
        wH: const = lambda c, j: (
            (not op.has("h" + c + "," + j) and (fairC(h, c, j - 1) or fairC(h, c, j)))
            and (not canCross(h, c, j - 1, c, j))
        )
        wV: const = lambda i, r: (
            (not op.has("v" + i + "," + r) and (fairC(h, i - 1, r) or fairC(h, i, r)))
            and (not canCross(h, i - 1, r, i, r))
        )
        for j in range(0, ROWS + 1):
            s: let = -1
            for c in range(0, COLS + 1):
                e: const = c < COLS and wH(c, j)
                if e and s < 0:
                    s = c
                if not e and s >= 0:
                    segs.push([s * CELL, j * CELL, c * CELL, j * CELL])
                    s = -1
        for i in range(0, COLS + 1):
            s: let = -1
            for r in range(0, ROWS + 1):
                e: const = r < ROWS and wV(i, r)
                if e and s < 0:
                    s = r
                if not e and s >= 0:
                    segs.push([i * CELL, s * CELL, i * CELL, r * CELL])
                    s = -1
        h.segs = segs
        h.bucket = Array.kw__from({"length": COLS * ROWS}, lambda: [])

        def _callback_7(s, i):
            m: const = 14
            c0: const = clamp(Math.floor((Math.min(s[0], s[2]) - m) / CELL), 0, COLS - 1)
            c1: const = clamp(Math.floor((Math.max(s[0], s[2]) + m) / CELL), 0, COLS - 1)
            r0: const = clamp(Math.floor((Math.min(s[1], s[3]) - m) / CELL), 0, ROWS - 1)
            r1: const = clamp(Math.floor((Math.max(s[1], s[3]) + m) / CELL), 0, ROWS - 1)
            for r in range(r0, r1 + 1):
                for c in range(c0, c1 + 1):
                    h.bucket[r * COLS + c].push(i)

        segs.forEach(_callback_7)

    def legsOf(h):
        o: const = []
        for i in range(0, h.L):
            A: const = h.P[i]
            B: const = h.P[i + 1]
            len: const = Math.hypot(B.x - A.x, B.y - A.y)
            o.push(
                {
                    "i": i,
                    "A": A,
                    "B": B,
                    "len": len,
                    "ux": Math.round((B.x - A.x) / len),
                    "uy": Math.round((B.y - A.y) / len),
                }
            )
        return o

    def rectCells(o):
        out: const = []
        c0: const = Math.floor((o.x + 1) / CELL)
        c1: const = Math.floor((o.x + o.w - 1) / CELL)
        r0: const = Math.floor((o.y + 1) / CELL)
        r1: const = Math.floor((o.y + o.h - 1) / CELL)
        for r in range(r0, r1 + 1):
            for c in range(c0, c1 + 1):
                out.push([c, r])
        return out

    def freeRect(h, o):
        for [c, r] in rectCells(o):
            if (not fairC(h, c, r) or h.lv[r * COLS + c]) or h.claim[r * COLS + c]:
                return False
        return True

    def claimRect(h, o):
        for [c, r] in rectCells(o):
            if ((c >= 0 and r >= 0) and c < COLS) and r < ROWS:
                h.claim[r * COLS + c] = 1

    def rectOn(lg, cx, cy, lng, cross, off):
        return (
            {"x": cx - lng / 2, "y": cy - cross / 2 + (off or 0), "w": lng, "h": cross}
            if lg.ux
            else {"x": cx - cross / 2 + (off or 0), "y": cy - lng / 2, "w": cross, "h": lng}
        )

    def spot(h, r, lng, margin):
        half: const = h.w * CELL / 2
        m: const = 60 if loose_eq(margin, None) else margin
        L: const = legsOf(h).filter(lambda l: l.len - 2 * half - lng >= 0)
        for t in count_while(0, lambda: t < 24 and L.length, lambda: increment(t)):
            lg: const = L[Math.floor(r() * L.length)]
            lo: const = (20 if lg.i == 0 else half) + lng / 2
            hi: const = lg.len - (20 if lg.i == h.L - 1 else half) - lng / 2
            if hi < lo:
                continue
            u: const = lo + r() * (hi - lo)
            cx: const = lg.A.x + lg.ux * u
            cy: const = lg.A.y + lg.uy * u
            if (
                Math.hypot(cx - h.tee.x, cy - h.tee.y) < m + lng / 2
                or Math.hypot(cx - h.cup.x, cy - h.cup.y) < m + lng / 2
            ):
                continue
            return {"lg": lg, "u": u, "cx": cx, "cy": cy, "half": half}
        return None

    def makeBoard(h):
        L: const = h.L
        A: const = h.P[L - 1]
        B: const = h.P[L]
        len: const = Math.hypot(B.x - A.x, B.y - A.y)
        if len < CELL * 5:
            return False
        ux: const = Math.round((B.x - A.x) / len)
        uy: const = Math.round((B.y - A.y) / len)
        tC: const = B.x * ux + B.y * uy
        lC: const = -B.x * uy + B.y * ux
        half: const = h.w * CELL / 2
        board: const = []
        ramp: const = []
        for r in range(0, ROWS):
            for c in range(0, COLS):
                if not h.grid[r * COLS + c]:
                    continue
                x: const = (c + 0.5) * CELL
                y: const = (r + 0.5) * CELL
                t: const = x * ux + y * uy
                l: const = -x * uy + y * ux
                if Math.abs(l - lC) >= half:
                    continue
                if t >= tC - 2 * CELL:
                    board.push(r * COLS + c)
                elif t >= tC - 4 * CELL:
                    ramp.push(r * COLS + c)
        tee: const = cellIdx(h.tee.x, h.tee.y)
        if ((ramp.length != 2 * h.w or board.length < 2 * h.w) or board.includes(tee)) or ramp.includes(
            tee
        ):
            return False
        for i in board:
            h.lv[i] = 1
        for i in ramp:
            h.lv[i] = 2
        x0: let = 1000000000
        y0: let = 1000000000
        x1: let = -1000000000
        y1: let = -1000000000
        for i in ramp:
            c: const = i % COLS
            r: const = i / COLS | 0
            x0 = Math.min(x0, c * CELL)
            x1 = Math.max(x1, (c + 1) * CELL)
            y0 = Math.min(y0, r * CELL)
            y1 = Math.max(y1, (r + 1) * CELL)
        h.ramp = {
            "x": x0,
            "y": y0,
            "w": x1 - x0,
            "h": y1 - y0,
            "dx": ux,
            "dy": uy,
            "gx": ux,
            "gy": uy,
            "bx": x0 if ux > 0 else x1 if ux < 0 else 0,
            "by": y0 if uy > 0 else y1 if uy < 0 else 0,
            "len": 2 * CELL,
        }
        return True

    def placePipe(h, r):
        for t in range(0, 24):
            s: const = spot(h, r, 3.6 * CELL, 40)
            if not s:
                return False
            _fields_8: const = s
            lg: const = _fields_8.lg
            half: const = _fields_8.half
            cx: let = s.cx
            cy: let = s.cy
            if lg.ux:
                cx = (Math.floor(cx / CELL) + 0.5) * CELL
            else:
                cy = (Math.floor(cy / CELL) + 0.5) * CELL
            if h.pipes.some(lambda p: Math.hypot(cx - p.wx, cy - p.wy) < 4.6 * CELL):
                continue
            wc: const = []
            for rr in range(0, ROWS):
                for c in range(0, COLS):
                    x: const = (c + 0.5) * CELL
                    y: const = (rr + 0.5) * CELL
                    if (
                        Math.abs(x - cx) < 1 and Math.abs(y - cy) < half
                        if lg.ux
                        else Math.abs(y - cy) < 1 and Math.abs(x - cx) < half
                    ):
                        wc.push(rr * COLS + c)
            if wc.length != h.w or wc.some(lambda i: (not h.grid[i] or h.lv[i]) or h.claim[i]):
                continue
            ax: const = cx - lg.ux * 1.6 * CELL
            ay: const = cy - lg.uy * 1.6 * CELL
            bx: const = cx + lg.ux * 1.6 * CELL
            by: const = cy + lg.uy * 1.6 * CELL
            ca: const = cellIdx(ax, ay)
            cb: const = cellIdx(bx, by)
            tee: const = cellIdx(h.tee.x, h.tee.y)
            cup: const = cellIdx(h.cup.x, h.cup.y)
            if (
                (((wc.includes(tee) or wc.includes(cup)) or h.lv[ca]) or h.lv[cb]) or h.claim[ca]
            ) or h.claim[cb]:
                continue
            for i in wc:
                h.grid[i] = 0
            h.claim[ca] = assign(h.claim[cb], 1)
            h.pipes.push(
                {
                    "ax": ax,
                    "ay": ay,
                    "bx": bx,
                    "by": by,
                    "dx": lg.ux,
                    "dy": lg.uy,
                    "r": 12,
                    "ca": ca,
                    "cb": cb,
                    "wx": cx,
                    "wy": cy,
                }
            )
            return True
        return False

    def placePipeMaze(h, r):
        n: const = 3 if h.idx >= 12 else 2
        k: let = 0
        for i in range(0, n):
            if placePipe(h, r):
                k += 1
        return k >= 2

    def clearOf(h, o):
        ov: const = lambda a: (
            ((a.x < o.x + o.w and a.x + a.w > o.x) and a.y < o.y + o.h) and a.y + a.h > o.y
        )
        if ((h.zones.some(ov) or h.slopes.some(ov)) or h.boosts.some(ov)) or h.kickers.some(ov):
            return False
        cir: const = lambda x, y, rr: (
            ((x + rr > o.x and x - rr < o.x + o.w) and y + rr > o.y) and y - rr < o.y + o.h
        )
        if (
            (
                h.bumpers.some(lambda b: cir(b.x, b.y, b.r + 6))
                or h.spinners.some(lambda b: cir(b.x, b.y, b.r))
            )
            or h.mills.some(lambda m: cir(m.x, m.y, m.arm + 6))
        ) or (h.well and cir(h.well.x, h.well.y, h.well.r)):
            return False
        return True

    def placeToaster(h, r):
        for t in range(0, 10):
            s: const = spot(h, r, 1.3 * CELL, 55)
            if not s:
                return False
            _fields_9: const = s
            lg: const = _fields_9.lg
            half: const = _fields_9.half
            cx: const = _fields_9.cx
            cy: const = _fields_9.cy
            R0: const = rectOn(lg, cx, cy, 1.3 * CELL, 2 * half)
            if not freeRect(h, R0) or not clearOf(h, R0):
                continue
            claimRect(h, R0)
            h.toasters.push(
                {
                    "x": cx,
                    "y": cy,
                    "ux": lg.ux,
                    "uy": lg.uy,
                    "half": half,
                    "slots": [-7, 7],
                    "P": 3.6 + r() * 2,
                    "ph": r() * 10,
                }
            )
            return True
        return False

    def placeCandyRiver(h, r):
        for t in range(0, 20):
            g: const = 1.6 * CELL
            s: const = spot(h, r, g + 16, 45)
            if not s:
                return False
            _fields_10: const = s
            lg: const = _fields_10.lg
            half: const = _fields_10.half
            cx: const = _fields_10.cx
            cy: const = _fields_10.cy
            chk: const = rectOn(lg, cx, cy, g + 16, 2 * half)
            if not freeRect(h, chk) or not clearOf(h, chk):
                continue
            claimRect(h, chk)
            Z: const = rectOn(lg, cx, cy, g, 2 * half + 2)
            Z.type = "water"
            Z.candy = 1
            h.zones.push(Z)
            nc: const = Math.max(2, Math.round(2 * half / 24))
            sp: const = 2 * half / nc
            P: const = 4 + r() * 1.6
            base: const = r() * 10
            rad: const = Math.max(g / 4 + 0.5, sp / 2 + 4)
            for k in range(0, nc):
                v: const = -half + sp * (k + 0.5)
                for a in [-g / 4, g / 4]:
                    h.candies.push(
                        {
                            "x": cx + lg.ux * a - lg.uy * v,
                            "y": cy + lg.uy * a + lg.ux * v,
                            "r": rad,
                            "P": P,
                            "ph": base + k * P / nc,
                            "col": k,
                        }
                    )
            return True
        return False

    def placeJump(h, r):
        for t in range(0, 10):
            g: const = 56 + r() * 18
            s: const = spot(h, r, 30 + g + 46, 40)
            if not s:
                return False
            _fields_11: const = s
            lg: const = _fields_11.lg
            half: const = _fields_11.half
            cx: const = _fields_11.cx
            cy: const = _fields_11.cy
            u0: const = -(30 + g + 46) / 2
            kc: const = u0 + 15
            wc: const = u0 + 30 + g / 2
            K: const = rectOn(lg, cx + lg.ux * kc, cy + lg.uy * kc, 30, 2 * half)
            Z: const = rectOn(lg, cx + lg.ux * wc, cy + lg.uy * wc, g, 2 * half + 2)
            chk: const = rectOn(lg, cx, cy, 30 + g + 46, 2 * half)
            if not freeRect(h, chk):
                continue
            claimRect(h, chk)
            K.dx = lg.ux
            K.dy = lg.uy
            h.kickers.push(K)
            Z.type = "water"
            Z.jump = 1
            h.zones.push(Z)
            return True
        return False

    def placeSlope(h, r):
        for t in range(0, 10):
            lng: const = CELL * (2 + r() * 0.8)
            s: const = spot(h, r, lng, 50)
            if not s:
                return False
            _fields_12: const = s
            lg: const = _fields_12.lg
            half: const = _fields_12.half
            cx: const = _fields_12.cx
            cy: const = _fields_12.cy
            o: const = rectOn(lg, cx, cy, lng, 2 * half)
            if not freeRect(h, o):
                continue
            claimRect(h, o)
            sg: const = -1 if r() < 0.5 else 1
            a: const = 120 + r() * 60
            o.ax = -lg.uy * sg * a
            o.ay = lg.ux * sg * a
            h.slopes.push(o)
            return True
        return False

    def placeSpinner(h, r):
        half: const = h.w * CELL / 2
        rad: const = half - 3
        opts: const = []
        for i in range(1, h.L):
            opts.push({"x": h.P[i].x, "y": h.P[i].y})
        for t in range(0, 6):
            s: const = spot(h, r, 2 * rad, 50)
            if s:
                opts.push({"x": s.cx, "y": s.cy})
        for i in count_while(opts.length - 1, lambda: i > 0, lambda: decrement(i)):
            j: const = Math.floor(r() * (i + 1))
            [opts[i], opts[j]] = [opts[j], opts[i]]
        for p in opts:
            o: const = {"x": p.x - rad, "y": p.y - rad, "w": 2 * rad, "h": 2 * rad}
            if (
                Math.hypot(p.x - h.tee.x, p.y - h.tee.y) < rad + 30
                or Math.hypot(p.x - h.cup.x, p.y - h.cup.y) < rad + 30
            ) or not freeRect(h, o):
                continue
            claimRect(h, o)
            h.spinners.push(
                {
                    "x": p.x,
                    "y": p.y,
                    "r": rad,
                    "w": (-1 if r() < 0.5 else 1) * (1.8 + r() * 0.8),
                    "ph": r() * 6.28,
                }
            )
            return True
        return False

    def placeGate(h, r):
        for t in range(0, 10):
            s: const = spot(h, r, 40, 50)
            if not s:
                return False
            _fields_13: const = s
            lg: const = _fields_13.lg
            half: const = _fields_13.half
            cx: const = _fields_13.cx
            cy: const = _fields_13.cy
            o: const = rectOn(lg, cx, cy, 40, 2 * half)
            if not freeRect(h, o):
                continue
            claimRect(h, o)
            ha: const = half * 0.5
            h.gates.push(
                {
                    "x": cx,
                    "y": cy,
                    "lx": -lg.uy,
                    "ly": lg.ux,
                    "ha": ha,
                    "hb": 6.5,
                    "amp": half - ha - 1,
                    "w": (-1 if r() < 0.5 else 1) * (1.3 + r() * 0.9),
                    "ph": r() * 6.28,
                }
            )
            return True
        return False

    def placeMill(h, r):
        for t in range(0, 10):
            s: const = spot(h, r, 100, 50)
            if not s:
                return False
            _fields_14: const = s
            lg: const = _fields_14.lg
            half: const = _fields_14.half
            cx: const = _fields_14.cx
            cy: const = _fields_14.cy
            o: const = rectOn(lg, cx, cy, 100, 2 * half)
            if not freeRect(h, o):
                continue
            claimRect(h, o)
            h.mills.push(
                {
                    "x": cx,
                    "y": cy,
                    "arm": Math.min(half * 0.84, 50),
                    "w": (-1 if r() < 0.5 else 1) * (1.5 + r() * 1.2),
                    "ph": r() * 6.28,
                }
            )
            return True
        return False

    def placeBumpers(h, r):
        for t in range(0, 10):
            lng: const = CELL * 2.6
            s: const = spot(h, r, lng, 50)
            if not s:
                return False
            _fields_15: const = s
            lg: const = _fields_15.lg
            half: const = _fields_15.half
            cx: const = _fields_15.cx
            cy: const = _fields_15.cy
            o: const = rectOn(lg, cx, cy, lng, 2 * half)
            if not freeRect(h, o):
                continue
            claimRect(h, o)
            sg: const = -1 if r() < 0.5 else 1
            for i in range(-1, 1 + 1):
                u: const = i * CELL * 0.85
                l: const = (-sg if i == 0 else sg) * (half - 19)
                rr: const = 10 + r() * 2.5
                h.bumpers.push(
                    {
                        "x": cx + lg.ux * u - lg.uy * l,
                        "y": cy + lg.uy * u + lg.ux * l,
                        "r": rr,
                        "e": 1.05,
                        "k": "bumper",
                    }
                )
            return True
        return False

    def placeIsland(h, r):
        for tries in range(0, 30):
            c: const = randInt(r, 1, COLS - 2)
            rr: const = randInt(r, 1, ROWS - 2)
            if not fairC(h, c, rr):
                continue
            if (
                Math.hypot((c + 0.5) * CELL - h.tee.x, (rr + 0.5) * CELL - h.tee.y) < 70
                or Math.hypot((c + 0.5) * CELL - h.cup.x, (rr + 0.5) * CELL - h.cup.y) < 70
            ):
                continue
            ok: let = True
            for dy in range(-1, 1 + 1):
                for dx in range(-1, 1 + 1):
                    i: const = (rr + dy) * COLS + c + dx
                    if (not fairC(h, c + dx, rr + dy) or h.lv[i]) or h.claim[i]:
                        ok = False
            if not ok:
                continue
            h.grid[rr * COLS + c] = 0
            bfsDist(h)
            if h.dist[cellIdx(h.tee.x, h.tee.y)] >= 999:
                h.grid[rr * COLS + c] = 1
                continue
            h.island = 1
            return True
        return False

    OBS: const = [
        ["bumper", GDP.sec.bumper],
        ["post", GDP.sec.bumper * 0.6],
        ["sand", GDP.sec.sand],
        ["water", GDP.sec.water],
        ["boost", GDP.sec.boost],
    ]

    def addObstacles(h, r, model, n):
        _fields_16: const = h
        idx: const = _fields_16.idx
        P: const = _fields_16.P
        L: const = _fields_16.L
        half: const = h.w * CELL / 2

        def _callback_17(x, y):
            c: const = Math.floor(x / CELL)
            q: const = Math.floor(y / CELL)
            return (fairC(h, c, q) and h.lv[q * COLS + c] == 0) and (not h.claim[q * COLS + c])

        okG: const = _callback_17
        okR: const = lambda o: (
            (
                ((okG(o.x + 1, o.y + 1) and okG(o.x + o.w - 1, o.y + 1)) and okG(o.x + 1, o.y + o.h - 1))
                and okG(o.x + o.w - 1, o.y + o.h - 1)
            )
            and okG(o.x + o.w / 2, o.y + o.h / 2)
        )
        used: const = []
        for k in range(0, n):

            def _callback_18(_arg_19):
                [t, w] = unpack(_arg_19)
                m: let = 1
                if t == "water" and idx < 2:
                    m = 0.15
                tr: const = model.trouble and model.trouble[t] or 0
                m *= clamp(1 - tr * 0.25, 0.35, 1.4)
                return [t, w * m]

            items: const = OBS.map(_callback_18)
            type: const = pickW(r, items)
            for a in range(0, 16):
                li: const = randInt(r, 0, L - 1)
                A: const = P[li]
                B: const = P[li + 1]
                len: const = Math.hypot(B.x - A.x, B.y - A.y)
                if len < 110:
                    continue
                mg: const = Math.min(58, len * 0.28)
                u: const = mg + r() * (len - 2 * mg)
                ux: const = (B.x - A.x) / len
                uy: const = (B.y - A.y) / len
                cx: const = A.x + ux * u
                cy: const = A.y + uy * u
                if Math.hypot(cx - P[0].x, cy - P[0].y) < 64 or Math.hypot(cx - P[L].x, cy - P[L].y) < 64:
                    continue
                if used.some(lambda q: Math.hypot(q[0] - cx, q[1] - cy) < 72):
                    continue
                if not okG(cx, cy):
                    continue
                horiz: const = Math.abs(ux) > 0.5
                rect: const = lambda len2, cross, oc: (
                    {"x": cx - len2 / 2, "y": cy - cross / 2 + oc, "w": len2, "h": cross}
                    if horiz
                    else {"x": cx - cross / 2 + oc, "y": cy - len2 / 2, "w": cross, "h": len2}
                )
                if type == "bumper" or type == "post":
                    rr: const = 10 + r() * 3
                    mo: const = Math.max(0, half - rr - 24)
                    oc: const = (r() * 2 - 1) * mo
                    o: const = (
                        {"x": cx, "y": cy + oc, "r": rr} if horiz else {"x": cx + oc, "y": cy, "r": rr}
                    )
                    if not okG(o.x, o.y):
                        continue
                    o.e = 0.5 if type == "post" else 1.05
                    o.k = type
                    h.bumpers.push(o)
                elif type == "boost":
                    o: const = rect(46, 34, 0)
                    if not okR(o):
                        continue
                    o.dx = ux
                    o.dy = uy
                    h.boosts.push(o)
                else:
                    o: let
                    if type == "sand":
                        o = rect(50 + r() * 40, 2 * half, 0)
                    else:
                        s: const = -1 if r() < 0.5 else 1
                        o = rect(44 + r() * 20, 2 * half - 30, -s * 15)
                    if not okR(o):
                        continue
                    o.type = type
                    h.zones.push(o)
                used.push([cx, cy])
                if not h.types.includes(type):
                    h.types.push(type)
                break

    def jawSite(h, x, y, radius):
        # Leave a full cell between the outer wafer and other hazards,
        # including the swept extent of moving obstacles.
        gap: const = radius + CELL
        def near(cx, cy, reach):
            return Math.hypot(x - cx, y - cy) < gap + reach

        def rectNear(a, b, c, d, limit):
            return Math.hypot(x - clamp(x, Math.min(a,c), Math.max(a,c)),
                              y - clamp(y, Math.min(b,d), Math.max(b,d))) < limit

        if h.island or Math.hypot(x-h.tee.x, y-h.tee.y) < MAXD/2 + radius or near(h.cup.x,h.cup.y,CUPR):
            return False
        if not fairC(h,Math.floor(x/CELL),Math.floor(y/CELL)) or lvAt(h,x,y):
            return False
        for s in h.segs:
            if rectNear(s[0],s[1],s[2],s[3],radius+2):
                return False
        for edge in h.obRuns or []:
            if rectNear(edge.x0,edge.y0,edge.x1,edge.y1,gap):
                return False
        for z in [*h.zones,*h.slopes,*h.kickers,*h.boosts,h.ramp]:
            if z and rectNear(z.x,z.y,z.x+z.w,z.y+z.h,gap):
                return False
        for o in [*h.bumpers,*h.spinners,*(h.candies or []),h.shortcut,h.well]:
            if o and near(o.x,o.y,o.r):
                return False
        for g in [*h.gates,*h.cookies]:
            if near(g.x,g.y,Math.abs(g.amp)+Math.hypot(g.r or g.ha,g.hb or g.th/2)):
                return False
        for o in [*h.pipes,h.holeWarp]:
            if o and (near(o.ax,o.ay,25) or near(o.bx,o.by,25)):
                return False
        for m in h.mills:
            if near(m.x,m.y,m.arm+4):
                return False
        for b in h.bears:
            if near(b.mx,b.my,b.reach+R):
                return False
        for w in h.worms:
            if near(w.bx,w.by,w.len+w.r):
                return False
        for t in h.toasters or []:
            if near(t.x,t.y,t.half+12):
                return False
        tn: const = h.tunnel
        return not tn or not near(tn.x,tn.y,Math.hypot(tn.len/2,tn.half+3))

    def placeJaw(h, r):
        radius: const = 21
        sites: const = []
        route: const = traffic(h) if h.shortcut or h.holeWarp else None
        for j in range(1,h.P.length):
            a: const = h.P[j-1]
            b: const = h.P[j]
            count: const = Math.ceil(Math.hypot(b.x-a.x,b.y-a.y)/(CELL/2))
            for i in range(0,count):
                x: const = a.x+(b.x-a.x)*i/count
                y: const = a.y+(b.y-a.y)*i/count
                if (not route or route.before(x,y)) and jawSite(h,x,y,radius):
                    sites.push({"x":x,"y":y})
        if not sites.length:
            return False
        h.jaw = {**sites[Math.floor(r()*sites.length)],"r":radius,"P":5,"ph":r()*5}
        h.types.push("jaw")
        return True

    def placeBunker(h, r, type):
        candidates: const = []
        slopes: const = [*h.zones, *h.slopes, *h.boosts, *h.kickers]
        circles: const = [
            *h.bumpers.map(lambda o: [o.x, o.y, o.r]),
            *h.mills.map(lambda o: [o.x, o.y, o.arm + 3]),
            *h.spinners.map(lambda o: [o.x, o.y, o.r]),
            *h.cookies.concat(h.gates).map(
                lambda o: [o.x, o.y, Math.abs(o.amp) + coalesce(o.r, Math.max(o.ha, o.hb))]
            ),
            *h.bears.map(lambda o: [o.mx, o.my, o.reach]),
            *h.worms.map(lambda o: [o.bx, o.by, o.len + o.r]),
            *(h.toasters or []).map(lambda o: [o.x, o.y, o.half + 10]),
        ]
        for o in [h.shortcut, h.well]:
            if o:
                circles.push([o.x, o.y, o.r])
        for o in [*h.pipes, h.holeWarp] if h.holeWarp else h.pipes:
            circles.push([o.ax, o.ay, 25], [o.bx, o.by, 25])
        forward: const = traffic(h).forward
        for p in h.cells:
            c: const = Math.floor(p.x / CELL)
            row: const = Math.floor(p.y / CELL)
            i: const = cellIdx(p.x, p.y)
            if forward[i]+h.dist[i] > h.dist[cellIdx(h.tee.x,h.tee.y)]+2:
                continue
            if (
                (((h.lv[i] or h.claim[i]) or reserved(h, c, row)) or h.dist[i] >= 999)
                or Math.hypot(p.x - h.tee.x, p.y - h.tee.y) < 2 * CELL
            ) or Math.hypot(p.x - h.cup.x, p.y - h.cup.y) < 2 * CELL:
                continue

            def _callback_20(_arg_21):
                [dx, dy] = unpack(_arg_21)
                return (
                    not fairC(h, c + dx, row + dy) and (not optional(h.open).has(edgeKey(c, row, dx, dy)))
                ) and (not reserved(h, c + dx, row + dy))

            rails: const = [[1, 0], [-1, 0], [0, 1], [0, -1]].filter(_callback_20)
            for [dx, dy] in rails:
                x: const = p.x + dx * 2
                y: const = p.y + dy * 2
                w: const = 28 if dx else 40
                ht: const = 28 if dy else 40
                z: const = {"x": x - w / 2, "y": y - ht / 2, "w": w, "h": ht, "type": type}
                if h.bears.some(lambda b: not clearOfPaw(b, z.x, z.y, z.x + w, z.y + ht)):
                    continue

                def _callback_22(_arg_23):
                    [a, b] = unpack(_arg_23)
                    return (fairC(h, a, b) and (not h.lv[b * COLS + a])) and (not h.claim[b * COLS + a])

                if not rectCells(z).every(_callback_22):
                    continue

                def _callback_24(_arg_25):
                    [a, b, rad] = unpack(_arg_25)
                    return Math.hypot(a - x, b - y) < rad + CELL * 0.65

                if slopes.some(
                    lambda o: (
                        ((z.x < o.x + o.w + R and z.x + w > o.x - R) and z.y < o.y + o.h + R)
                        and z.y + ht > o.y - R
                    )
                ) or circles.some(_callback_24):
                    continue
                candidates.push(z)
        if not candidates.length:
            return False
        z: const = candidates[Math.floor(r() * candidates.length)]
        h.zones.push(z)
        claimRect(h, z)
        if not h.types.includes(type):
            h.types.push(type)
        return True

    def placeOB(h, r, nRuns, canOpen=lambda: True, minCells=2):
        h.open = h.open or construct(Set)
        h.obRuns = h.obRuns or []
        pw: const = construct(Set)
        for p in h.pipes:
            for k in range(-2, 2 + 1):
                for j in range(-2, 2 + 1):
                    pw.add((Math.floor(p.wy / CELL) + j) * 100 + Math.floor(p.wx / CELL) + k)
        ovl: const = lambda o, c, rr: (
            ((o.x < (c + 1) * CELL and o.x + o.w > c * CELL) and o.y < (rr + 1) * CELL)
            and o.y + o.h > rr * CELL
        )

        def _callback_26(c, rr):
            if (not fairC(h, c, rr) or h.lv[rr * COLS + c]) or h.claim[rr * COLS + c]:
                return False
            x: const = (c + 0.5) * CELL
            y: const = (rr + 0.5) * CELL
            if Math.hypot(x - h.tee.x, y - h.tee.y) < 80 or Math.hypot(x - h.cup.x, y - h.cup.y) < 80:
                return False
            if (
                (h.zones.some(lambda o: ovl(o, c, rr)) or h.kickers.some(lambda o: ovl(o, c, rr)))
                or h.slopes.some(lambda o: ovl(o, c, rr))
            ) or h.boosts.some(lambda o: ovl(o, c, rr)):
                return False
            if h.bumpers.some(lambda b: Math.abs(b.x - x) < CELL and Math.abs(b.y - y) < CELL):
                return False
            return True

        okCell: const = _callback_26

        def _callback_27(_arg_28):
            [a, b] = unpack(_arg_28)
            return fairC(h, c + a, rr + b)

        fairN: const = lambda c, rr: [[1, 0], [-1, 0], [0, 1], [0, -1]].filter(_callback_27).length

        def _callback_29(c, rr, dx, dy):
            oc: const = c + dx
            kw__or: const = rr + dy
            return (
                ((not fairC(h, oc, kw__or) and fairN(oc, kw__or) == 1) and (not pw.has(kw__or * 100 + oc)))
                and (not h.open.has(edgeKey(c, rr, dx, dy)))
            ) and canOpen(c, rr, dx, dy)

        okEdge: const = _callback_29
        used: const = construct(Set)
        for n in range(0, nRuns):
            for t in range(0, 40):
                cl: const = h.cells[Math.floor(r() * h.cells.length)]
                c: const = Math.floor(cl.x / CELL)
                rr: const = Math.floor(cl.y / CELL)
                [dx, dy] = unpack([[1, 0], [-1, 0], [0, 1], [0, -1]][Math.floor(r() * 4)])
                if (not okCell(c, rr) or not okEdge(c, rr, dx, dy)) or used.has(rr * COLS + c):
                    continue
                tx: const = 1 if dy else 0
                ty: const = 1 if dx else 0
                cells: const = [[c, rr]]
                want: const = 2 + (1 if r() < 0.5 else 0)
                for s in [1, -1]:
                    for k in count_while(1, lambda: cells.length < want, lambda: increment(k)):
                        cc: const = c + tx * s * k
                        r2: const = rr + ty * s * k
                        if (okCell(cc, r2) and okEdge(cc, r2, dx, dy)) and (not used.has(r2 * COLS + cc)):
                            cells.push([cc, r2])
                        else:
                            break
                if cells.length < minCells:
                    continue
                cells.sort(lambda a, b: a[0] - b[0] or a[1] - b[1])
                for [cc, r2] in cells:
                    used.add(r2 * COLS + cc)
                    h.open.add(
                        "v" + (cc + (1 if dx > 0 else 0)) + "," + r2
                        if dx
                        else "h" + cc + "," + (r2 + (1 if dy > 0 else 0))
                    )
                a: const = cells[0]
                z: const = cells[cells.length - 1]
                ex: const = (a[0] + 1) * CELL if dx > 0 else a[0] * CELL if dx < 0 else None
                ey: const = (a[1] + 1) * CELL if dy > 0 else a[1] * CELL if dy < 0 else None

                def _callback_30(_arg_31):
                    [cc, r2] = unpack(_arg_31)
                    return [cc + dx, r2 + dy]

                h.obRuns.push(
                    {
                        "x0": ex if loose_ne(ex, None) else a[0] * CELL,
                        "y0": ey if loose_ne(ey, None) else a[1] * CELL,
                        "x1": ex if loose_ne(ex, None) else (z[0] + 1) * CELL,
                        "y1": ey if loose_ne(ey, None) else (z[1] + 1) * CELL,
                        "nx": dx,
                        "ny": dy,
                        "out": cells.map(_callback_30),
                    }
                )
                break

    def placeTeeOB(h):
        h.open = h.open or construct(Set)
        h.obRuns = h.obRuns or []
        A: const = h.P[0]
        B: const = h.P[1]
        len: const = Math.hypot(B.x - A.x, B.y - A.y)
        ux: const = Math.round((B.x - A.x) / len)
        uy: const = Math.round((B.y - A.y) / len)
        dx: const = -ux
        dy: const = -uy
        half: const = h.w * CELL / 2
        lT: const = -A.x * uy + A.y * ux
        cells: const = []
        for c in h.cells:
            ci: const = Math.floor(c.x / CELL)
            ri: const = Math.floor(c.y / CELL)
            l: const = -c.x * uy + c.y * ux
            t: const = (c.x - A.x) * ux + (c.y - A.y) * uy
            if Math.abs(l - lT) >= half or t > CELL:
                continue
            oc: const = ci + dx
            orr: const = ri + dy
            if fairC(h, oc, orr):
                continue

            def _callback_32(_arg_33):
                [a, b] = unpack(_arg_33)
                return fairC(h, oc + a, orr + b)

            fn: const = [[1, 0], [-1, 0], [0, 1], [0, -1]].filter(_callback_32).length
            if fn != 1:
                return False
            cells.push([ci, ri])
        if cells.length < h.w:
            return False
        cells.sort(lambda a, b: a[0] - b[0] or a[1] - b[1])
        for [ci, ri] in cells:
            h.open.add(
                "v" + (ci + (1 if dx > 0 else 0)) + "," + ri
                if dx
                else "h" + ci + "," + (ri + (1 if dy > 0 else 0))
            )
        a: const = cells[0]
        z: const = cells[cells.length - 1]
        ex: const = (a[0] + 1) * CELL if dx > 0 else a[0] * CELL if dx < 0 else None
        ey: const = (a[1] + 1) * CELL if dy > 0 else a[1] * CELL if dy < 0 else None

        def _callback_34(_arg_35):
            [ci, ri] = unpack(_arg_35)
            return [ci + dx, ri + dy]

        h.obRuns.push(
            {
                "x0": ex if loose_ne(ex, None) else a[0] * CELL,
                "y0": ey if loose_ne(ey, None) else a[1] * CELL,
                "x1": ex if loose_ne(ex, None) else (z[0] + 1) * CELL,
                "y1": ey if loose_ne(ey, None) else (z[1] + 1) * CELL,
                "nx": dx,
                "ny": dy,
                "out": cells.map(_callback_34),
                "tee": 1,
            }
        )
        h.teeTrap = 1
        return True

    def placeCookie(h, r):
        for t in range(0, 10):
            s: const = spot(h, r, 44, 50)
            if not s:
                return False
            _fields_36: const = s
            lg: const = _fields_36.lg
            half: const = _fields_36.half
            cx: const = _fields_36.cx
            cy: const = _fields_36.cy
            o: const = rectOn(lg, cx, cy, 44, 2 * half)
            if not freeRect(h, o):
                continue
            claimRect(h, o)
            rad: const = Math.min(17, half * 0.42)
            h.cookies.push(
                {
                    "x": cx,
                    "y": cy,
                    "lx": -lg.uy,
                    "ly": lg.ux,
                    "r": rad,
                    "th": 13,
                    "amp": half - rad - 1.5,
                    "w": (-1 if r() < 0.5 else 1) * (1.2 + r() * 0.9),
                    "ph": r() * 6.28,
                }
            )
            return True
        return False

    def placeShortcut(h, r):
        maxD: let = 0
        for c in h.cells:
            d: const = h.dist[cellIdx(c.x, c.y)]
            if d < 999:
                maxD = Math.max(maxD, d)
        ovl: const = lambda o, x, y: (
            ((x > o.x - 16 and x < o.x + o.w + 16) and y > o.y - 16) and y < o.y + o.h + 16
        )
        radius: const = [9, 8, 7][band(h)]
        cand: const = []
        for c in h.cells:
            ci: const = Math.floor(c.x / CELL)
            ri: const = Math.floor(c.y / CELL)
            i: const = ri * COLS + ci
            d: const = h.dist[i]
            if (((d >= 999 or h.lv[i]) or h.claim[i]) or d < Math.max(6, maxD * 0.5)) or reserved(
                h, ci, ri
            ):
                continue
            if Math.hypot(c.x - h.tee.x, c.y - h.tee.y) < 3 * CELL:
                continue

            def _callback_37(_arg_38):
                [a, b] = unpack(_arg_38)
                return (
                    not fairC(h, ci + a, ri + b) and (not optional(h.open).has(edgeKey(ci, ri, a, b)))
                ) and (not reserved(h, ci + a, ri + b))

            rails: const = [[1, 0], [-1, 0], [0, 1], [0, -1]].filter(_callback_37)
            for [wx, wy] in rails:
                x: const = c.x + wx * 10
                y: const = c.y + wy * 10
                if (
                    (
                        (
                            (
                                [*h.zones, *h.kickers, *h.slopes, *h.boosts].some(lambda o: ovl(o, x, y))
                                or h.bumpers.some(lambda o: Math.hypot(o.x - x, o.y - y) < o.r + 25)
                            )
                            or h.spinners.some(lambda o: Math.hypot(o.x - x, o.y - y) < o.r + 20)
                        )
                        or h.mills.some(lambda o: Math.hypot(o.x - x, o.y - y) < o.arm + 20)
                    )
                    or h.cookies.concat(h.gates).some(
                        lambda o: (
                            Math.hypot(o.x - x, o.y - y)
                            < Math.abs(o.amp) + coalesce(o.r, Math.max(o.ha, o.hb)) + 20
                        )
                    )
                ) or h.pipes.some(
                    lambda p: Math.hypot(p.ax - x, p.ay - y) < 40 or Math.hypot(p.bx - x, p.by - y) < 40
                ):
                    continue
                offset: let = Infinity
                for j in range(1, h.P.length):
                    a: const = h.P[j - 1]
                    b: const = h.P[j]
                    dx: const = b.x - a.x
                    dy: const = b.y - a.y
                    t: const = clamp(((x - a.x) * dx + (y - a.y) * dy) / (dx * dx + dy * dy or 1), 0, 1)
                    offset = Math.min(offset, Math.hypot(x - a.x - t * dx, y - a.y - t * dy))
                if (offset < CELL * 0.65 or not shortcutSite(h, x, y, radius)) or los(h, h.tee.x, h.tee.y, x, y):
                    continue
                cand.push({"i": i, "x": x, "y": y, "score": offset + rails.length * CELL / 4 + r()})
        for p in cand.sort(lambda a, b: b.score - a.score):

            def _callback_39(c):
                distance: const = Math.hypot(p.x - c.x, p.y - c.y)
                if ((distance < CELL or distance > 3 * CELL) or zoneAt(h, c.x, c.y) == "water") or not los(
                    h, c.x, c.y, p.x, p.y
                ):
                    return False
                shot: const = simShot(
                    h,
                    c.x,
                    c.y,
                    Math.atan2(p.y - c.y, p.x - c.x),
                    vForDist(distance),
                    {"sand": 1, "capR": CAPR},
                )
                return (shot.r == "rest" and (not shot.ob)) and Math.hypot(
                    shot.x - p.x, shot.y - p.y
                ) < radius

            start: const = h.cells.some(_callback_39)
            if not start:
                continue
            previous: const = h.shortcut
            h.shortcut = {"x": p.x, "y": p.y, "r": radius, "kind": "balloon"}
            if not auditTraffic(h):
                h.shortcut = previous
                continue
            h.claim[p.i] = 1
            return True
        return False

    def laneCellOK(h, c, r):
        i: const = r * COLS + c
        if (not fairC(h, c, r) or h.lv[i]) or h.claim[i]:
            return False
        x: const = (c + 0.5) * CELL
        y: const = (r + 0.5) * CELL
        if Math.hypot(x - h.tee.x, y - h.tee.y) < 90 or Math.hypot(x - h.cup.x, y - h.cup.y) < 90:
            return False
        ov: const = lambda o: (
            ((x > o.x - 10 and x < o.x + o.w + 10) and y > o.y - 10) and y < o.y + o.h + 10
        )
        return not (
            (
                [*h.zones, *h.kickers, *h.slopes, *h.boosts].some(ov)
                or h.bumpers.some(lambda b: Math.hypot(b.x - x, b.y - y) < 40)
            )
            or h.spinners.some(lambda s: Math.hypot(s.x - x, s.y - y) < s.r + 20)
        )

    def _callback_40(_arg_41):
        [a, b] = unpack(_arg_41)
        return fairC(h, c + a, r + b)

    fairN4: const = lambda h, c, r: [[1, 0], [-1, 0], [0, 1], [0, -1]].filter(_callback_40).length

    def _callback_42(_arg_43):
        [a, b] = unpack(_arg_43)
        return a == c and b == r

    def _callback_44(_arg_45):
        [a, b] = unpack(_arg_45)
        return a == c and b == r

    reserved: const = lambda h, c, r: (
        (h.reserve.some(_callback_42) or (h.obRuns or []).some(lambda o: o.out.some(_callback_44)))
        or h.pipes.some(lambda p: Math.hypot((c + 0.5) * CELL - p.wx, (r + 0.5) * CELL - p.wy) < CELL * 1.5)
    )
    edgeKey: const = lambda c, r, dx, dy: (
        "v" + (c + (1 if dx > 0 else 0)) + "," + r if dx else "h" + c + "," + (r + (1 if dy > 0 else 0))
    )

    def traffic(h):
        start: const = cellIdx(h.tee.x, h.tee.y)
        target: const = h.shortcut or h.holeWarp
        end: const = (
            cellIdx(coalesce(target.x, target.ax), coalesce(target.y, target.ay))
            if target
            else cellIdx(h.cup.x, h.cup.y)
        )
        spans: const = h.pipes.slice()
        if h.holeWarp:
            spans.push(h.holeWarp)
        if h.shortcut:
            spans.push({"ax": target.x, "ay": target.y, "bx": h.cup.x, "by": h.cup.y})

        def _callback_46(src, rev):
            d: const = Array(COLS * ROWS).fill(Infinity)
            q: const = [src]
            d[src] = 0
            for i in q:

                def _callback_47(j):
                    if d[j] == Infinity:
                        d[j] = d[i] + 1
                        q.push(j)

                x: const = i % COLS
                y: const = Math.floor(i / COLS)
                add: const = _callback_47
                for [a, b] in [[1, 0], [-1, 0], [0, 1], [0, -1]]:
                    if canCross(h, x, y, x + a, y + b):
                        add(i + a + b * COLS)
                for p in h.pipes:
                    if i == (p.cb if rev else p.ca):
                        add(p.ca if rev else p.cb)
            return d

        walk: const = _callback_46
        kw__from: const = walk(start, False)
        to: const = walk(end, True)

        def _callback_48(p):
            dx: const = p.bx - p.ax
            dy: const = p.by - p.ay
            t: const = clamp(((x - p.ax) * dx + (y - p.ay) * dy) / (dx * dx + dy * dy or 1), 0, 1)
            return Math.hypot(x - p.ax - t * dx, y - p.ay - t * dy) > r + 24

        clear: const = lambda x, y, r: spans.every(_callback_48)

        # Directed grid distances account for bends and one-way pipes.
        # A shortcut is reached at its entrance, never at the exit or cup.
        def before(x,y):
            i: const = cellIdx(x,y)
            return Number.isFinite(kw__from[end]) and to[i] > 0 and kw__from[i]+to[i] == kw__from[end]

        def jumpBefore(k):
            cx: const = k.x + k.w/2
            cy: const = k.y + k.h/2
            # A wide pad can straddle several lanes. Check travel direction
            # as well as distance so a shortcut on the takeoff side fails.
            half: const = (k.h if k.dx else k.w)/2
            for offset in range(0,Math.ceil(half/R)):
                for sign in [-1,1]:
                    x: const = cx - k.dy*offset*R*sign
                    y: const = cy + k.dx*offset*R*sign
                    nxt: const = cellIdx(x+k.dx*CELL,y+k.dy*CELL)
                    col: const = Math.floor(x/CELL)
                    row: const = Math.floor(y/CELL)
                    if before(x,y) and to[nxt] < to[cellIdx(x,y)] and to[nxt] > 0 and canCross(h,col,row,col+k.dx,row+k.dy):
                        return True
            return False

        def _callback_49(x, y):
            i: const = cellIdx(x, y)
            return (
                before(x,y)
                and kw__from[i] + h.dist[i] == h.dist[start]
            ) and zoneAt(h, x, y) != "water"

        live: const = _callback_49

        def _callback_50(x, y, nx, ny, len):
            active: let = False
            for d in range(-18, len + 18 + 1, 6):
                a: const = x + nx * d
                b: const = y + ny * d
                if not clear(a, b, 21):
                    return False
                if (d >= 12 and d <= len - 12) and live(a, b):
                    active = True
            return active

        return {
            "forward": kw__from,
            "before": before,
            "jumpBefore": jumpBefore,
            "bear": lambda x, y, nx, ny: (
                clear(x, y, 55) and [18, 40].some(lambda d: live(x + d * nx, y + d * ny))
            ),
            "worm": _callback_50,
        }

    def auditTraffic(h):
        t: const = traffic(h)
        if h.shortcut or h.holeWarp:
            if h.jaw and not t.before(h.jaw.x,h.jaw.y):
                return False
            if not h.kickers.every(t.jumpBefore):
                return False
        return h.bears.every(lambda b: t.bear(b.mx, b.my, b.nx, b.ny)) and h.worms.every(
            lambda w: t.worm(w.bx, w.by, w.nx, w.ny, w.len)
        )

    def placeBear(h, r):
        route: const = traffic(h)
        cand: const = []
        for cl in h.cells:
            c: const = Math.floor(cl.x / CELL)
            rr: const = Math.floor(cl.y / CELL)
            if not laneCellOK(h, c, rr):
                continue
            for [dx, dy] in [[1, 0], [-1, 0], [0, 1], [0, -1]]:
                nc: const = c + dx
                nr: const = rr + dy
                if (fairC(h, nc, nr) or reserved(h, nc, nr)) or optional(h.open).has(
                    edgeKey(c, rr, dx, dy)
                ):
                    continue
                bear: const = {
                    "mx": (c + 0.5 + dx * 0.5) * CELL,
                    "my": (rr + 0.5 + dy * 0.5) * CELL,
                    "nx": -dx,
                    "ny": -dy,
                    "reach": 46,
                    "cell": [nc, nr],
                }
                if (fairN4(h, nc, nr) != 1 or not safeBearSite(h, bear)) or not route.bear(
                    bear.mx, bear.my, -dx, -dy
                ):
                    continue
                cand.push({"c": c, "rr": rr, "bear": bear})
        if not cand.length:
            return False
        _fields_51: const = cand[Math.floor(r() * cand.length)]
        c: const = _fields_51.c
        rr: const = _fields_51.rr
        bear: const = _fields_51.bear
        h.claim[rr * COLS + c] = 1
        h.reserve.push(bear.cell)
        h.bears.push({**bear, "P": 5 + r() * 2.5, "ph": r() * 10})
        return True

    def placeWorm(h, r):
        route: const = traffic(h)
        h.open = h.open or construct(Set)
        h.obRuns = h.obRuns or []
        for t in range(0, 60):
            cl: const = h.cells[Math.floor(r() * h.cells.length)]
            c: const = Math.floor(cl.x / CELL)
            rr: const = Math.floor(cl.y / CELL)
            [dx, dy] = unpack([[1, 0], [-1, 0], [0, 1], [0, -1]][Math.floor(r() * 4)])
            oc: const = c + dx
            orr: const = rr + dy
            if (fairC(h, oc, orr) or fairN4(h, oc, orr) != 1) or reserved(h, oc, orr):
                continue
            lane: const = []
            k: let = 0
            while fairC(h, c - dx * k, rr - dy * k) and k < 4:
                lane.push([c - dx * k, rr - dy * k])
                k += 1

            def _callback_52(_arg_53):
                [a, b] = unpack(_arg_53)
                return laneCellOK(h, a, b)

            if (lane.length < 2 or lane.length > 3) or not lane.every(_callback_52):
                continue
            bc: const = c - dx * k
            br: const = rr - dy * k
            if fairN4(h, bc, br) != 1 or reserved(h, bc, br):
                continue
            if h.open.has(edgeKey(lane[lane.length - 1][0], lane[lane.length - 1][1], -dx, -dy)):
                continue
            if not route.worm(
                (bc + 0.5 + dx * 0.5) * CELL, (br + 0.5 + dy * 0.5) * CELL, dx, dy, lane.length * CELL
            ):
                continue
            for [a, b] in lane:
                h.claim[b * COLS + a] = 1
            h.open.add(edgeKey(c, rr, dx, dy))
            ex: const = (c + 1) * CELL if dx > 0 else c * CELL if dx < 0 else None
            ey: const = (rr + 1) * CELL if dy > 0 else rr * CELL if dy < 0 else None
            h.obRuns.push(
                {
                    "x0": ex if loose_ne(ex, None) else c * CELL,
                    "y0": ey if loose_ne(ey, None) else rr * CELL,
                    "x1": ex if loose_ne(ex, None) else (c + 1) * CELL,
                    "y1": ey if loose_ne(ey, None) else (rr + 1) * CELL,
                    "nx": dx,
                    "ny": dy,
                    "out": [[oc, orr]],
                    "worm": 1,
                }
            )
            h.reserve.push([bc, br])
            bx: const = (bc + 0.5 + dx * 0.5) * CELL
            by: const = (br + 0.5 + dy * 0.5) * CELL
            h.worms.push(
                {
                    "bx": bx,
                    "by": by,
                    "nx": dx,
                    "ny": dy,
                    "len": lane.length * CELL,
                    "r": 9,
                    "th": 13,
                    "P": 4.5 + r() * 2,
                    "ph": r() * 10,
                    "cell": [bc, br],
                }
            )
            return True
        return False

    def placeHoleWarp(h, r):
        maxD: let = 0
        for c in h.cells:
            d: const = h.dist[cellIdx(c.x, c.y)]
            if d < 999:
                maxD = Math.max(maxD, d)

        def _callback_54(cl):
            c: const = Math.floor(cl.x / CELL)
            rr: const = Math.floor(cl.y / CELL)
            d: const = h.dist[rr * COLS + c]
            return (
                (d < 999 and d >= Math.max(5, maxD * 0.45)) and shortcutSite(h, cl.x, cl.y, CAPR + 1)
            ) and laneCellOK(h, c, rr)

        ent: const = h.cells.filter(_callback_54)
        cl0: const = h.cup
        lvC: const = lvAt(h, cl0.x, cl0.y)

        def _callback_55(cl):
            d: const = Math.hypot(cl.x - cl0.x, cl.y - cl0.y)
            i: const = cellIdx(cl.x, cl.y)
            return (
                (((d > 40 and d < 85) and lvAt(h, cl.x, cl.y) == lvC) and (not h.claim[i]))
                and los(h, cl.x, cl.y, cl0.x, cl0.y)
            ) and (
                not h.zones.some(
                    lambda o: (
                        ((cl.x > o.x - 8 and cl.x < o.x + o.w + 8) and cl.y > o.y - 8)
                        and cl.y < o.y + o.h + 8
                    )
                )
            )

        ext: const = h.cells.filter(_callback_55)
        if not ent.length or not ext.length:
            return False
        # Try other entrances before giving up a warp on a jump course.
        def afterJumps(site):
            route: const = traffic({**h,"holeWarp":{"ax":site.x,"ay":site.y,"bx":h.cup.x,"by":h.cup.y}})
            return h.kickers.every(route.jumpBefore)

        eligible: const = ent.filter(afterJumps) if h.kickers.length else ent
        if not eligible.length:
            return False
        a: const = eligible[Math.floor(r()*eligible.length)]
        b: const = ext[Math.floor(r() * ext.length)]
        d: const = Math.hypot(cl0.x - b.x, cl0.y - b.y)
        h.claim[cellIdx(a.x, a.y)] = 1
        h.claim[cellIdx(b.x, b.y)] = 1
        h.holeWarp = {
            "ax": a.x,
            "ay": a.y,
            "r": CUPR,
            "bx": b.x,
            "by": b.y,
            "dx": (cl0.x - b.x) / d,
            "dy": (cl0.y - b.y) / d,
        }
        return True

    PLACERS: const = {
        "cookie": placeCookie,
        "jump": placeJump,
        "slope": placeSlope,
        "spinner": placeSpinner,
        "gate": placeGate,
        "mill": placeMill,
        "bumper": placeBumpers,
    }

    def buildHole(par, idx, r, model, sig, plan):
        sig = sig or []
        L: const = coalesce(
            optional(plan).legs, 2 + Math.floor(r() * 2) + (1 if idx >= 12 and r() < 0.3 else 0)
        )
        pts: let = None
        w: let = 2
        long: const = sig.some(lambda s: ((s == "jump" or s == "pipe") or s == "pipemaze") or s == "ramp")
        for t in count_while(0, lambda: t < 50 and (not pts), lambda: increment(t)):
            w = coalesce(optional(plan).width, 2 if r() < 0.5 else 3)
            pts = makePath(r, L, w, long and t < 35)
        if not pts:
            return None
        off: const = 1 if w == 2 else 0.5
        g: const = construct(Uint8Array, COLS * ROWS)
        for i in range(0, L):
            a: const = pts[i]
            b: const = pts[i + 1]
            x0: const = Math.min(a[0], b[0])
            x1: const = Math.max(a[0], b[0])
            y0: const = Math.min(a[1], b[1])
            y1: const = Math.max(a[1], b[1])
            cx0: const = x0 if w == 2 else x0 - 1
            cy0: const = y0 if w == 2 else y0 - 1
            for yy in range(cy0, y1 + 1 + 1):
                for xx in range(cx0, x1 + 1 + 1):
                    if ((xx >= 0 and yy >= 0) and xx < COLS) and yy < ROWS:
                        g[yy * COLS + xx] = 1
        P: let = pts.map(lambda p: {"x": (p[0] + off) * CELL, "y": (p[1] + off) * CELL})
        fx: const = r() < 0.5
        fy: const = r() < 0.25
        g2: const = construct(Uint8Array, COLS * ROWS)
        for rr in range(0, ROWS):
            for c in range(0, COLS):
                g2[(ROWS - 1 - rr if fy else rr) * COLS + (COLS - 1 - c if fx else c)] = g[rr * COLS + c]
        P = P.map(lambda p: {"x": W - p.x if fx else p.x, "y": H - p.y if fy else p.y})
        h: const = {
            "par": par,
            "idx": idx,
            "L": L,
            "w": w,
            "P": P,
            "grid": g2,
            "lv": construct(Uint8Array, COLS * ROWS),
            "claim": construct(Uint8Array, COLS * ROWS),
            "ramp": None,
            "tee": P[0],
            "cup": P[L],
            "zones": [],
            "bumpers": [],
            "boosts": [],
            "mills": [],
            "pipes": [],
            "cookies": [],
            "shortcut": None,
            "bears": [],
            "worms": [],
            "holeWarp": None,
            "reserve": [],
            "toasters": [],
            "candies": [],
            "kickers": [],
            "slopes": [],
            "spinners": [],
            "gates": [],
            "well": None,
            "tunnel": None,
            "island": 0,
            "types": [],
            "sig": sig.slice(),
        }
        h.claim[cellIdx(h.tee.x, h.tee.y)] = 1
        board: let = False
        if sig.includes("ramp"):
            board = makeBoard(h)
            if not board:
                return None
        elif idx >= 9 and r() < 0.25:
            board = makeBoard(h)
        if sig.includes("pipe") and (not placePipe(h, r)):
            return None
        if sig.includes("pipemaze") and (not placePipeMaze(h, r)):
            return None
        if sig.includes("island"):
            if not placeIsland(h, r):
                return None
        elif (idx >= 2 and (not sig.includes("pipemaze"))) and r() < 0.35 * GDP.island_w:
            placeIsland(h, r)
        bfsDist(h)
        if h.dist[cellIdx(h.tee.x, h.tee.y)] >= 999:
            return None
        for i in range(0, COLS * ROWS):
            if g2[i] and h.dist[i] >= 999:
                g2[i] = 0
                h.lv[i] = 0
        h.cells = []
        for rr in range(0, ROWS):
            for c in range(0, COLS):
                if g2[rr * COLS + c]:
                    h.cells.push({"x": (c + 0.5) * CELL, "y": (rr + 0.5) * CELL})
        if not followsCourse(h):
            return None
        makeSegs(h)
        for s in sig:
            f: const = PLACERS[s]
            if f and (not f(h, r)):
                return None
        if sig.includes("crown"):
            h.well = {"x": h.cup.x, "y": h.cup.y, "r": 46, "s": -100}
        stage: const = band(h)
        extra: const = (
            0
            if idx < 1
            else clamp(
                Math.round(1.2 * GDP.elements_ratio[4] + r() * 0.6) + stage - sig.length, 0, 2 + stage
            )
        )
        addObstacles(h, r, model, extra)
        if ((not sig.includes("cookie") and idx >= 3) and r() < 0.12) and placeCookie(h, r):
            h.types.push("cookie")
        if sig.includes("toaster"):
            if not placeToaster(h, r):
                return None
        elif (idx >= 2 and r() < 0.3) and placeToaster(h, r):
            h.types.push("toaster")
        if sig.includes("candy"):
            if not placeCandyRiver(h, r):
                return None
        elif (idx >= 1 and r() < 0.5) and placeCandyRiver(h, r):
            h.types.push("candy")
        placeOB(h, r, stage + 1)
        if idx >= 1 and r() < 0.3:
            placeTeeOB(h)
        if sig.includes("holewarp"):
            if not placeHoleWarp(h, r):
                return None
        elif (idx >= 2 and r() < 0.2) and placeHoleWarp(h, r):
            h.types.push("holewarp")
        if sig.includes("worm"):
            if not placeWorm(h, r):
                return None
        elif (idx >= 3 and r() < 0.45) and placeWorm(h, r):
            h.types.push("worm")
        if h.obRuns and h.obRuns.length:
            makeSegs(h)
            if h.obRuns.some(lambda o: not o.worm):
                h.types.push("ob")
        if sig.includes("bear"):
            if not placeBear(h, r):
                return None
        elif (idx >= 3 and r() < 0.18) and placeBear(h, r):
            h.types.push("bear")
        if ((idx >= 6 and (not h.holeWarp)) and r() < 0.45) and placeShortcut(h, r):
            h.types.push("balloon")
        if idx >= 2 and r() < 0.25 + stage * 0.15:
            placeBunker(h, r, "chocolate")
        if idx >= 1 and r() < GDP.tunnel_w:
            s: const = spot(h, r, 2 * CELL, 50)
            if s and freeRect(h, rectOn(s.lg, s.cx, s.cy, 2 * CELL, 2 * s.half)):
                h.tunnel = {
                    "x": s.cx,
                    "y": s.cy,
                    "ux": s.lg.ux,
                    "uy": s.lg.uy,
                    "len": 2 * CELL,
                    "half": s.half,
                }
        if not validRandomLayout(h):
            return None
        if idx >= 1 and r() < 0.55:
            placeJaw(h,r)
        if (h.shortcut or h.holeWarp) and not auditTraffic(h):
            return None
        h.types = [
            *construct(
                Set,
                [
                    *sig.filter(lambda s: s != "island" or h.island),
                    *(["ramp"] if board and (not sig.includes("ramp")) else []),
                    *h.types,
                ],
            )
        ]
        return h

    keyOf: const = lambda x, y: Math.floor(x / 20) * 100 + Math.floor(y / 20)

    def candidates(h, x, y, r):
        out: const = []
        if los(h, x, y, h.cup.x, h.cup.y):
            d: const = Math.hypot(h.cup.x - x, h.cup.y - y)
            a: const = Math.atan2(h.cup.y - y, h.cup.x - x)
            for f in [1, 1.12, 1.3, 1.6, 2]:
                out.push(
                    {
                        "ang": a,
                        "v": adjV(h, x, y, h.cup.x, h.cup.y, vForDist(Math.min(d * f, MAXD))),
                        "tx": h.cup.x,
                        "ty": h.cup.y,
                        "cup": 1,
                    }
                )
        for p in h.pipes:
            if not los(h, x, y, p.ax, p.ay):
                continue
            d: const = Math.hypot(p.ax - x, p.ay - y)
            a: const = Math.atan2(p.ay - y, p.ax - x)
            for f in [1.15, 1.5, 2]:
                out.push(
                    {
                        "ang": a,
                        "v": adjV(h, x, y, p.ax, p.ay, vForDist(Math.min(d * f + 20, MAXD))),
                        "tx": p.ax,
                        "ty": p.ay,
                        "pipe": 1,
                    }
                )
        cells: let = h.cells
        if cells.length > 44:
            cells = cells.slice()
            for i in range(0, 44):
                j: const = i + Math.floor(r() * (cells.length - i))
                t: const = cells[i]
                cells[i] = cells[j]
                cells[j] = t
            cells = cells.slice(0, 44)
        l0: const = lvAt(h, x, y)
        for c in cells:
            dx: const = c.x - x
            dy: const = c.y - y
            d: const = Math.hypot(dx, dy)
            if (d < 20 or d > MAXD) or not los(h, x, y, c.x, c.y):
                continue
            a: const = Math.atan2(dy, dx)
            out.push({"ang": a, "v": adjV(h, x, y, c.x, c.y, vForDist(d)), "tx": c.x, "ty": c.y})
            out.push(
                {
                    "ang": a,
                    "v": adjV(h, x, y, c.x, c.y, vForDist(Math.min(d + 60, MAXD))),
                    "tx": c.x,
                    "ty": c.y,
                }
            )
            if lvAt(h, c.x, c.y) != l0 or h.kickers.length:
                out.push(
                    {
                        "ang": a,
                        "v": adjV(h, x, y, c.x, c.y, vForDist(Math.min(d + 130, MAXD))),
                        "tx": c.x,
                        "ty": c.y,
                    }
                )
        return out

    def solve(h, maxDepth, r, live=False):
        opt: const = {"checkBear": True, "mills": live, "bonus": live, "capR": CAPR, "sand": 1, "t": 0}
        phases: const = (
            4
            if live
            and (h.jaw or [h.mills, h.worms, h.cookies, h.gates, h.toasters, h.candies].some(
                lambda o: optional(o).length
            ))
            else 1
        )
        fr: let = [{"x": h.tee.x, "y": h.tee.y, "path": []}]
        seen: const = construct(Set, [keyOf(h.tee.x, h.tee.y)])
        for depth in range(1, maxDepth + 1):
            opt.opening = depth == 1
            opt.shot = depth
            next: const = []
            for nd in fr:
                for c in candidates(h, nd.x, nd.y, r):
                    aim: const = guideShot(h, nd, {"ang": c.ang, "p": c.v / VMAX}) if live else None
                    for phase in range(0, phases):
                        if live:
                            opt.t = r() * 12
                        s: const = simShot(
                            h,
                            nd.x,
                            nd.y,
                            coalesce(optional(aim).ang, c.ang),
                            Math.max(50, aim.p * VMAX) if aim else c.v,
                            opt,
                        )
                        if s.r == "sink" or s.r == "rest" and not s.ob:
                            shot: const = {"x":nd.x,"y":nd.y,"time":opt.t,"opening":opt.opening,"number":depth,
                                           "angle":coalesce(optional(aim).ang,c.ang),
                                           "speed":Math.max(50,aim.p*VMAX) if aim else c.v}
                            if s.r == "sink":
                                return {"min": depth, "path": nd.path.concat([shot])}
                            k: const = keyOf(s.x, s.y)
                            if not seen.has(k):
                                seen.add(k)
                                next.push(
                                    {
                                        "x": s.x,
                                        "y": s.y,
                                        "path": nd.path.concat([shot]),
                                        "d": h.dist[cellIdx(s.x, s.y)],
                                    }
                                )
            next.sort(lambda a, b: a.d - b.d)
            fr = next.slice(0, 16 if depth >= 2 else 24)
        return {"min": Infinity}

    def playableAtLevel(h, model, r):
        if not validRandomLayout(h) or not auditTraffic(h):
            return False
        test: const = {**h}
        for k in ["mills", "gates", "cookies", "spinners", "worms", "toasters", "candies", "slopes"]:
            test[k] = (h[k] or []).map(lambda o: {**o})
        configure(test, model)
        result: const = solve(test, 8, r, True)
        if not Number.isFinite(result.min):
            return False
        return encounters(test,routeSamples(test,result.path))

    def sigFor(sig, attempt):
        return [] if attempt > 30 else sig.slice(0, 1) if attempt > 20 else sig

    def attemptOnce(par, idx, seedBase, attempt, model, sig, plan):
        r: const = mulberry(unsigned_shift(seedBase * 31 + attempt * 7919 + idx * 104729, 0))
        h: const = buildHole(
            par, idx, r, model, sigFor(sig or [], attempt), plan if attempt <= 24 else None
        )
        if not h:
            return {"h": None, "ok": False, "min": 99, "E": None}
        ok: const = playableAtLevel(h, model, r)
        return {"h": h, "ok": ok}

    def genHoleSync(par, idx, seed, model, maxA, sig):
        for a in range(1, (maxA or 40) + 1):
            best: const = attemptOnce(par, idx, seed, a, model, sig)
            if best.ok:
                return {"best": best, "attempts": a}
        return {"best": None, "attempts": maxA or 40}

    if type_of(module) != "undefined":
        module.exports = {
            "toastUp": toastUp,
            "candyUp": candyUp,
            "onCandy": onCandy,
            "bfsDist": bfsDist,
            "cellIdx": cellIdx,
            "bearGrab": bearGrab,
            "pawRange": pawRange,
            "wormHead": wormHead,
            "wormExt": wormExt,
            "genHoleSync": genHoleSync,
            "attemptOnce": attemptOnce,
            "simShot": simShot,
            "step": step,
            "vForDist": vForDist,
            "buildHole": buildHole,
            "mulberry": mulberry,
            "los": los,
            "hAt": hAt,
            "W": W,
            "H": H,
            "CELL": CELL,
            "COLS": COLS,
            "ROWS": ROWS,
            "CUPR": CUPR,
            "R": R,
        }

    def configure(h, m):
        if h.ai:
            return h.ai
        a: const = assign(h.ai, profile(h.idx, m))
        for k in ["mills", "gates", "cookies", "spinners"]:
            for v in h[k] or []:
                v.w *= a.pace
        for k in ["worms", "toasters", "candies"]:
            for v in h[k] or []:
                v.P /= a.pace
                v.ph /= a.pace
        for z in h.slopes or []:
            z.ax *= a.pace
            z.ay *= a.pace
        return a

    def guideShot(h, b, a):
        cfg: const = h.ai or profile(h.idx, {"samples": 0, "bad": 0, "tests": 0, "misses": 0})
        angle: const = cfg.angle
        speed: const = cfg.power
        targets: const = [
            h.cup,
            *h.pipes.map(lambda p: {"x": p.ax, "y": p.ay, "pipe": True}),
            *h.P.slice(1, -1),
        ]
        if h.holeWarp:
            targets.push({"x": h.holeWarp.ax, "y": h.holeWarp.ay})
        best: let = Infinity
        choice: let = a
        for q in targets:
            dx: const = q.x - b.x
            dy: const = q.y - b.y
            d: const = Math.hypot(dx, dy)
            if (d < 1 or d > MAXD) or not los(h, b.x, b.y, q.x, q.y):
                continue
            ang: const = Math.atan2(dy, dx)
            delta: const = Math.abs(Math.atan2(Math.sin(ang - a.ang), Math.cos(ang - a.ang)))
            power: const = vForDist(d + (23 if q == h.cup else 42 if q.pipe else 3)) / VMAX
            diff: const = Math.abs(a.p - power)
            cost: const = delta / angle + diff / speed
            if (delta < angle and diff < speed) and cost < best:
                choice = {"ang": ang, "p": power}
                best = cost
        return choice
