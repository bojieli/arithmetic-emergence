"""Construct real gate words over Z, not interpolations over separate finite rings."""
from pathlib import Path
import json,math
I=(1,0,0,0,1,0,0,0,1)
def E(i,j,x):
    a=list(I);a[3*(i-1)+j-1]=x;return tuple(a)
def mul(A,B):
    return tuple(sum(A[i+k]*B[3*k+j] for k in range(3)) for i in range(0,9,3) for j in range(3))
def inv(A):
    a,b,c,d,e,f,g,h,i=A
    u=a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)
    assert abs(u)==1
    return tuple(x*u for x in (e*i-f*h,c*h-b*i,b*f-c*e,f*g-d*i,a*i-c*g,c*d-a*f,d*h-e*g,b*g-a*h,a*e-b*d))
def rev(w):return w[::-1].swapcase()
def comm(u,v):return u+v+rev(u)+rev(v)
def power(s,n):return (s if n>=0 else rev(s))*abs(n)
def evaluate(w,gs):
    z=I;ops={**gs,**{k.lower():inv(v) for k,v in gs.items()}}
    for letter in w:z=mul(z,ops[letter])
    return z
def tau(V):return tuple(V[(2-j)*3+2-i] for i in range(3) for j in range(3))
def make(g,w):
    W=evaluate(w,g)
    c=W[6];a=W[0]
    row=[c*W[i]-a*W[6+i] for i in range(3)]
    assert row[0]==0
    t=w+power('X',row[1])+power(comm('X','Y'),row[2])+rev(w)
    return comm('Y',t)+power('Y',a*c)
def combine(gs,words,coeff):
    out=[]
    for mirror in (False,True):
        h={k:tau(v) for k,v in gs.items()} if mirror else gs
        if mirror:h['X'],h['Y']=h['Y'],h['X']
        def flip(w):return w[::-1].translate(str.maketrans('XYxy','YXyx')) if mirror else w
        out.append(''.join(power(flip(make(h,flip(w))),z) for w,z in zip(words,coeff)))
    l,m=out
    assert evaluate(l,gs)==E(2,1,1) and evaluate(m,gs)==E(3,2,1)
    F='Y'+rev(m)+'Y';J=l+'x'+l
    return comm(F+'A'+rev(F),J+'B'+rev(J))
def main():
    out=[]
    for extra,words,coeff in [({'P':mul(E(2,1,1),E(3,2,1))},['PP'],[1]),
                              ({'P':E(3,1,2),'Q':E(3,1,3)},['P','Q'],[-2,1])]:
        g={'X':E(1,2,1),'Y':E(2,3,1),**extra}
        w=combine(g,words,coeff)
        assert sum(x.upper() in ['A','B'] for x in w)==4
        pairs=[(a,b) for a in range(-5,6) for b in range(-5,6)]+[(10**60+3,-10**53+11)]
        for a,b in pairs:
            r=evaluate(w,{**g,'A':E(1,3,a),'B':E(1,3,b)})
            assert r==E(1,3,a*b)
        out.append(dict(generators=g,word=w,length=len(w),pairs=len(pairs)))
    (Path(__file__).parent/'integral.json').write_text(json.dumps(out,indent=2)+'\n')
    print([x['length'] for x in out])
if __name__=='__main__':main()
