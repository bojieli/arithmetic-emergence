"""Process centroid and momentum channels from the full neutral sector."""
from pathlib import Path
import collections,json,math
here=Path(__file__).resolve().parent
def read(name="raw.txt"):
    runs=collections.defaultdict(lambda:collections.defaultdict(dict))
    for line in (here/name).read_text().splitlines():
        width,length,D,cut,d,kind,t,*vals=map(float,line.split())
        key=tuple(map(int,(width,length,D,cut)))
        runs[key][int(d) if kind or not cut else 0,int(kind)][int(t)]=vals
    return runs
def measure(data,d,t,k):
    a,b,c,e=[data[key][t][k:k+3] for key in ((0 if (0,0) in data else d,0),(d,1),(d,2),(d,3))]
    def shift(s):
        return (s[1]-b[1])/(s[0]-b[0])-a[1]/a[0]
    def momentum(s):
        return s[2]-b[2]-a[2]
    plus,minus=shift(c),shift(e)
    even=.5*(plus+minus);odd=.5*(plus-minus)
    return dict(t=t,plus=plus,minus=minus,even=even,odd=odd,scaled=d*d*even,
                both_positive=plus>0 and minus>0,sign_check=abs(odd)<=.1*abs(even),
                p_plus=momentum(c),p_minus=momentum(e),
                left_proxy=a[0],isolated_right=b[0],plus_proxy=c[0],minus_proxy=e[0])
def analyze(runs):
    results=[]
    for key,row in sorted(runs.items()):
        for d,k in sorted(row):
            if k!=1 or (d,3) not in row:continue
            for idx in (0,3):
                vec=[measure(row,d,t,idx) for t in range(81)]
                r=vec[d+10];u=vec[-1]
                m=min(min(v['plus_proxy'],v['minus_proxy'])/v['left_proxy'] for v in vec)
                if idx==0:print(key,d,*(f"{v:.5g}" for v in [r['plus'],r['minus'],r['even'],r['odd'],r['scaled'],u['plus'],u['minus'],m]))
                results.append(dict(width=key[0],length=key[1],D=key[2],cut=key[3],d=d,radius=5 if idx else 8,min_relative=m,matched=r,
                            windows=[vec[t] for t in (20,40,60,80)],peak_even=max(abs(v['even']) for v in vec),peak_odd=max(abs(v['odd']) for v in vec)))
    return results
if __name__=='__main__':
    results=analyze(read())
    results+=analyze(read('smooth.txt'))
    assert len(results)==60
    for row in results:
        assert abs(row['min_relative']-1)<.02
    static=[]
    for H in (1.,.5,.25):
        for delta in (1.,.1,.001,1.e-8):
            mu=1-.2*math.log(delta)
            lo=0.;hi=10.
            for _ in range(80):
                q=(lo+hi)/2
                if 2*(math.cosh(q*H)-1)/H**2+.5*(math.cosh(q*H/5)-1)>mu:hi=q
                else:lo=q
            static.append(dict(H=H,delta=delta,exponent=q,continuum=math.sqrt(mu)))
    (here/'results.json').write_text(json.dumps(dict(pairs=results,static=static),indent=2)+'\n')
