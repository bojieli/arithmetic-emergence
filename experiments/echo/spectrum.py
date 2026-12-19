"""Decode the trace without a list of possible path lengths or a known group order."""
from echo import *
def run():
    with open('traces.csv') as f:
        read=csv.reader(f);names=next(read)[1:5]
        data=list(zip(*[list(map(float,row)) for row in read][:-1]))
    out={}
    for j,name in enumerate(names,1):
        r=[M.cos(pi*t)*x+M.sin(pi*t)*y for t,x,y in zip(data[0],data[j],data[j+4])]
        K=241
        L=80;m=6
        def estimate(k):
            a=2*M.fsum(v*M.cos(pi*t*k) for v,t in zip(r,data[0]))/len(r)
            weight=(integral(k-1,L,m)-integral(k+1,L,m))/L
            return a*scale(L,m)/(2*(5+k*k)*weight)
        order=round(estimate(1))
        raw=[estimate(k)/order for k in range(1,K+1)]
        vals=list(map(round,raw))
        # Independent checks after decoding
        assert vals==[mult(name,k) for k in range(1,K+1)]
        if name=='Poincare':
            assert all(v==sum(1 for a in range(n//12+1) for b in range(n//20+1) if n-12*a-20*b in (0,30)) for n,v in enumerate(vals))
        out[name]=dict(order=order,raw_order=estimate(1),deviation=max(abs(x-y) for x,y in zip(raw,vals)),multiplicities=vals)
        print(name,order,estimate(1),out[name]['deviation'])
    Path('spectrum.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':run()
