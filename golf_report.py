"""Build a private workbook from the account's server-side event log."""
import sys, json, os, math
from datetime import datetime, timezone, timedelta
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

data = json.loads(sys.stdin.buffer.read())
target = Path(sys.argv[1])
wb = Workbook()
wb.remove(wb.active)
kst = timezone(timedelta(hours=9))
def sheet(title, headers, widths):
    ws = wb.create_sheet(title)
    ws.append(headers.split('|'))
    ws.freeze_panes = 'B2'
    ws.sheet_view.showGridLines = False
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.sheet_properties.tabColor = '12756E'
    ws.row_dimensions[1].height = 27
    for i, width in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(i)].width = max(width, len(ws.cell(1, i).value) + 4)
    return ws

summary = sheet('Account summary', 'Metric|Value|Notes', [28,28,52])
rounds = sheet('Rounds', 'First entry (KST)|Mode|Seed|Holes played|Total strokes|Course par|To par|Pickup|Status|Round ID', [24,14,12,12,12,12,12,12,14,38])
holes = sheet('Hole scores', 'Time (KST)|Mode|Seed| Hole|Par|Strokes|To par|Result|Main obstacle|Avg power (%)|Resets|Round ID|Perk', [24,14,12,9,9,10,12,12,18,17,14,38,20])
shots = sheet('Shots', 'Time (KST)| Hole|Shot no.|Angle (°)|Power (%)|Cup angle error (°)|Hazard reset|Round ID|Perk', [24,10,12,13,14,22,18,38,20])
adjust = sheet('Difficulty', 'Time (KST)| Hole|Par|Stage|Base pace (%)|Pace (%)|Change (pp)|Aim assist (°)|Power assist (%)|Guide length|Extra cup radius|Capture speed|Main obstacle|Round ID', [24,10,10,10,17,17,15,17,17,16,17,15,18,38])
tokens = sheet('AI usage', 'Time (KST)|Model|Input|Output|Total|Running total|Plan status|Seed|Round ID', [24,28,14,14,14,16,18,12,38])
maps = sheet('Courses','Created (KST)|Source|Seed| Hole|Par|Legs|Width|Main obstacle|Features|Round ID',[24,16,12,9,9,12,8,22,55,38])
perks = sheet('Perk stats','Perk|Par|Holes played|Holes finished|Pickup|Avg strokes (finished)|Shots|Resets|Reset rate (%)',[19,10,14,14,10,20,12,14,15])
progress = sheet('In progress','Last shot (KST)|Mode|Seed| Hole|Par|Strokes so far|Perk|Main obstacle|Round ID',[24,14,12,9,9,14,20,18,38])
labels={'light':'Light Ball','heavy':'Heavy Ball','aim':'Path Guide','magnet':'Cup Magnet','none':'None','unknown':'Unknown'}
item_stats={}
consents = sheet('Consent','Choice time (KST)|Collect data this round|Round ID',[24,32,38])
runs = {}
counts = [0,0,0]
stats = {p:[] for p in (3,4,5)}
for e in data['events']:
    when = datetime.fromisoformat(e['time'].replace('Z','+00:00')).astimezone(kst).replace(tzinfo=None)
    if e['kind']=='consent':
        consents.append([when,'Opted in' if e['collect'] else 'Opted out',e['round']])
        continue
    if e['kind']=='course':
        source={'tour':'Classic','ai':'AI course','local':'Local course'}[e['source']]
        for number,h in enumerate(e['holes'],1):
            maps.append([when,source,e['seed'],number,h['par'],h['L'],h['w'],
                         ', '.join(h.get('sig',[])) or 'plain',', '.join(h.get('types',[])),e['round']])
        continue
    perk=labels.get(e.get('perk'),'Unknown')
    if e['kind']=='progress':
        progress.append([when,e['mode'],e['seed'],e['hole'],e['par'],len(e['shots']),perk,e['mechanic'],e['round']])
        continue
    if e['kind']=='tokens':
        usage = [e['usage'][k] for k in ('input_tokens','output_tokens','total_tokens')]
        counts = [a+b for a,b in zip(counts,usage)]
        tokens.append([when,e.get('model'),*usage,counts[2],'Plan received' if e['ok'] else 'Local fallback',e['seed'],e['round']])
        continue
    if e['kind']!='hole':
        continue
    key, n, p, a = e['round'],e['hole'],e['par'],e['ai']
    mode = {'tour':'Snack World','random':'Random','practice':'Practice'}[e['mode']]
    hit = e['shots']
    r = runs.setdefault(key,[when,mode,e['seed'],0,0,0,0,0])
    r[3]+=1
    r[4]+=len(hit)
    r[5]+=p
    r[6]+=len(hit)-p
    r[7]+=int(e['pickup'])
    if not e['pickup'] and mode!='Practice':
        stats[p].append(len(hit))
    returns = 0
    for i,s in enumerate(hit,1):
        failed = len(s)>3 and s[3]
        returns += int(failed)
        shots.append([when,n,i,*s[:3],'Yes' if failed else 'No',key,perk])
    holes.append([when,mode,e['seed'],n,p,len(hit),len(hit)-p,'Pickup' if e['pickup'] else 'Finished',e['mechanic'],round(sum(s[1] for s in hit)/len(hit),1),returns,key,perk])
    if mode!='Practice':
        for category in ('All',p):
            row=item_stats.setdefault((perk,category),[0,0,0,0,0])
            row[0]+=1
            row[1]+=int(not e['pickup'])
            if not e['pickup']:
                row[2]+=len(hit)
            row[3]+=len(hit)
            row[4]+=returns
    base = [91,110,129][(n-1)//6]
    adjust.append([when,n,p,a['level'],base,round(a['pace']*100,2),round(a['pace']*100-base,2),round(math.degrees(a['angle']),2),round(a['power']*100,2),a['guide'],round(a['cup'],2),a['captureSpeed'],e['mechanic'],key])
for item in labels.values():
    for par in ('All',3,4,5):
        if (item,par) not in item_stats:
            continue
        total,finished,strokes,attempts,failed=item_stats[item,par]
        perks.append([item,par,total,finished,total-finished,round(strokes/finished,2) if finished else None,
                      attempts,failed,round(100*failed/attempts,1) if attempts else None])
for key,r in runs.items():
    rounds.append([*r,'Practice' if r[1]=='Practice' else 'Complete' if r[3]==18 else 'Partial',key])
summary.append(['Account',data['name'],'All times are in Korea Standard Time (UTC+9).'])
summary.append(['18 holes completed',sum(r[3]==18 for r in runs.values()),'Excludes practice'])
summary.append(['Holes played',holes.max_row-1,'Includes practice and pickups'])
for p,values in stats.items():
    summary.append([f'Par {p} mean strokes',round(sum(values)/len(values),2) if values else None,f'{len(values)} finished holes, excluding practice and pickups'])
summary.append(['AI requests',tokens.max_row-1,'Requests with usage reports'])
for label,val in zip(['Input tokens','Output tokens','Running total'],counts):
    summary.append([label,val,'From OpenAI responses'])
summary.append(['Saved courses',(maps.max_row-1)//18,'Since course tracking began'])
summary.append(['In progress',progress.max_row-1,'Holes with shots logged before completion'])
for ws in wb:
    ws.auto_filter.ref=ws.dimensions
    for row in ws.iter_rows():
        for cell in row:
            if cell.data_type=='f':
                cell.data_type='s'
            if cell.row==1:
                cell.font=Font(name='Calibri',bold=True,color='FFFFFF')
                cell.fill=PatternFill('solid',fgColor='17415C')
                cell.alignment=Alignment(vertical='center',horizontal='center')
            elif cell.row%2==0:
                cell.fill=PatternFill('solid',fgColor='E9F6F2')
            if isinstance(cell.value,datetime):
                cell.number_format='yyyy-mm-dd hh:mm:ss'
import tempfile
import shutil

def save_copy(path,original=None):
    with tempfile.NamedTemporaryFile(dir=path.parent,suffix='.xlsx',delete=False) as file:
        tmp=Path(file.name)
    try:
        if original is None:
            wb.save(tmp)
        else:
            shutil.copyfile(original,tmp)
        os.replace(tmp,path)
    finally:
        tmp.unlink(missing_ok=True)

latest=target.with_suffix('.latest.xlsx')
try:
    save_copy(target)
except PermissionError:
    save_copy(latest)
    print('latest',flush=True)
else:
    if latest.exists():
        try:
            save_copy(latest,target)
        except PermissionError:
            print('mirror_pending',flush=True)
            sys.exit(0)
    print('ok',flush=True)
