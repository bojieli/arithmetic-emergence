"""Matched R70 and R71 comparisons independent of moment scoring."""
from pathlib import Path
from run import load
import json,math
def check():
    raw=load('samples.txt')
    control={}
    for l in Path('baseline.txt').read_text().splitlines():
        values=tuple(map(float,l.split()))
        control.setdefault(tuple(map(int,values[:4])),[]).append(values)
    assert control.keys()==raw.keys()
    largest=0;n=0;values=0
    for k,frames in raw.items():
        assert len(control[k])==len(frames)
        for a,b in zip(control[k],frames):
            assert len(a)==(662 if a[4]==60 else 58)
            for i,(x,y) in enumerate(zip(a,b)):
                delta=abs(x-y)/max(1,abs(x),abs(y));largest=max(largest,delta)
                assert delta<1e-10,(k,i,x,y)
                values+=1
            n+=1
    result=dict(arms=len(raw),rows=n,values=values,max_scaled_difference=largest)
    Path('verification.json').write_text(json.dumps(result,indent=1)+'\n')
    print(result)
if __name__=='__main__':check()
