"""Shared simulation for CPython and the browser build. Units are pixels and seconds."""

import math as Math
from types import SimpleNamespace


class State(SimpleNamespace):
    def __getattr__(self, name):
        if name.startswith("__"):
            raise AttributeError(name)
        return None


def state(value):
    if isinstance(value, dict):
        return State(**{k: state(v) for k, v in value.items()})
    if isinstance(value, list):
        return [state(v) for v in value]
    return value


def load_hole(data):
    h = state(data)
    h.grid = list(map(int, h.grid))
    h.lv = list(map(int, h.lv))
    for name in "zones bumpers boosts mills pipes kickers slopes spinners gates cookies bears worms toasters candies".split():
        if getattr(h, name) is None:
            setattr(h, name, [])
    h.segs = []
    for y in range(ROWS + 1):
        for x in range(COLS + 1):
            for prefix, dx, dy in [("v", 1, 0), ("h", 0, 1)]:
                if f"{prefix}{x},{y}" in (h.open or []):
                    continue
                if (fairC(h, x, y) or fairC(h, x - dx, y - dy)) and not canCross(h, x - dx, y - dy, x, y):
                    h.segs.append([x * CELL, y * CELL, (x + dy) * CELL, (y + dx) * CELL])
    h.bucket = [
        [
            i
            for i, (x1, y1, x2, y2) in enumerate(h.segs)
            if x1 - R <= (x + 1) * CELL
            and x2 + R >= x * CELL
            and y1 - R <= (y + 1) * CELL
            and y2 + R >= y * CELL
        ]
        for y in range(ROWS)
        for x in range(COLS)
    ]
    return h


def newBall(x, y, vx, vy):
    return State(x=x, y=y, sx=x, sy=y, vx=vx, vy=vy)


# browser-source
CELL = 36
COLS = 12
ROWS = 20
W = COLS * CELL
H = ROWS * CELL
R = 5.5
CUPR = 12
CAPR = 7
DT = 1 / 180
VMAX = 660
K0 = 1.15
C0 = 20
REST = 0.78
CAPV = 280
HB = 12
GR = 1800
PAW_ANGLE = 0.68


def clamp(v, lo, hi):
    return max(lo, min(hi, v))


def cellIdx(x, y):
    return clamp(Math.floor(y / CELL), 0, ROWS - 1) * COLS + clamp(Math.floor(x / CELL), 0, COLS - 1)


def inR(o, x, y):
    return x > o.x and x < o.x + o.w and y > o.y and y < o.y + o.h


def distFor(v):
    return v / K0 - C0 / (K0 * K0) * Math.log(1 + K0 * v / C0)


MAXD = distFor(VMAX)


def vForDist(distance):
    if distance >= MAXD:
        return VMAX
    lo, hi = 0, VMAX
    for i in range(20):
        mid = (lo + hi) / 2
        if distFor(mid) < distance:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def isSpill(z):
    return z.type == "water" or z.type == "sand" or z.type == "chocolate"


def spillRadius(z, angle):
    power = 4.5 if z.jump or z.candy else 2.5
    bound = (abs(Math.cos(angle)) ** power + abs(Math.sin(angle)) ** power) ** (-1 / power)
    phase = (z.x * 0.17 + z.y * 0.29) % (2 * 3.141592653589793)
    return bound * (
        0.89
        + 0.06 * Math.sin(3 * angle + phase)
        + 0.035 * Math.cos(5 * angle - phase)
        + 0.015 * Math.sin(8 * angle + phase)
    )


def inZone(z, x, y):
    if x < z.x or x > z.x + z.w or y < z.y or y > z.y + z.h:
        return False
    if not isSpill(z):
        return True
    dx = 2 * (x - z.x) / z.w - 1
    dy = 2 * (y - z.y) / z.h - 1
    return Math.hypot(dx, dy) <= spillRadius(z, Math.atan2(dy, dx))


def inJaw(j, x, y):
    return (x-j.x)**2 + (y-j.y)**2 <= j.r*j.r


def jawOpen(j, t):
    u = phaseAt(j, t)
    lift = clamp(min((u-0.22)/0.12, (1-u)/0.10), 0, 1)
    return lift*lift*(3-2*lift)


def jawCaught(h, b, t):
    return h.jaw and not b.air and inJaw(h.jaw,b.x,b.y) and jawOpen(h.jaw,t) < 0.45


