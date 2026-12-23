"""Snack World Python server. Run with py -3 server.py --open."""
import argparse
import hashlib
import ipaddress
import json
import os
import secrets
import socket
import ssl
import subprocess
import threading
import webbrowser
from http.cookies import SimpleCookie
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.error import HTTPError
from urllib.parse import quote
from urllib.request import Request, urlopen
from golf_store import ROOT, Store, Rejected, check, bounded, valid_id, stamp, hole_event, course_event

GIMMICKS='bumper cookie gate mill jump spinner pipe holewarp'.split()
GROUPS=['perk_heavy','perk_light','perk_aim','perk_magnet','perk_none']+GIMMICKS+'par3 par4 par5 plain honey toaster candy pipemaze post sand water boost bear worm balloon ramp ob slope funnel crown island'.split()
MODEL=os.getenv('OPENAI_MODEL','gpt-4.1-mini')
INSTRUCTIONS='Design all 18 mini golf holes in pars order. Vary mechanics and increase difficulty every six holes. Prioritize personal stats by par and mechanic over community when available. Use narrower and longer paths where mastered; use wider, shorter paths for frequent pickups, above-par scores or inconsistent power. Reintroduce difficult mechanics on forgiving layouts. Angle deviation includes deliberate banks, not necessarily errors. Use community stats by par. strokes histogram is indexed by stroke count, excluding pickups. Shot angle bins start at right (clockwise), power bins at zero percent. Cup deviation is absolute angle to cup, including intentional banks. Frequent pickups, above-par averages or dispersed angles favor wide lanes (3) and two straight legs. Low scores favor narrower lanes and 3 legs. For low power avoid jumps. Weight small samples lightly. Without data use par and stage. Legs join at right angles. perk_heavy, perk_light, perk_aim, perk_magnet and perk_none summarize results with heavy ball, light ball, trajectory guide, cup magnet and no item. Account for item assistance and sample size. Do not assume the next item or treat aided shots as unaided skill.'


def validate_round(d):
    check(valid_id(d.get('round')) and bounded(d.get('seed'),2147483647))
    pars=d.get('pars')
    check(isinstance(pars,list) and len(pars)==18 and all(pars.count(i)==6 for i in (3,4,5)))
    rows=d.get('personal',[])
    check(isinstance(rows,list) and len(rows)<=len(GROUPS))
    for r in rows:
        check(isinstance(r,dict) and len(r)==8 and r.get('group') in GROUPS)
        check(bounded(r.get('holes'),90) and r['holes'] and bounded(r.get('pickups'),r['holes']))
        check('meanStrokes' in r)
        mean=r['meanStrokes']
        check(mean is None or type(mean) in (int,float) and 1<=mean<=10)
        for key,limit in [('meanPower',100),('powerSD',100),('meanCupDeviation',180),('returnPct',100)]:
            check(bounded(r.get(key),limit))


def design(data,key):
    names=['hole'+str(i) for i in range(1,19)]
    size={'type':'integer','enum':[2,3]}
    plan=dict(type='object',additionalProperties=False,required=['legs','width','gimmick'],
        properties=dict(legs=size,width=size,gimmick=dict(type='string',enum=GIMMICKS)))
    schema=dict(type='object',properties=dict.fromkeys(names,plan),required=names,additionalProperties=False)
    body=dict(model=MODEL,store=False,max_output_tokens=2000,instructions=INSTRUCTIONS,
              input=json.dumps(data),text=dict(format=dict(type='json_schema',name='routes',strict=True,schema=schema)))
    req=Request('https://api.openai.com/v1/responses',json.dumps(body).encode(),
        {'Authorization':'Bearer '+key,'Content-Type':'application/json'})
    with urlopen(req,timeout=60) as response:
        result=json.load(response)
    usage={k:result['usage'][k] for k in ('input_tokens','output_tokens','total_tokens')}
    model=result.get('model',MODEL)
    try:
        with (ROOT/'token-usage.jsonl').open('a',encoding='utf8') as log:
            print(json.dumps(dict(time=stamp(),model=model,**usage)),file=log)
    except OSError:
        print('Token log unavailable')
    plans=None
    try:
        text=next(c['text'] for o in result['output'] if o['type']=='message'
                  for c in o['content'] if c['type']=='output_text')
        output=json.loads(text)
        candidates=[output[n] for n in names]
        if all(p['legs'] in (2,3) and p['width'] in (2,3) and p['gimmick'] in GIMMICKS for p in candidates):
            plans=candidates
    except (KeyError,TypeError,ValueError,StopIteration):
        pass
    return dict(plans=plans,usage=usage,model=model)


