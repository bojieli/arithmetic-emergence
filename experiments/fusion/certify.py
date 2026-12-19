"""Rigorous dyadic Schur-complement sign checks for product of q-phase records.
Standard library only. Do not run Python with -O.
"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from hashlib import sha256
import json
if not __debug__:raise RuntimeError("Assertions required")
B=192;S=1<<B

def enclosure(x,y):
    assert x<=y
    return (int(x*S//1),-int((-y*S)//1))

def atan_inv(n):
    ans=F()
    for k in range(68):
        ans+=F((-1)**k,(2*k+1)*n**(2*k+1))
    return ans,ans+F(1,137*n**137)

a,b=atan_inv(5); c,d=atan_inv(239)
PI=enclosure(16*a-4*d,16*b-4*c)
assert 3*S<PI[0]<=PI[1]<4*S

def times(x,y):
    a,b=x;c,d=y
    v=(a*c,a*d,b*c,b*d)
    return min(v)//S, -((-max(v))//S)

def divide(x,y):
    a,b=x;c,d=y
    if d<0:return divide((-b,-a),(-d,-c))
    assert c>0
    return a*S//(d if a>=0 else c), -((-b*S)//(c if b>=0 else d))

def neg(x):return -x[1],-x[0]
def add(x,y):return (x[0]+y[0],x[1]+y[1])
def cos_pos(x):
    # x is a rational endpoint, 0 <= x < 2.
    # Alternating tail between partial sums through terms m=36 and 37.
    assert 0<=x<2
    term=acc=F(1)
    for k in range(1,38):
        term*=-x*x/((2*k-1)*2*k)
        acc+=term
    return acc,acc-term

def cosines(q):
    h=[]
    for i in range((q+1)//2):
        lo=cos_pos(F(i*PI[1],q*S))[0]
        hi=cos_pos(F(i*PI[0],q*S))[1]
        h.append(enclosure(lo,hi))
    h+=list(map(neg,h[::-1]))
    h+=list(map(neg,h[1:-1]))
    assert len(h)==2*q and all(l*u>0 for l,u in h)
    return h

def certify(q,r):
    h=cosines(q)
    v=h[:]
    for _ in range(r-1):v=[times(a,b) for a,b in zip(v,h)]
    labels=list(product(range(q),repeat=2))
    n=len(labels)
    A=[[divide(times(v[(a-c)%(2*q)],v[(b-d)%(2*q)]),h[(a*b-c*d)%(2*q)]) for a,b in labels] for c,d in labels]
    pivots=[]
    for k in range(n):
        row=A[k]; pivot=row[k];pivots.append(pivot)
        assert pivot[0]>0 or pivot[1]<0, (q,r,k,pivot)
        if pivot[1]<0:break
        for i in range(k+1,n):
            factor=divide(row[i],pivot)
            for j in range(i,n):
                A[i][j]=add(A[i][j],neg(times(factor,row[j])))
    return dict(r=r,positive_definite=pivot[0]>0,pivots=pivots,
                min_positive_lower_dyadic=min(lo for lo,_ in pivots if lo>0),
                max_width_dyadic=max(hi-lo for lo,hi in pivots))

def main():
    out=dict(bits=B,pi_interval=PI,records=[])
    # Guesses are checked on both adjoining integer inputs; monotonicity by discarding.
    for q,r in [(3,3),(5,11),(7,25),(9,45),(11,72)]:
        low=certify(q,r-1);high=certify(q,r)
        assert not low['positive_definite'] and high['positive_definite'] and len(high['pivots'])==q*q
        out['records'].append(dict(q=q,previous=low,threshold=high))
        print(q,r,len(low['pivots']),low['pivots'][-1][1]/S,
              high['min_positive_lower_dyadic']/S,high['max_width_dyadic']/S)
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