def zoneAt(h, x, y):
    if h.jaw and inJaw(h.jaw,x,y):
        return "sand"
    for z in h.zones:
        if inZone(z, x, y):
            return z.type
    return None


def fairC(h, c, r):
    return c >= 0 and c < COLS and r >= 0 and r < ROWS and h.grid[r * COLS + c] == 1


def canCross(h, c1, r1, c2, r2):
    if not fairC(h, c1, r1) or not fairC(h, c2, r2):
        return False
    a, b = h.lv[r1 * COLS + c1], h.lv[r2 * COLS + c2]
    if a == b:
        return True
    p = h.ramp
    if not p:
        return False
    dx, dy = c2 - c1, r2 - r1
    if a == 2:
        return (dx == -p.gx and dy == -p.gy) if b == 0 else (dx == p.gx and dy == p.gy)
    if b == 2:
        return (dx == p.gx and dy == p.gy) if a == 0 else (dx == -p.gx and dy == -p.gy)
    return False


def inRamp(h, x, y):
    return bool(h.ramp) and inR(h.ramp, x, y)


def hitSeg(b, x1, y1, x2, y2, rad, e):
    dx, dy = x2 - x1, y2 - y1
    length = dx * dx + dy * dy
    t = clamp(((b.x - x1) * dx + (b.y - y1) * dy) / length, 0, 1) if length else 0
    cx, cy = x1 + t * dx, y1 + t * dy
    ex, ey = b.x - cx, b.y - cy
    d2 = ex * ex + ey * ey
    if d2 >= rad * rad:
        return False
    d = Math.sqrt(d2) or 0.0001
    nx, ny = ex / d, ey / d
    b.x = cx + nx * rad
    b.y = cy + ny * rad
    vn = b.vx * nx + b.vy * ny
    if vn < 0:
        b.vx -= (1 + e) * vn * nx
        b.vy -= (1 + e) * vn * ny
        b.hit = max(b.hit or 0, -vn)
    return True


def walls(b, h):
    nearby = h.bucket[cellIdx(b.x, b.y)]
    for turn in range(2):
        for i in nearby:
            seg = h.segs[i]
            hitSeg(b, seg[0], seg[1], seg[2], seg[3], R, REST)


def obCheck(b, h):
    if fairC(h, Math.floor(b.x / CELL), Math.floor(b.y / CELL)):
        return 0
    b.obx, b.oby = b.x, b.y
    b.x = b.sx if b.sx != None else h.tee.x
    b.y = b.sy if b.sy != None else h.tee.y
    b.vx = b.vy = b.air = b.airT = b.still = 0
    return 4


def pawRange(bb):
    return min(bb.reach, 40)


def bearGrab(h, b):
    if b.air or b.warp:
        return -1
    for i in range(len(h.bears)):
        bb = h.bears[i]
        dx, dy = b.x - bb.mx, b.y - bb.my
        x = dx * bb.nx + dy * bb.ny
        z = -dx * bb.ny + dy * bb.nx
        if x > 0 and abs(z) <= x * Math.tan(PAW_ANGLE) and x * x + z * z <= pawRange(bb) ** 2:
            return i
    return -1


def clearOfPaw(b, x0, y0, x1, y1):
    dx = max(x0 - b.mx, b.mx - x1, 0)
    dy = max(y0 - b.my, b.my - y1, 0)
    return Math.hypot(dx, dy) >= pawRange(b) + CELL


def safeBearSite(h, b):
    for z in h.zones:
        if isSpill(z) and not clearOfPaw(b, z.x, z.y, z.x + z.w, z.y + z.h):
            return False
    for o in h.obRuns or []:
        if not clearOfPaw(b, min(o.x0, o.x1), min(o.y0, o.y1), max(o.x0, o.x1), max(o.y0, o.y1)):
            return False
    return True


def phaseAt(k, t):
    return (((t + k.ph) % k.P) + k.P) % k.P / k.P


def toastUp(k, t):
    u = phaseAt(k, t)
    if u < 0.5:
        return 0
    if u < 0.54:
        return (u - 0.5) / 0.04
    if u < 0.84:
        return 1
    return 1 - (u - 0.84) / 0.13 if u < 0.97 else 0


def toastRising(k, t):
    u = phaseAt(k, t)
    return u >= 0.5 and u < 0.54


