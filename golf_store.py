"""Storage compatible with Snack World's SQLite and community files."""
import hashlib
import hmac
import json
import math
import os
import re
import secrets
import sqlite3
import subprocess
import sys
import threading
import time
import unicodedata
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FIELDS = 'level pace angle power guide cup captureSpeed'.split()


class Rejected(Exception):
    def __init__(self, status):
        self.status = status


def check(condition, status=400):
    if not condition:
        raise Rejected(status)


def bounded(value, upper):
    return type(value) is int and 0 <= value <= upper


def valid_id(value):
    return isinstance(value, str) and re.fullmatch('[a-f0-9]{32}', value)


def stamp():
    return datetime.now(timezone.utc).isoformat(timespec='milliseconds').replace('+00:00', 'Z')


def hole_event(d):
    check(valid_id(d.get('id')) and valid_id(d.get('round')))
    check(bounded(d.get('seed'), 2147483647) and bounded(d.get('hole'), 18) and d['hole'])
    check(d.get('par') in (3,4,5) and d.get('mode') in ('practice','random','tour'))
    check(type(d.get('pickup')) is bool and isinstance(d.get('mechanic'), str)
          and re.fullmatch('[a-z]{1,20}', d['mechanic']))
    shots = d.get('shots')
    check(isinstance(shots,list) and 1 <= len(shots) <= 10)
    for shot in shots:
        check(isinstance(shot,list) and len(shot) in (3,4)
              and all(bounded(v,m) for v,m in zip(shot,(359,100,180,1))))
    ai = d.get('ai')
    check(isinstance(ai,dict) and all(type(ai.get(k)) in (float,int) and abs(ai[k]) < 2000 for k in FIELDS))
    event = {k:d[k] for k in 'id round seed hole par mode pickup mechanic shots'.split()}
    perk=d.get('perk','unknown')
    check(perk in ('unknown','none','heavy','light','aim','magnet'))
    event['perk']=perk
    event['ai'] = {k:ai[k] for k in FIELDS}
    return event


def course_event(d):
    check(valid_id(d.get('round')) and bounded(d.get('seed'),2147483647))
    check(d.get('mode') in ('tour','random') and d.get('source') in ('tour','ai','local'))
    holes=d.get('holes')
    check(isinstance(holes,list) and len(holes)==18)
    for h in holes:
        check(isinstance(h,dict) and h.get('par') in (3,4,5))
        check(isinstance(h.get('grid'),str) and re.fullmatch('[01]{240}',h['grid']))
        check(isinstance(h.get('lv'),str) and re.fullmatch('[012]{240}',h['lv']))
        for k in ('L','w'):
            check(bounded(h.get(k),50))
        for k in ('sig','types'):
            values=h.get(k,[])
            check(isinstance(values,list) and len(values)<=64 and all(
                isinstance(v,str) and re.fullmatch('[a-zA-Z0-9_-]{1,32}',v) for v in values))
    return dict(id=d['round'],round=d['round'],seed=d['seed'],mode=d['mode'],source=d['source'],holes=holes)


def empty():
    return dict(holes=0, pickups=0, strokes=[0]*11, angle30deg=[0]*12, power10pct=[0]*10,
                cupDeviation15deg=[0]*12, shots=0, powerSum=0)


