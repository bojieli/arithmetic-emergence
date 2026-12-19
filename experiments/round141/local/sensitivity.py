from pathlib import Path
import json,math,itertools
exec(Path('helpers.txt').read_text().split('data=json')[0])
text=Path('assess.py').read_text()
exec(text[text.index("def windows"):text.index("def summary")])
rows=json.load(open('doubleresults.json'))+json.load(open('holdoutresults.json'))
answers=[]
for cutoff,stride,offset in [(1,1,0),(.9,1,0),(1.1,1,0),(2,1,0),(100,1,0),(1,2,0),(1,2,1)]:
    correct=enclosed=same=wrong=active=silent=controls=0
    failures=[]
    for j,h in rows:
        target=j[2]*j[3]%5 if min(j[2:4])>=0 and j[6] else 5
        hist=h[offset::stride]
        labels=[unanimous(windows(w,cutoff*1e-12))for w in hist]
        idx,b=first(labels,3)
        if target==5:
            controls+=1;silent+=all(v==5 for v in labels);continue
        active+=1;wrong+=sum(v not in (5,target) for v in labels)
        if b==target:
            correct+=1;w=hist[idx]
            same+=unanimous(w[14:25:5])==target
            if min(w[6:8])>=.5:enclosed+=1;continue
        failures.append([j[2:4],idx*stride+offset if idx>=0 else None,b])
    record=dict(relativeCutoff=cutoff,stride=stride,offset=offset,active=active,correct=correct,
                enclosed=enclosed,simultaneousNeutral=same,wrong=wrong,silent=silent,controls=controls)
    print(record)
    answers.append(dict(record,misses=failures))
json.dump(answers,open('sensitivity.json','w'),indent=1)