def candyUp(c, t):
    # Saved courses may still carry the old permanent middle-row flag.
    u = phaseAt(c, t)
    if u < 0.42:
        return 0
    if u < 0.5:
        return (u - 0.42) / 0.08
    return 1 if u < 0.9 else 1 - (u - 0.9) / 0.1


def onCandy(h, x, y, t, o):
    if not h.candies or not len(h.candies):
        return False
    for z in h.zones:
        if z.candy and inZone(z, x, y):
            if not o or not o.mills:
                return True
            for c in h.candies:
                if (x - c.x) ** 2 + (y - c.y) ** 2 < (c.r + R * 0.5) ** 2 and candyUp(c, t) > 0.55:
                    return True
    return False


def wormExt(w, t):
    u = phaseAt(w, t)
    if u < 0.45 or u >= 0.9:
        return 0
    if u >= 0.55 and u < 0.66:
        return 1
    k = (u - 0.45) / 0.1 if u < 0.55 else 1 - (u - 0.66) / 0.24
    return k * k * (3 - 2 * k)


def wormHead(w, t):
    e = wormExt(w, t)
    d = w.r + e * (w.len - w.r)
    v = (wormExt(w, t + 0.004) - e) * (w.len - w.r) / 0.004
    return dict(x=w.bx + w.nx * d, y=w.by + w.ny * d, vx=w.nx * v, vy=w.ny * v, e=e)


def gatePos(g, t):
    a = g.ph + g.w * t
    offset = Math.sin(a) * g.amp
    speed = Math.cos(a) * g.amp * g.w
    return dict(x=g.x + g.lx * offset, y=g.y + g.ly * offset, vx=g.lx * speed, vy=g.ly * speed)


def movingBox(b, k, t, horizontal, vertical, restitution):
    p = gatePos(k, t)
    hx = horizontal if k.lx else vertical
    hy = vertical if k.lx else horizontal
    x0, x1 = p["x"] - hx, p["x"] + hx
    y0, y1 = p["y"] - hy, p["y"] + hy
    if b.x < x0 - R or b.x > x1 + R or b.y < y0 - R or b.y > y1 + R:
        return
    b.vx -= p["vx"]
    b.vy -= p["vy"]
    hitSeg(b, x0, y0, x1, y0, R, restitution)
    hitSeg(b, x1, y0, x1, y1, R, restitution)
    hitSeg(b, x1, y1, x0, y1, R, restitution)
    hitSeg(b, x0, y1, x0, y0, R, restitution)
    b.vx += p["vx"]
    b.vy += p["vy"]


def movers(b, h, t):
    for m in h.mills:
        a = m.ph + m.w * t
        dx, dy = Math.cos(a) * m.arm, Math.sin(a) * m.arm
        f = clamp(((b.x - m.x) * dx + (b.y - m.y) * dy) / (dx * dx + dy * dy), -1, 1)
        vx, vy = -m.w * dy * f, m.w * dx * f
        b.vx -= vx
        b.vy -= vy
        hitSeg(b, m.x - dx, m.y - dy, m.x + dx, m.y + dy, R + 2.5, 0.7)
        b.vx += vx
        b.vy += vy
    for w in h.worms:
        p = wormHead(w, t)
        if p["e"] <= 0:
            continue
        x, y = p["x"], p["y"]
        b.vx -= p["vx"]
        b.vy -= p["vy"]
        hitSeg(b, x, y, x, y, R + w.r, 0.6)
        b.vx += p["vx"]
        b.vy += p["vy"]
        length = (x - w.bx) * w.nx + (y - w.by) * w.ny - w.r * 0.6
        if length > 1:
            for side in [-1, 1]:
                sx = w.bx - w.ny * w.th * side / 2
                sy = w.by + w.nx * w.th * side / 2
                hitSeg(b, sx, sy, sx + w.nx * length, sy + w.ny * length, R, 0.5)
    for k in h.cookies:
        movingBox(b, k, t, k.r, k.th / 2, 0.55)
    for k in h.toasters or []:
        rising = toastRising(k, t)
        if not rising and toastUp(k, t) < 0.3:
            continue
        for slot in k.slots:
            dx, dy = b.x - k.x - k.ux * slot, b.y - k.y - k.uy * slot
            a = dx * k.ux + dy * k.uy
            v = -dx * k.uy + dy * k.ux
            ht = 2.6 + R
            if abs(v) > k.half + R or abs(a) >= ht:
                continue
            if rising and not b.air:
                b.toastFlight = True
                # Aim across the lane at the nearest off-course cell centre.
                cx, cy = Math.floor(b.x / CELL), Math.floor(b.y / CELL)
                side = 1 if v >= 0 else -1
                for distance in range(1, ROWS + COLS + 1):
                    tx = cx - side * k.uy * distance
                    ty = cy + side * k.ux * distance
                    if not fairC(h, tx, ty):
                        break
                    tx = cx + side * k.uy * distance
                    ty = cy - side * k.ux * distance
                    if not fairC(h, tx, ty):
                        break
                b.air, b.airT, b.airH = 0.8, 0, 85
                b.vx = ((tx + 0.5) * CELL - b.x) / b.air
                b.vy = ((ty + 0.5) * CELL - b.y) / b.air
                b.rolling = b.still = 0
                return
            sign = 1 if a >= 0 else -1
            b.x += k.ux * (sign * ht - a)
            b.y += k.uy * (sign * ht - a)
            vn = (b.vx * k.ux + b.vy * k.uy) * sign
            if vn < 0:
                b.vx -= 1.6 * vn * sign * k.ux
                b.vy -= 1.6 * vn * sign * k.uy
                b.hit = max(b.hit or 0, -vn)
            if abs(a) < ht - 3:
                pv = (b.vx * k.ux + b.vy * k.uy) * sign
                if pv < 110:
                    b.vx += k.ux * sign * (110 - pv)
                    b.vy += k.uy * sign * (110 - pv)
    for g in h.gates:
        movingBox(b, g, t, g.ha, g.hb, 0.6)


