"""Multivariate polynomial convolution audit, including Fourier frequencies omitted in the solver."""
import json,random
from pathlib import Path
def product(X,Y):
    out={}
    for (a,b,s,k),v in X.items():
        for (i,j,l,m),w in Y.items():
            if a+i<=1 and b+j<=2 and s+l<=1:
                key=a+i,b+j,s+l,(k+m)%5
                out[key]=out.get(key,0)+v*w
    return out
def check(seed):
    rng=random.Random(seed)
    r=lambda:rng.randint(-7,7)
    c=lambda:complex(r(),r())
    dot=lambda x,y:.5*(x*y.conjugate()).real
    A,C,D,G,Y,Z=[r() for j in range(6)]
    B,E,X,T=[c() for j in range(4)]
    p={(1,0,0,0):A,(0,2,0,0):C,(0,0,1,0):D,(0,2,1,0):G,(1,0,1,0):Y,(1,2,0,0):Z}
    # Include arbitrary omitted second-harmonic coefficients explicitly.
    for (i,j,s),v in [((0,1,0),B),((0,1,1),E),((1,1,0),X),((1,1,1),T),((0,2,0),c()),((1,2,0),c()),((0,2,1),c())]:
        p[i,j,s,j]=v*.5;p[i,j,s,5-j]=v.conjugate()*.5
    p2=product(p,p);p3=product(p,p2);p4=product(p,p3)
    # Coefficients multiplied by 24 to keep binary64 integer or dyadic exactly.
    assert 12*p2[1,2,1,0]==24*(A*G+D*Z+C*Y+dot(B,T)+dot(X,E))
    assert 4*p3[1,2,1,0]==24*(A*D*C+A*dot(B,E)+D*dot(B,X)+.5*Y*dot(B,B))
    assert p4[1,2,1,0]==12*A*D*dot(B,B)
    assert p2[0,2,1,0]==2*(D*C+dot(B,E))
    assert p3[0,2,1,0]==3*D*dot(B,B)
    assert p2[1,2,0,0]==2*(A*C+dot(B,X))
    assert p3[1,2,0,0]==3*A*dot(B,B)
    assert p2[1,1,1,1]==A*E+D*X+Y*B
    assert p3[1,1,1,1]==3*A*D*B
if __name__=='__main__':
    for j in range(500):check(j)
    Path('formula.json').write_text(json.dumps(dict(assignments=500,identities_per_assignment=9),indent=1)+'\n')
