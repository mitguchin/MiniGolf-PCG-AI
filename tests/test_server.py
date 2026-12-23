import http.client
import json
import sys
import tempfile
import threading
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
import server
from golf_store import Store


class ServerTest(unittest.TestCase):
    def test_game(self):
        with tempfile.TemporaryDirectory() as tmp:
            db=Store(Path(tmp))
            with server.make_server(db,'test',port=0) as srv:
                worker=threading.Thread(target=srv.serve_forever,daemon=True)
                worker.start()
                cookie=''
                def request(url,data=None,status=200):
                    nonlocal cookie
                    conn=http.client.HTTPConnection(srv.host,timeout=30)
                    headers={'Cookie':cookie,'Origin':srv.origin,'Content-Type':'application/json'}
                    conn.request('GET' if data is None else 'POST',url,
                        None if data is None else json.dumps(data),headers)
                    res=conn.getresponse()
                    body=res.read()
                    self.assertEqual(res.status,status,url)
                    if res.getheader('Set-Cookie'):
                        cookie=res.getheader('Set-Cookie').split(';')[0]
                    conn.close()
                    if body and res.getheader('Content-Type')=='application/json':
                        return json.loads(body)
                    return body
                try:
                    self.assertIn(b'<!doctype html',request('/').lower())
                    self.assertIsNone(request('/session'))
                    login=dict(name='golfer',password='test-password-123')
                    uid=request('/signup',login)['id']
                    player=dict(player=uid)
                    event=dict(**player,id='a'*32,round='b'*32,seed=42,hole=1,mode='tour',
                        par=3,pickup=False,mechanic='gate',shots=[[0,48,5],[358,44,8,1]],
                        share=True,ai=dict(level=2,pace=1,angle=.07,power=.1,guide=88,cup=0,captureSpeed=325))
                    from src.picnic import DATA
                    import io,openpyxl
                    course=dict(**player,round=event['round'],seed=42,mode='tour',source='tour',holes=DATA['holes'])
                    request('/course',course,204)
                    request('/course',course,204)
                    request('/course',dict(course,holes=[]),400)
                    event['perk']='aim'
                    request('/progress',dict(event,shots=event['shots'][:1]),204)
                    self.assertEqual(request('/session')['holes'],[])
                    def workbook():
                        return openpyxl.load_workbook(io.BytesIO(request('/report',player)),read_only=True)
                    w=workbook()
                    self.assertEqual(w['Courses'].max_row,19)
                    self.assertEqual(w['In progress'].max_row,2)
                    w.close()
                    request('/record',event,204)
                    request('/progress',event,204)
                    self.assertEqual(request('/session')['holes'][0]['perk'],'aim')
                    w=workbook()
                    self.assertEqual(w['Hole scores']['M2'].value,'Path Guide')
                    self.assertEqual(w['Shots']['I2'].value,'Path Guide')
                    self.assertEqual(w['In progress'].max_row,1)
                    self.assertEqual(w['Perk stats']['C2'].value,1)
                    w.close()
                    request('/record',event,204)
                    self.assertEqual(len(request('/session')['holes']),1)
                    self.assertEqual(db.summary(uid)['3']['holes'],0)
                    self.assertEqual(db.summary('other')['3']['holes'],1)
                    request('/record',dict(event,player='bad'),401)
                    request('/record',dict(event,shots=[]),400)
                    rnd=dict(**player,round='c'*32,seed=4,pars=[3,4,5]*6,personal=[])
                    rnd['personal']=[dict(group='perk_aim',holes=1,pickups=0,meanStrokes=2,
                        meanPower=46,powerSD=2,meanCupDeviation=7,returnPct=50)]
                    with patch.object(server,'design',return_value=dict(plans=None,usage=dict(
                        input_tokens=10,output_tokens=2,total_tokens=12),model='test')):
                        request('/round',rnd)
                    self.assertEqual(len(request('/session')['reports']),1)
                    self.assertTrue(request('/report',player).startswith(b'PK'))
                    for key,collect in [('d',True),('e',False)]:
                        rid=key*32
                        request('/consent',dict(player,round=rid,collect=collect),204)
                        play=dict(event,mode='random',round=rid,id=rid)
                        request('/progress',play,204)
                        request('/record',play,204)
                    self.assertEqual([h['id'] for h in request('/session')['holes']],['d'*32,event['id']])
                    w=workbook()
                    self.assertEqual(w['Consent']['B3'].value,'Opted out')
                    self.assertEqual(w['Hole scores'].max_row,3)
                    w.close()
                    request('/reset',player,204)
                    self.assertFalse(request('/session')['holes'])
                    request('/logout',player,204)
                    self.assertIsNone(request('/session'))
                    self.assertEqual(request('/login',login)['id'],uid)
                finally:
                    srv.shutdown()
                    worker.join()
                    db.db.close()


if __name__=='__main__':
    unittest.main()