class Handler(BaseHTTPRequestHandler):
    def log_request(self,*args):
        pass  # Never log invitation URLs.

    def reply(self,status,data=b'',mime='application/json',headers=None):
        if not isinstance(data,bytes):
            data=json.dumps(data,allow_nan=False).encode()
        self.send_response(status)
        self.send_header('Content-Type',mime)
        self.send_header('Cache-Control','no-store')
        self.send_header('X-Frame-Options','DENY')
        self.send_header('Referrer-Policy','no-referrer')
        if status!=204:
            self.send_header('Content-Length',str(len(data)))
        for k,v in (headers or {}).items():
            self.send_header(k,v)
        self.end_headers()
        if data:
            self.wfile.write(data)

    def cookie(self,sid):
        value=f'golfSession={sid}; Path=/; HttpOnly; SameSite=Strict; Max-Age={86400 if sid else 0}'
        return {'Set-Cookie':value+('; Secure' if self.server.invite else '')}

    def dispatch(self):
        srv=self.server
        db=srv.store
        check(self.headers.get('Host')==srv.host,403)
        cookies=SimpleCookie(self.headers.get('Cookie',''))
        if srv.invite:
            if self.command=='GET' and self.path=='/join/'+srv.invite:
                return self.reply(303,headers={'Location':'/','Set-Cookie':
                    'golf='+srv.invite+'; Secure; HttpOnly; SameSite=Strict; Path=/'})
            check('golf' in cookies and cookies['golf'].value==srv.invite,403)
        sid=cookies['golfSession'].value if 'golfSession' in cookies else ''
        user=db.current(sid)
        if self.command=='GET':
            if self.path=='/':
                return self.reply(200,(ROOT/'index.html').read_bytes(),'text/html; charset=utf-8')
            check(self.path=='/session',404)
            return self.reply(200,db.profile(user) if user else None)
        check(self.path in ('/signup','/login','/logout','/reset','/consent','/record','/report','/round','/course','/progress'),404)
        check(self.headers.get('Origin')==srv.origin and self.headers.get('Content-Type')=='application/json',403)
        length=int(self.headers.get('Content-Length','0'))
        check(0<length<=(524288 if self.path=='/course' else 16384),413)
        d=json.loads(self.rfile.read(length))
        check(isinstance(d,dict))
        if self.path in ('/signup','/login'):
            sid,user=db.auth(d,self.path=='/signup',self.client_address[0],sid)
            return self.reply(200,db.profile(user),headers=self.cookie(sid))
        check(user and d.get('player')==user['id'],401)
        if self.path=='/logout':
            with db.lock:
                db.sessions.pop(sid,None)
            return self.reply(204,headers=self.cookie(''))
        if self.path=='/reset':
            db.append(user,'reset',{})
            return self.reply(204)
        if self.path=='/report':
            name,body=db.report(user)
            return self.reply(200,body,'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
                {'Content-Disposition':"attachment; filename=golf.xlsx; filename*=UTF-8''"+quote(name)})
        if self.path=='/course':
            db.append(user,'course',course_event(d))
            return self.reply(204)
        if self.path=='/consent':
            check(valid_id(d.get('round')) and isinstance(d.get('collect'),bool))
            db.append(user,'consent',dict(id=d['round'],round=d['round'],collect=d['collect']))
            return self.reply(204)
        if self.path=='/progress':
            db.append(user,'progress',hole_event(d))
            return self.reply(204)
        if self.path=='/record':
            event=hole_event(d)
            db.append(user,'hole',event,d.get('share') is True)
            return self.reply(204)
        validate_round(d)
        check(srv.key,503)
        check(srv.busy.acquire(False),429)
        try:
            community=db.summary(user['id'])
            personal=d.get('personal',[])
            result=design(dict(pars=d['pars'],personal=personal,community=community),srv.key)
            db.append(user,'tokens',dict(round=d['round'],seed=d['seed'],usage=result['usage'],
                model=result['model'],ok=bool(result['plans']),personal=personal,community=community))
            return self.reply(200,dict(result,community=community))
        finally:
            srv.busy.release()

    def do_GET(self):
        try:
            self.dispatch()
        except Rejected as e:
            self.reply(e.status)
        except HTTPError as e:
            self.reply(e.code)
        except (ValueError,UnicodeError):
            self.reply(400)
        except ConnectionError:
            pass
        except Exception as e:
            print('Request failed',type(e).__name__)
            self.reply(502)

    do_POST=do_GET


def make_server(store,key='',address='127.0.0.1',port=8765):
    shared=address!='127.0.0.1'
    srv=ThreadingHTTPServer((address,port),Handler)
    srv.store=store
    srv.busy=threading.Lock()
    srv.key=key
    srv.host=f'{address}:{srv.server_port}'
    srv.origin=('https://' if shared else 'http://')+srv.host
    srv.invite=secrets.token_hex(20) if shared else ''
    if shared:
        cert=store.out.parent/(address+'.crt')
        priv=cert.with_suffix('.key')
        if not cert.exists() or not priv.exists():
            subprocess.run(['openssl','req','-x509','-newkey','rsa:2048','-nodes','-days','365',
                '-subj','/CN='+address,'-addext','subjectAltName=IP:'+address,
                '-keyout',str(priv),'-out',str(cert)],check=True)
        fingerprint=hashlib.sha256(ssl.PEM_cert_to_DER_cert(cert.read_text('ascii'))).hexdigest()
        print('LAN certificate SHA-256',fingerprint.upper())
        ctx=ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
        ctx.load_cert_chain(cert,priv)
        srv.socket=ctx.wrap_socket(srv.socket,server_side=True)
    return srv


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--open',action='store_true')
    parser.add_argument('--lan',action='store_true')
    args=parser.parse_args()
    address='127.0.0.1'
    if args.lan:
        networks=[ipaddress.ip_network(n) for n in ('10.0.0.0/8','172.16.0.0/12','192.168.0.0/16')]
        ips=[ip for ip in socket.gethostbyname_ex(socket.gethostname())[2]
             if any(ipaddress.ip_address(ip) in n for n in networks)]
        address=os.getenv('GOLF_HOST') or next(iter(ips),None)
        if address not in ips:
            parser.error('Set GOLF_HOST to a local private IPv4 address')
    key=os.environ.pop('OPENAI_API_KEY','')
    with make_server(Store(),key,address) as srv:
        srv.store.start_exports()
        url=srv.origin+('/join/'+srv.invite if args.lan else '')
        print(url,'Ctrl+C to stop')
        if args.open:
            webbrowser.open(url)
        try:
            srv.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__=='__main__':
    main()
