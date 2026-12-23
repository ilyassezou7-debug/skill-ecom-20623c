# Merge scan_*.json -> ads.json (one row per ad, countries kept) and pages.txt (pages by ad count) for the human/LLM filter.
# Then write reach_in.json with: python pick.py --keep "Page A" "Page B" ...   (only sellers of the same product type, with a website)
import json,glob,re,sys
from collections import defaultdict
ads={}
for f in glob.glob('scan_*.json'):
    for k,v in json.load(open(f,encoding='utf-8')).items():
        for a in v['ads']:
            x=ads.setdefault(a['id'],dict(a,cs=[])); c=k.split('|')[0]
            if c not in x['cs']: x['cs'].append(c)
json.dump(ads,open('ads.json','w',encoding='utf-8'),ensure_ascii=False)
P=defaultdict(list)
for a in ads.values(): P[a['p']].append(a)
if '--keep' not in sys.argv:
    with open('pages.txt','w',encoding='utf-8') as f:
        for p,L in sorted(P.items(),key=lambda x:-len(x[1])):
            sites=sorted(set(re.sub(r'^https?://(www\.)?','',a['s'] or '-')[:60] for a in L))[:3]
            f.write(f"{len(L):4d} | {p} | vids {sum(a['v'] for a in L)} | {','.join(sorted(set(c for a in L for c in a['cs'])))} | {sites} | {L[0]['b'][:120]}\n")
    print(len(ads),'ads,',len(P),'pages -> pages.txt'); sys.exit()
keep=set(sys.argv[sys.argv.index('--keep')+1:])
ids=[a['id'] for a in ads.values() if a['p'] in keep and a['v'] and a['s']]
json.dump(ids,open('reach_in.json','w')); print(len(ids),'video ads with website -> reach_in.json')
