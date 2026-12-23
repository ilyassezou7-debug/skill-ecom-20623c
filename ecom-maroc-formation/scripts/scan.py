# Logged-out Ad Library keyword scan. python scan.py keywords.json PART NPARTS  -> scan_PART.json
# keywords.json = {"RO": ["kw1","kw2"], "DE": [...], ...}  (native-language, real buyer words)
import json,sys,time,random,re,os
from urllib.parse import quote
from playwright.sync_api import sync_playwright
K=json.load(open(sys.argv[1],encoding='utf-8')); part,np_=int(sys.argv[2]),int(sys.argv[3])
items=[(c,q) for c in K for q in K[c]][part::np_]
JS=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'js.txt'),encoding='utf-8').read()
out=f'scan_{part}.json'; R=json.load(open(out,encoding='utf-8')) if os.path.exists(out) else {}
with sync_playwright() as pw:
    b=pw.chromium.launch(headless=True); pg=b.new_context(locale='en-US',viewport={'width':1300,'height':1000}).new_page()
    for c,q in items:
        if c+'|'+q in R: continue
        for att in range(2):
            try:
                pg.goto(f"https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country={c}&media_type=all&q={quote(q)}&search_type=keyword_unordered",timeout=60000); pg.wait_for_timeout(5500)
                last=-1; st=0
                for _ in range(10):
                    n=pg.evaluate("document.body.innerText.split('Library ID').length-1")
                    if n>=130: break
                    st=st+1 if n==last else 0
                    if st>=2: break
                    last=n; pg.evaluate("window.scrollTo(0,document.body.scrollHeight)"); pg.wait_for_timeout(2000+random.randint(0,600))
                R[c+'|'+q]={'ads':pg.evaluate(JS)}; json.dump(R,open(out,'w',encoding='utf-8'),ensure_ascii=False)
                print(c,q,len(R[c+'|'+q]['ads']),flush=True); break
            except Exception as e: print(c,q,'ERR',str(e)[:60],flush=True); time.sleep(5)
        time.sleep(1.5+random.random()*1.5)
    b.close()
print('END',flush=True)
