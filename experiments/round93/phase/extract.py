import json,sys
from pathlib import Path
def extract():
    out=[]
    for n,folder in ((87,'matter'),(88,'focus'),(90,'persistence')):
        p=Path(f'../../round{n}/{folder}')
        for i,c in enumerate(json.loads((p/'cases.json').read_text())):
            if c['r']>=0 or not c['q']:continue
            f=p/f'packet{i}.txt'
            if not f.exists():
                assert len(sys.argv)>1;continue
            data=[list(map(float,s.split())) for s in f.read_text().splitlines()]
            assert all(y[1]==8*j for j,y in enumerate(data))
            out.append(dict(n=n,i=i,c=c,raw=[y[3:6] for y in data]))
    g=next(z['g'] for z in json.loads(Path('../../round89/normal/results.json').read_text())['reference'] if z['top'])
    shifts={str(z['e']):z['ratio'] for z in json.loads(Path('../../round91/strong/results.json').read_text()) if z['top'] and not z['dressed'] and z['coherent']}
    Path('observations.json').write_text(json.dumps(dict(data=out,g=g,shifts=shifts),indent=1)+'\n')
if __name__=='__main__':extract()
