from pathlib import Path
import hashlib,json,sys
def compare(a,b):
    if isinstance(a,dict):
        assert a.keys()==b.keys()
        for k in a:compare(a[k],b[k])
    elif isinstance(a,list):
        assert len(a)==len(b)
        for x,y in zip(a,b):compare(x,y)
    elif type(a)==float:assert abs(a-b)<1e-7,(a,b)
    else:assert a==b
if sys.argv[1]=='files':
    for line in Path('archive.sha256').read_text().splitlines():
        h,p=line.split()
        assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==h,p
else:
    compare(json.loads(Path('decomposition.json').read_text()),json.loads(Path('expected.json').read_text()))
    print('All decomposition statistics agree')