class Store:
    def __init__(self, root=ROOT):
        self.out = root/'private'/'reports'
        self.out.mkdir(parents=True, exist_ok=True, mode=0o700)
        self.shared = root/'community-data.json'
        self.lock = threading.RLock()
        self.sessions = {}
        self.limits = {}
        self.export_lock = threading.Lock()
        self.worker = None
        self.wake = threading.Event()
        self.db = sqlite3.connect(self.out.parent/'golf.sqlite', check_same_thread=False)
        self.db.row_factory = sqlite3.Row
        self.db.executescript("""
        CREATE TABLE IF NOT EXISTS users(id TEXT PRIMARY KEY,name TEXT UNIQUE,salt TEXT,hash TEXT);
        CREATE TABLE IF NOT EXISTS events(seq INTEGER PRIMARY KEY,uid TEXT,kind TEXT,eid TEXT,
            stamp TEXT,payload TEXT,UNIQUE(uid,kind,eid));
        CREATE TABLE IF NOT EXISTS pending_reports(uid TEXT PRIMARY KEY, revision INTEGER NOT NULL);
        CREATE INDEX IF NOT EXISTS timeline ON events(uid,seq);
        """)

    def auth(self, d, signup, ip, old_sid):
        check(isinstance(d.get('name'),str) and isinstance(d.get('password'),str))
        name = unicodedata.normalize('NFC',d['name'].strip()).lower()
        check(re.fullmatch('[a-z0-9\uac00-\ud7a3_-]{3,24}',name) and 10 <= len(d['password']) <= 128)
        now = time.monotonic()
        with self.lock:
            self.limits = {k:v for k,v in self.limits.items() if v[0]>now}
            rate = self.limits.setdefault(ip,[now+60,0])
            rate[1] += 1
            check(rate[1]<=12,429)
            row = self.db.execute('SELECT * FROM users WHERE name=?',(name,)).fetchone()
        salt = row['salt'] if row else secrets.token_hex(16)
        digest = hashlib.scrypt(d['password'].encode(), salt=salt.encode(), n=32768, r=8,
                                p=3, maxmem=64*1024**2, dklen=64).hex()
        with self.lock:
            if signup:
                uid = secrets.token_hex(16)
                with self.db:
                    check(self.db.execute('INSERT OR IGNORE INTO users VALUES(?,?,?,?)',
                                          (uid,name,salt,digest)).rowcount,409)
            else:
                check(row and hmac.compare_digest(digest,row['hash']),401)
                uid = row['id']
            user = dict(id=uid,name=name)
            sid = secrets.token_hex(32)
            self.sessions = {k:v for k,v in self.sessions.items() if v[0]>now and k!=old_sid}
            self.sessions[sid] = (now+86400,user)
            if signup:
                with self.db:
                    self._dirty(uid)
                self.wake.set()
            return sid,user

    def current(self, sid):
        with self.lock:
            until,user = self.sessions.get(sid,(0,None))
            return user if until>time.monotonic() else None

    def events(self,user,profile=False):
        sql='SELECT * FROM events WHERE uid=?'
        if profile:
            sql+=" AND kind IN ('hole','tokens','reset')"
        for row in self.db.execute(sql+' ORDER BY seq',(user['id'],)):
            yield dict(json.loads(row['payload']),kind=row['kind'],time=row['stamp'])

    def profile(self,user):
        holes,reports = [],[]
        with self.lock:
            for e in self.events(user,profile=True):
                if e['kind']=='reset':
                    holes.clear()
                    for report in reports:
                        report['personal']=[]
                elif e['kind']=='hole' and e['mode']!='practice':
                    holes.append(e)
                elif e['kind']=='tokens':
                    reports.append(e)
                    reports=reports[-50:]
        return dict(user,holes=holes[-90:][::-1],reports=reports[::-1])

    def _dirty(self,uid):
        self.db.execute('INSERT INTO pending_reports VALUES(?,1) ON CONFLICT(uid) DO UPDATE SET revision=revision+1',(uid,))

    def append(self,user,kind,event,share=False):
        uid=user['id']
        eid=event.get('id',secrets.token_hex(16))
        with self.lock:
            with self.db:
                if kind in ('progress','hole'):
                    choice=self.db.execute("SELECT payload FROM events WHERE uid=? AND kind='consent' AND eid=?",
                                           (uid,event['round'])).fetchone()
                    if choice and not json.loads(choice[0])['collect']:
                        return
                    if event['mode']=='random' and not choice:
                        return
                if kind=='progress':
                    # An old queued shot cannot overwrite a finished hole or a later shot.
                    if self.db.execute("SELECT 1 FROM events WHERE uid=? AND kind='hole' AND eid=?",(uid,eid)).fetchone():
                        return
                    inserted=self.db.execute('''INSERT INTO events(uid,kind,eid,stamp,payload)
                      VALUES(?,?,?,?,?) ON CONFLICT(uid,kind,eid) DO UPDATE SET
                      stamp=excluded.stamp,payload=excluded.payload
                      WHERE json_array_length(excluded.payload,'$.shots')>json_array_length(events.payload,'$.shots')''',
                      (uid,kind,eid,stamp(),json.dumps(event))).rowcount
                else:
                    inserted=self.db.execute('INSERT OR IGNORE INTO events(uid,kind,eid,stamp,payload) VALUES(?,?,?,?,?)',
                        (uid,kind,eid,stamp(),json.dumps(event))).rowcount
                if kind=='hole':
                    self.db.execute("DELETE FROM events WHERE uid=? AND kind='progress' AND eid=?",(uid,eid))
                if inserted:
                    self._dirty(uid)
            if inserted and share and kind=='hole' and event['mode']!='practice':
                self.record(uid,event)
        if inserted:
            self.wake.set()
            if self.worker is None:
                self.auto_export(user)

    def start_exports(self):
        def work():
            while True:
                self.wake.wait(10)
                self.wake.clear()
                with self.lock:
                    jobs=[dict(r) for r in self.db.execute(
                        'SELECT id,name FROM users JOIN pending_reports ON id=uid')]
                for user in jobs:
                    self.auto_export(user)
        self.worker=threading.Thread(target=work,daemon=True)
        self.worker.start()
        self.wake.set()

    def auto_export(self,user):
        try:
            self.report(user)
        except (OSError,subprocess.SubprocessError):
            print('Workbook update pending. Retrying when available.',file=sys.stderr)

    def report(self,user):
        with self.export_lock:
            with self.lock:
                row=self.db.execute('SELECT revision FROM pending_reports WHERE uid=?',(user['id'],)).fetchone()
                data=dict(name=user['name'],events=list(self.events(user)))
            path=self.out/('golf_'+user['name']+'.xlsx')
            result=subprocess.run([sys.executable,str(ROOT/'golf_report.py'),str(path)],
                input=json.dumps(data).encode(),stdout=subprocess.PIPE,check=True,timeout=90)
            if result.stdout.strip()==b'latest':
                path=path.with_suffix('.latest.xlsx')
            elif row and result.stdout.strip()==b'ok':
                with self.lock,self.db:
                    self.db.execute('DELETE FROM pending_reports WHERE uid=? AND revision=?',(user['id'],row[0]))
            return path.name,path.read_bytes()

    def community(self):
        return json.loads(self.shared.read_text('utf8')) if self.shared.exists() else {}

    def record(self,uid,event):
        shots=event['shots']
        if len(shots)<2 or (event['pickup'] and len(shots)!=10):
            return
        users=self.community()
        user=users.setdefault(uid,{'recent':[]})
        if event['id'] in user['recent']:
            return
        user['recent']=[event['id']]+user['recent'][:63]
        row=user.setdefault(str(event['par']),empty())
        row['holes']+=1
        if event['pickup']:
            row['pickups']+=1
        else:
            row['strokes'][len(shots)]+=1
        for angle,power,offset,*rest in shots:
            row['angle30deg'][angle//30]+=1
            row['power10pct'][min(9,power//10)]+=1
            row['cupDeviation15deg'][min(11,offset//15)]+=1
            row['shots']+=1
            row['powerSum']+=power
        tmp=self.shared.with_suffix('.json.tmp')
        tmp.write_text(json.dumps(users),'utf8')
        os.replace(tmp,self.shared)

    def summary(self,uid):
        with self.lock:
            users=self.community()
        result={}
        for par in '345':
            row=empty()
            players=0
            for key,user in users.items():
                if uid==key or par not in user:
                    continue
                players+=1
                for k,v in row.items():
                    other=user[par][k]
                    row[k]=[a+b for a,b in zip(v,other)] if isinstance(v,list) else v+other
            finished=row['holes']-row['pickups']
            strokes=sum(i*n for i,n in enumerate(row['strokes']))
            result[par]=dict(row,players=players,finished=finished,
                meanStrokes=round(strokes/finished,2) if finished else None,
                meanPower=math.floor(row['powerSum']/row['shots']+.5) if row['shots'] else None)
        return result