def kinematicPush(b, h, t):
    b.vx = b.vy = 0
    movers(b, h, t)
    if b.toastFlight:
        return True
    walls(b, h)
    speed = Math.hypot(b.vx, b.vy)
    if speed < 2:
        b.vx = b.vy = 0
        return False
    if speed < 60:
        b.vx *= 60 / speed
        b.vy *= 60 / speed
    b.still = 0
    return True


def los(h, ax, ay, bx, by):
    dx, dy = bx - ax, by - ay
    distance = Math.hypot(dx, dy)
    if distance < 1:
        return True
    nx, ny = -dy / distance * R, dx / distance * R
    count = Math.ceil(distance / 5)
    for offset in [0, 1, -1]:
        pc = Math.floor((ax + nx * offset) / CELL)
        pr = Math.floor((ay + ny * offset) / CELL)
        if not fairC(h, pc, pr):
            return False
        for i in range(1, count + 1):
            t = i / count
            c = Math.floor((ax + dx * t + nx * offset) / CELL)
            r = Math.floor((ay + dy * t + ny * offset) / CELL)
            if c == pc and r == pr:
                continue
            if not fairC(h, c, r):
                return False
            if c != pc and r != pr:
                if not (
                    (canCross(h, pc, pr, c, pr) and canCross(h, c, pr, c, r))
                    or (canCross(h, pc, pr, pc, r) and canCross(h, pc, r, c, r))
                ):
                    return False
            elif not canCross(h, pc, pr, c, r):
                return False
            pc, pr = c, r
    return True


def band(h):
    return min(2, Math.floor(h.idx / 6))


def profile(idx, m):
    stage = Math.floor(idx / 6)
    risk = (m.bad + 1.5) / (m.samples + 6)
    slip = (m.misses + 2) / (m.tests + 6)
    need = clamp((risk - 0.25) * 1.8 + (slip - 1 / 3) * 1.1, -1, 1)
    return dict(
        stage=stage,
        level=stage + 2,
        pace=[0.91, 1.1, 1.29][stage] - 0.085 * need,
        angle=[0.077, 0.025, 0.015][stage] + [0.021, 0.021, 0.01][stage] * need,
        power=[0.095, 0.034, 0.022][stage] + [0.025, 0.025, 0.012][stage] * need,
        guide=Math.floor([88, 38, 24][stage] + [18, 18, 12][stage] * need + 0.5),
        cup=0,
        captureSpeed=[325, 280, 235][stage],
    )


def shotOptions(perks):
    return dict(
        bonus=True, mills=True, capR=CAPR, magnet=bool(perks.magnet), sand=0 if perks.light else 1.6 if perks.heavy else 1
    )


