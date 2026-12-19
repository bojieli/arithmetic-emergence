"""Check the sharp prediction for blocked prime powers by explicit root counts."""
import itertools,math,random,collections,json
from pathlib import Path
def bound(p,e):
    r=p**e
    return r+e*(p-1)*(r//p)
def main():
    rng=random.Random(2026);rows=[]
    for p,e in [(2,2),(2,3),(2,4),(2,5),(2,6),(3,2),(3,3),(3,4),(5,2)]:
        r=p**e
        baseline=max(collections.Counter(x*y%r for x in range(r) for y in range(r)).values())
        assert baseline==bound(p,e)
        # f=xy+linear+p*H(x,y). Include nontrivial high powers.
        trials=0;peak=0
        if r==4:
            coefficients=itertools.product(range(4),range(4),range(4),*([range(2)]*5))
        else:
            coefficients=(tuple(rng.randrange(r) for _ in range(8)) for _ in range(200))
        for s,t,c,h,i,j,k,l in coefficients:
            hits=sum((x*y+s*x+t*y+c+p*(h*x*x+i*x*y+j*y*y+k*x*x*y+l*x*y*y))%r==0 for x in range(r) for y in range(r))
            assert hits<=baseline
            trials+=1;peak=max(peak,hits)
        rows.append(dict(p=p,e=e,r=r,bound=baseline,trials=trials,maximum_tested=peak))
    print(rows)
    (Path(__file__).parent/'precision.json').write_text(json.dumps(rows,indent=2)+'\n')
if __name__=='__main__':main()
