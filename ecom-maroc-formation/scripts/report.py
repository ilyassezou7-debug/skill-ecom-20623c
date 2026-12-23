# Group ads into CREATIVES (same video = dHash at 2.5 s within 6 bits + same duration +-1 s), sum reach, estimate spend.
# python report.py [OUT.csv]   needs ads.json + reachout_*.json (+ ffmpeg). Writes CREATIVES_SPEND.csv sorted by spend.
import json,glob,subprocess,csv,sys,datetime as dt
from concurrent.futures import ThreadPoolExecutor
ads=json.load(open('ads.json',encoding='utf-8')); R={}
for f in glob.glob('reachout_*.json'): R.update({k:v for k,v in json.load(open(f)).items() if v[0] is not None or k not in R})
ids=[i for i in json.load(open('reach_in.json')) if i in ads]
def h(i):
    u=ads[i].get('vu')
    if not u: return i,None,0
    try:
        d=subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',u],capture_output=True,text=True,timeout=40).stdout.strip()
        fr=subprocess.run(['ffmpeg','-v','error','-ss','2.5','-i',u,'-frames:v','1','-vf','scale=9:8,format=gray','-f','rawvideo','-'],capture_output=True,timeout=40).stdout
        return i,(int(''.join('1' if fr[r*9+c]>fr[r*9+c+1] else '0' for r in range(8) for c in range(8)),2) if len(fr)==72 else None),round(float(d or 0),1)
    except Exception: return i,None,0
with ThreadPoolExecutor(16) as ex: H={i:(b,d) for i,b,d in ex.map(h,ids)}
groups=[]
for i in ids:
    b,d=H[i]
    for g in groups:
        if b is not None and g['b'] is not None and bin(b^g['b']).count('1')<=6 and abs(d-g['d'])<=1: g['ids'].append(i); break
    else: groups.append({'b':b,'d':d,'ids':[i]})
def pdate(s):
    for f in ('%b %d, %Y','%d %b %Y'):
        try: return dt.datetime.strptime(s.strip(),f).date()
        except Exception: pass
today=dt.date.today(); rows=[]
for g in groups:
    reach=sum((R.get(i,[None])[0] or 0) for i in g['ids']); a0=ads[g['ids'][0]]
    starts=[pdate(ads[i]['d']) for i in g['ids']]; starts=[s for s in starts if s]; st=min(starts) if starts else None
    days=max(1,(today-st).days) if st else None
    lo,hi,mx=reach*1.6*4/1000,reach*1.6*8/1000,reach*2.5*10/1000
    best=max(g['ids'],key=lambda i:R.get(i,[0])[0] or 0)
    rows.append([a0['p'],g['d'],len(g['ids']),sum(ads[i]['c'] for i in g['ids']),reach,round(lo),round(hi),round(mx),st,days,round(hi/days) if days else '',
                 'https://www.facebook.com/ads/library/?id='+best,','.join(sorted(set(c for i in g['ids'] for c in ads[i]['cs']))),(R.get(best,[0,''])[1] or ''),a0['s'],a0['b'][:150]])
rows.sort(key=lambda r:-r[4])
out=sys.argv[1] if len(sys.argv)>1 else 'CREATIVES_SPEND.csv'
with open(out,'w',newline='',encoding='utf-8-sig') as f:
    w=csv.writer(f); w.writerow(['page','duration_s','ads','copies','eu_reach','spend_low_eur','spend_high_eur','spend_max_eur','start','days','high_eur_per_day','best_ad_link','countries','page_id','site','text']); w.writerows(rows)
print(len(rows),'creatives ->',out)