def shotSpeed(power, perks):
    return max(50, power * VMAX) * (1.2 if perks.light else 0.8 if perks.heavy else 1)


def chocolateLimit(perks):
    return 5 if perks.light else 2 if perks.heavy else 3


def shortcutReady(h, strokes):
    return strokes >= (2 if h.par == 5 else 1)


def step(b, h, t, o):
    # 0 rolling/rest, 1 sunk, 2 water, 3 warp, 4 out of bounds, 5 caught by cookie
    if b.air:
        b.airT += DT
        b.x += b.vx * DT
        b.y += b.vy * DT
        if b.toastFlight:
            if b.airT >= b.air:
                b.obx, b.oby = b.x, b.y
                b.x = b.sx = h.tee.x
                b.y = b.sy = h.tee.y
                b.vx = b.vy = b.air = b.airT = b.airH = 0
                b.toastFlight = False
            return 0
        walls(b, h)
        if b.airT >= b.air:
            b.air = b.airT = 0
        return obCheck(b, h)
    if h.jaw and jawOpen(h.jaw,t) < 0.45:
        j = h.jaw
        if inJaw(j,b.x,b.y):
            b.x = b.sx = h.tee.x
            b.y = b.sy = h.tee.y
            b.vx = b.vy = b.still = 0
            return 5
        hitSeg(b,j.x,j.y,j.x,j.y,j.r+R,0.55)
    opening = o.opening
    if opening == None:
        opening = b.sx == h.tee.x and b.sy == h.tee.y
    shot = o.shot or (1 if opening else 2)
    if h.holeWarp and not shortcutReady(h, shot):
        w = h.holeWarp
        hitSeg(b, w.ax, w.ay, w.ax, w.ay, CUPR + R, REST)
    surface = zoneAt(h, b.x, b.y)
    if surface == "water" and not onCandy(h, b.x, b.y, t, o):
        return 2
    k, c, hold = K0, C0, False
    if surface == "sand" and o.sand:
        k, c = 5.2 * o.sand, 26 * o.sand
    elif surface == "chocolate":
        k, c = 3.8, 32
    vx, vy = b.vx, b.vy
    for p in h.boosts:
        if inR(p, b.x, b.y):
            vx += p.dx * 820 * DT
            vy += p.dy * 820 * DT
            hold = True
    speed = Math.hypot(vx, vy)
    if speed > 0:
        f = max(0, speed - (k * speed + c) * DT) / speed
        vx *= f
        vy *= f
    if inRamp(h, b.x, b.y):
        p = h.ramp
        accel = GR * HB / p.len
        vx -= p.dx * accel * DT
        vy -= p.dy * accel * DT
        hold = True
    for z in h.slopes:
        if inR(z, b.x, b.y):
            vx += z.ax * DT
            vy += z.ay * DT
            hold = True
    for s in h.spinners:
        ex, ey = b.x - s.x, b.y - s.y
        if ex * ex + ey * ey < s.r * s.r:
            cf = s.w * s.w * 0.7
            vx += ((-s.w * ey - vx) * 2.2 + ex * cf) * DT
            vy += ((s.w * ex - vy) * 2.2 + ey * cf) * DT
            hold = True
    if h.well and h.well.s < 0:
        w = h.well
        ex, ey = w.x - b.x, w.y - b.y
        d = Math.hypot(ex, ey)
        if d < w.r and d > 0.5:
            accel = w.s * (1 - d / w.r) - 30
            vx += ex / d * accel * DT
            vy += ey / d * accel * DT
            hold = True
    speed = Math.hypot(vx, vy)
    for kick in h.kickers:
        if inR(kick, b.x, b.y) and vx * kick.dx + vy * kick.dy > 120:
            b.air = clamp(speed / 650, 0.2, 0.75)
            b.airT = 0
            b.airH = 6 + speed * 0.045
            break
    if not b.air:
        if o.bonus and h.holeWarp and shortcutReady(h, shot):
            w = h.holeWarp
            ex, ey = w.ax - b.x, w.ay - b.y
            d = Math.hypot(ex, ey)
            if d < CAPR + 1 and speed < CAPV:
                b.x, b.y = w.bx, w.by
                b.vx, b.vy = w.dx * 75, w.dy * 75
                b.still = 0
                b.warp = len(h.pipes)
                return 3
            if d < CUPR and d > 0.01:
                accel = 120 * (1 - d / CUPR)
                vx += ex / d * accel * DT
                vy += ey / d * accel * DT
    if not opening and not b.air:
        dx, dy = h.cup.x - b.x, h.cup.y - b.y
        distance = Math.hypot(dx, dy)
        magnet = o.magnet and distance <= 3 * CUPR and los(h, b.x, b.y, h.cup.x, h.cup.y)
        capture = h.ai.captureSpeed if h.ai and h.ai.captureSpeed else CAPV + [90, 45, 0][band(h)]
        if (magnet and distance <= o.capR) or (distance < o.capR and speed < capture):
            b.x, b.y = h.cup.x, h.cup.y
            b.vx = b.vy = 0
            return 1
        if magnet:
            pull = min(210, distance / DT)
            vx = dx / distance * pull
            vy = dy / distance * pull
    speed = Math.hypot(vx, vy)
    if speed > 720:
        vx *= 720 / speed
        vy *= 720 / speed
    b.vx, b.vy = vx, vy
    b.x += vx * DT
    b.y += vy * DT
    walls(b, h)
    for i in range(len(h.bumpers)):
        bp = h.bumpers[i]
        ex, ey = b.x - bp.x, b.y - bp.y
        radius = R + bp.r
        d2 = ex * ex + ey * ey
        if d2 < radius * radius:
            d = Math.sqrt(d2) or 0.0001
            nx, ny = ex / d, ey / d
            b.x, b.y = bp.x + nx * radius, bp.y + ny * radius
            vn = b.vx * nx + b.vy * ny
            if vn < 0:
                restitution = bp.e or 1.05
                b.vx -= (1 + restitution) * vn * nx
                b.vy -= (1 + restitution) * vn * ny
                if bp.k == "post":
                    b.hit = max(b.hit or 0, -vn)
                else:
                    b.pin = max(b.pin or 0, -vn)
                    b.pinIdx = i
    if o.mills:
        movers(b, h, t)
        if b.toastFlight:
            return 0
    for i in range(len(h.pipes)):
        p = h.pipes[i]
        if (b.x - p.ax) ** 2 + (b.y - p.ay) ** 2 < p.r * p.r:
            speed = max(Math.hypot(b.vx, b.vy) * 0.85, 170)
            b.x = p.bx + p.dx * (p.r + R + 3)
            b.y = p.by + p.dy * (p.r + R + 3)
            b.vx, b.vy = p.dx * speed, p.dy * speed
            b.still = 0
            b.warp = i
            return 3
    if obCheck(b, h):
        return 4
    if b.vx * b.vx + b.vy * b.vy < 81:
        if not hold:
            b.vx = b.vy = 0
        else:
            b.still = (b.still or 0) + DT
            if b.still > 0.5:
                b.vx = b.vy = b.still = 0
    else:
        b.still = 0
    return 0


