"""Shared game rules and cross-runtime regression checks."""
import json
import random
import shutil
import sys
import subprocess
import unittest
from pathlib import Path

sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
from src import physics as game

TESTS = Path(__file__).resolve().parent


class PhysicsTest(unittest.TestCase):
    def test_cookie_jaw(self):
        from src.picnic import DATA
        h=game.load_hole(DATA['holes'][8])
        j=h.jaw
        opts=game.state(dict(game.shotOptions(game.State()),opening=False))
        self.assertGreaterEqual(game.Math.hypot(j.x-h.tee.x,j.y-h.tee.y)-j.r, game.MAXD/2)
        self.assertEqual(game.zoneAt(h,j.x,j.y),'sand')
        self.assertIsNone(game.zoneAt(h,j.x+j.r+1,j.y))
        b=game.newBall(j.x,j.y,150,0)
        self.assertEqual(game.step(b,h,0,opts),0)
        self.assertAlmostEqual(b.vx,150-(5.2*150+26)*game.DT)
        closing=0.97*j.P-j.ph
        for speed in (0,180):
            b=game.newBall(j.x,j.y,speed,0)
            self.assertFalse(game.jawCaught(h,b,0))
            self.assertTrue(game.jawCaught(h,b,closing))
            self.assertEqual(game.step(b,h,closing,opts),5)
            self.assertEqual((b.x,b.y,b.vx,b.vy),(h.tee.x,h.tee.y,0,0))
        for t in (0,closing):
            self.assertAlmostEqual(game.jawOpen(j,t),game.jawOpen(j,t+j.P))
        outside=game.newBall(j.x+j.r+1,j.y,-100,0)
        self.assertEqual(game.step(outside,h,closing,opts),0)
        self.assertGreater(outside.vx,0)
        flying=game.newBall(j.x,j.y,30,0)
        flying.air=1
        flying.airT=0
        self.assertFalse(game.jawCaught(h,flying,closing))
        self.assertEqual(game.step(flying,h,closing,opts),0)

    def test_shortcut_minimum_shots(self):
        from src.picnic import DATA
        h=game.load_hole(DATA['holes'][5])
        w=h.holeWarp
        for par in (3,4,5):
            h.par=par
            for shot in (0,1,2,3):
                allowed=shot >= (2 if par==5 else 1)
                with self.subTest(par=par,shot=shot):
                    self.assertEqual(game.shortcutReady(h,shot),allowed)
                    if shot:
                        b=game.newBall(w.ax+1,w.ay,-10,0)
                        opts=game.state(dict(game.shotOptions(game.State()),opening=shot==1,shot=shot))
                        self.assertEqual(game.step(b,h,0,opts),3 if allowed else 0)

    def test_milk_candy_cycle(self):
        from src.picnic import DATA
        opts=game.State(mills=True)
        for idx in (2,12):
            h=game.load_hole(DATA['holes'][idx])
            self.assertEqual(len(h.candies),6)
            for c in h.candies:
                c.fixed = c.col == 1
                for cycle in (2,3):
                    for phase,visible in ((0.2,False),(0.7,True)):
                        t=(cycle+phase)*c.P-c.ph
                        self.assertEqual(game.candyUp(c,t),int(visible))
                        self.assertEqual(game.onCandy(h,c.x,c.y,t,opts),visible)

    def test_fast_cup_crossing(self):
        from src.picnic import DATA
        for data in DATA['holes']:
            h=game.load_hole(data)
            for opening in (True, False):
                opts=game.state(dict(game.shotOptions(game.State()),opening=opening))
                for direction in (-1,1):
                    b=game.State(x=h.cup.x-16*direction,y=h.cup.y,vx=500*direction,vy=0)
                    with self.subTest(hole=h.idx, opening=opening, direction=direction):
                        for i in range(10):
                            self.assertEqual(game.step(b,h,i*game.DT,opts),0)
                            self.assertGreater(b.vx*direction,0)
                        self.assertGreater((b.x-h.cup.x)*direction,game.CAPR)

    def test_toast_return(self):
        h=game.state(dict(tee=dict(x=0,y=10),mills=[],worms=[],cookies=[],gates=[],
                          toasters=[dict(x=80,y=80,ux=1,uy=0,slots=[-8,8],half=30,P=4,ph=0)]))
        h.grid=[0]*(game.COLS*game.ROWS)
        for row in range(1,4):
            h.grid[row*game.COLS+2]=1
        for speed in (0,120):
            b=game.State(x=88,y=85,vx=speed,vy=0)
            if speed:
                game.movers(b,h,2)
            else:
                self.assertTrue(game.kinematicPush(b,h,2))
            self.assertTrue(b.toastFlight)
            for i in range(200):
                game.step(b,h,2+i*game.DT,game.State())
                if not b.air:
                    break
            self.assertFalse(game.fairC(h,int(b.obx//game.CELL),int(b.oby//game.CELL)))
            self.assertGreater(b.oby, 4*game.CELL)
            self.assertEqual((b.x,b.y,b.vx,b.vy),(0,10,0,0))

    def test_perks_and_round(self):
        rng = random.Random(8519)
        for _ in range(100):
            pars = game.planPars(rng.random)
            self.assertFalse(any(a==b for a,b in zip(pars,pars[1:])))
            for i in (0,6,12):
                self.assertEqual(sorted(pars[i:i+6]),[3,3,4,4,5,5])
        light=game.State(light=True)
        self.assertEqual(game.chocolateLimit(light),5)
        self.assertEqual(game.shotOptions(light)['sand'],0)
        self.assertEqual(game.shotSpeed(1,light),792)
        self.assertEqual(game.shotSpeed(1,game.State(heavy=True)),528)
        deck=['magnet','heavy','aim','light']
        game.shuffleCards(deck,rng.random)
        self.assertEqual(sorted(deck),['aim','heavy','light','magnet'])
        self.assertEqual(game.chocolateLimit(game.State(heavy=True)),2)
        self.assertEqual(game.chocolateLimit(game.State(aim=True)),3)
        self.assertFalse(game.shotOptions(game.State(aim=True))['magnet'])

    @unittest.skipUnless(shutil.which('node'),'Optional browser engine comparison requires Node')
    def test_browser_agrees(self):
        from src.picnic import DATA
        expected=json.loads(subprocess.check_output(
            [sys.executable,'-B',str(TESTS/'run_checks.py'),'shot_samples']))
        holes=DATA['holes']
        opts=game.state(dict(game.shotOptions(game.State()),opening=True))
        for data in holes:
            h=game.load_hole(data)
            for vx in [-190,0,190]:
                b=game.State(x=h.tee.x,y=h.tee.y,sx=h.tee.x,sy=h.tee.y,vx=vx,vy=-420)
                for i in range(180):
                    result=game.step(b,h,i*game.DT,opts)
                    if result:
                        break
                with self.subTest(hole=h.idx+1,vx=vx):
                    for actual,want in zip([i,result,b.x,b.y,b.vx,b.vy],expected.pop(0)):
                        self.assertAlmostEqual(actual,want,places=5)


if __name__=='__main__':
    unittest.main()
