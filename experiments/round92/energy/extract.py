from pathlib import Path
import json,sys
def extract():
    out=[]
    for n,folder in ((87,'matter'),(88,'focus'),(90,'persistence')):
        p=Path(f'../../round{n}/{folder}')
        d=json.loads((p/'cases.json').read_text())
        for i,c in enumerate(d):
            f=p/f'packet{i}.txt'
            if not f.is_file():
                assert len(sys.argv)>1;continue
            rows=[list(map(float,s.split())) for s in f.read_text().splitlines()]
            assert all(row[0]==i and row[1]==8*j for j,row in enumerate(rows))
            out.append(dict(n=n,i=i,c=c,observed=[[row[7],row[8]] for row in rows]))
    Path('observations.json').write_text(json.dumps(out,indent=1)+'\n')
if __name__=='__main__':extract()
