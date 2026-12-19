import json
from pathlib import Path
from correction import test
old=json.loads(Path('original.json').read_text())
inp=Path('original.txt').read_text().splitlines()
out=[];lines=[]
for i,(source,keep) in enumerate([(1,0),(2,-1),(2,0),(1,-1),(1,2),(1,1)]):
    r=old[source]
    c=test(r,keep)
    out.append(dict(r,source=source,i=i,keep=keep,correction=c,reference=old[0 if source==2 else 1]['forecast'][-1]))
    a=inp[source].split()
    a[1]=str(i);a.insert(5,str(keep))
    lines.append(' '.join(a))
Path('schedule.json').write_text(json.dumps(out,indent=2)+'\n')
Path('inputs.txt').write_text('\n'.join(lines)+'\n')
for r in out:print(r['i'],r['source'],r['keep'],r['correction']['estimate']/r['reference'])
