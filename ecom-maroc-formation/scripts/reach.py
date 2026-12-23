# Free EU reach per ad (logged out). Run 8 in parallel: for i in 0..7: python reach.py i 8 &  -> reachout_i.json {id:[eu_total_reach,page_id]}
# Resumable: skips ids already done in any reachout_*.json. ~35 ads/min with 8 browsers. Non-EU ads return None.
import sys,re,json,time,glob
from collections import Counter
from playwright.sync_api import sync_playwright
part,np_=int(sys.argv[1]),int(sys.argv[2]); done=set(); out={}
for f in glob.glob('reachout_*.json'):
    try:
        d=json.load(open(f)); done|=set(k for k,v in d.items() if v[0] is not None)
        if f==f'reachout_{part}.json': out=d
    except Exception: pass
ids=[i for i in json.load(open('reach_in.json')) if i not in done][part::np_]
with sync_playwright() as pw:
    b=pw.chromium.launch(headless=True); ctx=b.new_context(locale='en-US',viewport={'width':1300,'height':1000})
    ctx.route(re.compile(r'.*\.(mp4|jpg|png|webp|woff2?)(\?.*)?$'),lambda r:r.abort())
    for i in ids:
        pg=ctx.new_page(); hits=[]
        def on(r,hits=hits):
            try:
                if 'graphql' in r.url: hits.extend(re.findall(r'"eu_total_reach":(\d+)',r.text()))
            except Exception: pass
        pg.on('response',on); pid=None
        try:
            pg.goto("https://www.facebook.com/ads/library/?id="+i,timeout=45000,wait_until='domcontentloaded')
            pg.get_by_text("See ad details").first.click(timeout=15000)
            t=time.time()
            while not hits and time.time()-t<7: pg.wait_for_timeout(250)
            p=re.findall(r'"page_id":"?(\d+)',pg.content()); pid=Counter(p).most_common(1)[0][0] if p else None
        except Exception as e: print(i,'ERR',str(e)[:60],flush=True)
        out[i]=[max(map(int,hits)) if hits else None,pid]; print(i,out[i],flush=True)
        json.dump(out,open(f'reachout_{part}.json','w')); pg.close()
    b.close()
print('END',flush=True)
