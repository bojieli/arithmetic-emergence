"""Exact finite counterexample to sufficiency of perfect normal closure in general groups."""
import itertools,json
from pathlib import Path
q=5
I=(1,0,0,1)
def times(A,B):
    a,b,c,d=A;e,f,g,h=B
    return ((a*e+b*g)%q,(a*f+b*h)%q,(c*e+d*g)%q,(c*f+d*h)%q)
def inverse(A):
    a,b,c,d=A
    return d,-b%q,-c%q,a
def conj(A,B):return times(times(A,B),inverse(A))
def generated(S):
    known={I};front=[I]
    while front:
        a=front.pop()
        for b in S:
            w=times(a,b)
            if w not in known:known.add(w);front.append(w)
    return known
def main():
    C=(4,4,0,4)
    G={t for t in itertools.product(range(q),repeat=4) if (t[0]*t[3]-t[1]*t[2])%q==1}
    powers=[I]
    while times(powers[-1],C)!=I:powers.append(times(powers[-1],C))
    N=generated({conj(g,C) for g in G})
    D=generated({times(conj(g,h),inverse(h)) for g,h in itertools.product(N,repeat=2)})
    assert G==N==D and len(G)==120 and len(powers)==10
    assert powers[5]!=(I) and all(conj(g,powers[5])==powers[5] for g in G)
    out={'order_G':len(G),'normal_closure':len(N),'derived':len(D),'order_C':len(powers),'central_fifth_power':powers[5]}
    (Path(__file__).parent/'boundary.json').write_text(json.dumps(out,indent=2)+'\n')
    print(out)
if __name__=='__main__':main()
