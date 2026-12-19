"""Exterior curvature from numerical derivatives of metric components. stdlib."""
from pathlib import Path
import json,math
I=range(4)
J=range(1,4)
def geo(x,params):
    a,c,b,d,D=params
    r=math.hypot(x[0]+D/2,*x[1:])
    s=math.hypot(x[0]-D/2,*x[1:])
    P=1+a/r+c/s
    C=1+b/r+d/s
    return P,C,r,s
def metric(x,p):
    P,C,_,_=geo(x,p)
    assert C>0
    return [-(C/P)**2]+[P**4]*3
def measure(x,p,h):
    # Time derivatives vanish. Metric is diagonal at all points.
    g=metric(x,p)
    first=[[0.]*4 for i in I]
    second=[[[0.]*4 for i in I] for j in I]
    def value(i,j,di,dj):
        y=list(x)
        y[i-1]+=di*h
        y[j-1]+=dj*h
        return metric(y,p)
    for i in J:
        f,b=value(i,i,1,0),value(i,i,-1,0)
        for l in I:
            first[i][l]=(f[l]-b[l])/(2*h)
            second[i][i][l]=(f[l]-2*g[l]+b[l])/h**2
        for j in J:
            if j>=i: continue
            pp,pm,mp,mm=[value(i,j,q,r) for q,r in ((1,1),(1,-1),(-1,1),(-1,-1))]
            for l in I:
                second[i][j][l]=second[j][i][l]=((pp[l]-pm[l])-(mp[l]-mm[l]))/(4*h*h)
    def connection(k,i,j,f):
        return ((j==k)*f[i][k]+(i==k)*f[j][k]-(i==j)*f[k][i])/(2*g[k])
    G=[[[connection(k,i,j,first) for j in I] for i in I] for k in I]
    def derivative(l,k,i,j):
        return connection(k,i,j,second[l])-first[l][k]*G[k][i][j]/g[k]
    def ric(i,j,idx):
        return sum(derivative(k,k,i,j)-derivative(j,k,i,k)+sum(G[k][k][m]*G[m][i][j]-G[k][j][m]*G[m][i][k] for m in idx) for k in idx)
    # Static vacuum residual is N times the spatial block of the spacetime Ricci tensor.
    N=math.sqrt(-g[0])
    tensor=[[N*ric(i,j,I) for j in J] for i in J]
    R=[[ric(i,j,J)/g[i] for j in J] for i in J]
    return tensor,ric(0,0,I)/N,sum(R[i][i] for i in range(3)),R
def exact(x,p):
    a,c,b,d,D=p
    P,C,r,s=geo(x,p)
    v=[(x[0]+D/2)/r**2,x[1]/r**2,x[2]/r**2]
    w=[(x[0]-D/2)/s**2,x[1]/s**2,x[2]/s**2]
    diff=[q-l for q,l in zip(v,w)]
    def Q(y,i,j):return 3*y[i]*y[j]-(i==j)*sum(l*l for l in y)
    return [[-((a+b)/r*Q(v,i,j)+(c+d)/s*Q(w,i,j)+(a*d+b*c)/(r*s)*Q(diff,i,j))/P**2 for j in range(3)] for i in range(3)]
def norm(T,P):
    return math.sqrt(sum(l*l for row in T for l in row))/P**4
def test(x,p):
    P,C,r,s=geo(x,p)
    H=exact(x,p)
    pred=norm(H,P)
    a,c,b,d,D=p
    if a==-b and c==-d:
        assert abs(pred-2*math.sqrt(6)*a*c*D**2/(P**6*r**3*s**3))<1e-15
    results=[]
    for h in (.04,.02,.01,.005,.0025):
        T,lapse,scalar,_=measure(x,p,h)
        error=norm([[u-v for u,v in zip(a1,b1)] for a1,b1 in zip(T,H)],P)
        results.append(dict(h=h,error=error,norm=norm(T,P),lapse=lapse,scalar=scalar))
    assert results[-1]['error']<results[0]['error']/130
    return dict(x=x,p=p,expected=pred,steps=results)
tests=[test(x,p) for p in ((.2,0,-.2,0,4),(.2,.15,-.2,-.15,4),(.2,.15,-.05,-.23,4),(.2,.15,-.2,-.15,0)) for x in ((0,0,0),(.5,1.2,-.3),(3.5,0,0),(1.8,-.7,1.4),(-2.3,1.1,.5),(1,1,1)) if any(x) or p[-1]]
for row in tests[::6]:print(row['p'],row['expected'],row['steps'][-1])
for field in ('error','lapse','scalar'):
    print(field,max(abs(row['steps'][-1][field]) for row in tests))
print('reduction',min(row['steps'][0]['error']/row['steps'][-1]['error'] for row in tests))
# At the point on the perpendicular bisector where the radial vectors
# are orthogonal, reflection in z makes the Ricci matrix block diagonal.
def eig(A):
    assert abs(A[0][2])+abs(A[1][2])<1e-12
    tr=(A[0][0]+A[1][1])/2
    diff=math.hypot((A[0][0]-A[1][1])/2,A[0][1])
    return sorted([tr-diff,tr+diff,A[2][2]])
def spectrum(a,c,D):
    p=(a,c,-a,-c,D)
    pt=(0,D/2,0)
    P,_,r,s=geo(pt,p)
    u,v=a/r,c/s
    # Analytical Ricci relative to the normal direction, in the radial basis.
    B=[[u*(u-P),u*v,0],[u*v,v*(v-P),0],[0,0,0]]
    offset=-(B[0][0]+B[1][1])/3
    pred=[6*(l+offset)/(P**6*r**2) for l in eig(B)]
    values=eig(measure(pt,p,.001)[3])
    assert max(abs(x-y) for x,y in zip(values,pred))<1e-7
    return dict(a=a,c=c,D=D,point=pt,expected=pred,observed=values)
checks=[spectrum(.2,c,4) for c in (0,.15,.2)]
print(checks)
Path(__file__).with_name('results.json').write_text(json.dumps(dict(curvature=tests,spectra=checks),indent=2)+'\n')