def planPars(r):
    pars = []
    for stage in range(3):
        valid = False
        while not valid:
            group = [3, 3, 4, 4, 5, 5]
            for i in range(5, 0, -1):
                j = Math.floor(r() * (i + 1))
                group[i], group[j] = group[j], group[i]
            valid = len(pars) == 0 or group[0] != pars[len(pars) - 1]
            for i in range(1, 6):
                if group[i] == group[i - 1]:
                    valid = False
        for item in group:
            pars.append(item)
    return pars


def shuffleCards(cards, r):
    for i in range(len(cards) - 1, 0, -1):
        j = Math.floor(r() * (i + 1))
        cards[i], cards[j] = cards[j], cards[i]


def updateRisk(m, types, failed):
    risk = 1 if failed else 0
    m.samples = m.samples * 0.92 + 1
    m.bad = m.bad * 0.92 + risk
    for name in types:
        m.trouble[name] = m.trouble.get(name, 0) * 0.85 + 0.15 * risk


def updateAim(m, h, x, y, angle, speed):
    m.shots += 1
    if not los(h, x, y, h.cup.x, h.cup.y):
        return
    d = Math.hypot(h.cup.x - x, h.cup.y - y)
    if d < 60:
        return
    deviation = abs(angle - Math.atan2(h.cup.y - y, h.cup.x - x))
    deviation = min(deviation, 6.283 - deviation) * 57.2958
    if deviation > 20:
        return
    ratio = clamp(speed / vForDist(min(d, MAXD)), 0.5, 2.5)
    m.tests = 0.92 * m.tests + 1
    m.misses = 0.92 * m.misses + (1 if deviation > 3.5 or abs(1 - ratio) > 0.19 else 0)
    weight = 1 / (min(m.nl, 80) + 13)
    m.nl += 1
    m.aimErr += (max(0.3, deviation * 1.25) - m.aimErr) * weight
    m.ovr += (ratio - m.ovr) * weight
    m.pwErr += (min(0.6, abs(Math.log(ratio / m.ovr)) * 1.25) - m.pwErr) * weight


def randInt(r, a, b):
    return a + Math.floor(r() * (b - a + 1))


def legMoves(r, pos, lo, hi, minimum, maximum):
    choices = []
    for direction in [-1, 1]:
        room = pos - lo if direction < 0 else hi - pos
        top = min(maximum, room)
        if top >= minimum:
            choices.append([direction, randInt(r, minimum, top)])
    return choices[Math.floor(r() * len(choices))] if len(choices) > 0 else None


def makePath(r, legs, width, long_path):
    low = 0 if width == 2 else 1
    high_x, high_y = COLS - 2, ROWS - 2
    vertical_first = r() < 0.7
    x = randInt(r, low, high_x)
    y = randInt(r, high_y - 4 if vertical_first else low, high_y)
    points = [[x, y]]
    for i in range(legs):
        vertical = (i % 2 == 0) == vertical_first
        if vertical:
            move = legMoves(r, y, low, high_y, 6 if long_path else 4, 9)
            if not move:
                return None
            y += move[0] * move[1]
        else:
            move = legMoves(r, x, low, high_x, 5 if long_path else 3, 8)
            if not move:
                return None
            x += move[0] * move[1]
        points.append([x, y])
    return points


def bfsDist(h):
    distance = []
    for i in range(COLS * ROWS):
        distance.append(999)
    queue = [cellIdx(h.cup.x, h.cup.y)]
    distance[queue[0]] = 0
    i = 0
    while i < len(queue):
        cell = queue[i]
        i += 1
        cx, cy = cell % COLS, Math.floor(cell / COLS)
        for offset in [[1, 0], [-1, 0], [0, 1], [0, -1]]:
            x, y = cx + offset[0], cy + offset[1]
            if canCross(h, cx, cy, x, y):
                target = y * COLS + x
                if distance[target] == 999:
                    distance[target] = distance[cell] + 1
                    queue.append(target)
        for pipe in h.pipes:
            if pipe.cb == cell and distance[pipe.ca] == 999:
                distance[pipe.ca] = distance[cell] + 1
                queue.append(pipe.ca)
    h.dist = distance


def simShot(h, x, y, ang, v0, opt, pts=None):
    b = newBall(x, y, Math.cos(ang) * v0, Math.sin(ang) * v0)
    t = opt.t or 0
    for i in range(2000):
        if opt.checkBear and bearGrab(h, b) >= 0:
            return dict(r="caught", x=b.x, y=b.y)
        result = step(b, h, t, opt)
        t += DT
        if pts != None and i % 7 == 0:
            pts.append(b.x)
            pts.append(b.y)
        if result == 1:
            return dict(r="sink", x=b.x, y=b.y)
        if result == 2:
            return dict(r="water", x=b.x, y=b.y)
        if result == 5:
            return dict(r="caught", x=b.x, y=b.y)
        if result == 4:
            return dict(r="rest", x=b.x, y=b.y, ob=1)
        if not b.air and b.vx == 0 and b.vy == 0:
            break
    return dict(r="rest", x=b.x, y=b.y)


def personalSummary(group, rows):
    count = len(rows)
    shots = power = power2 = offset = returns = finished = strokes = 0
    for row in rows:
        shots += row.shots
        power += row.power
        power2 += row.power2
        offset += row.offset
        returns += row.returns
        if not row.pickup:
            finished += 1
            strokes += row.shots
    mean = power / shots
    return dict(
        group=group,
        holes=count,
        pickups=count - finished,
        meanStrokes=Math.floor(strokes / finished * 100 + 0.5) / 100 if finished else None,
        meanPower=Math.floor(mean + 0.5),
        powerSD=Math.floor(Math.sqrt(max(0, power2 / shots - mean * mean)) + 0.5),
        meanCupDeviation=Math.floor(offset / shots + 0.5),
        returnPct=Math.floor(returns * 100 / shots + 0.5),
    )
