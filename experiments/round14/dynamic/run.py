"""Vacuum initial acceleration, constrained 4D curvature and tidal tensor. Python standard library."""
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
def exact(x,p):
    a,c,b,d,D=p
    P,C,r,s=geo(x,p)
    v=[(x[0]+D/2)/r**2,x[1]/r**2,x[2]/r**2]
    w=[(x[0]-D/2)/s**2,x[1]/s**2,x[2]/s**2]
    diff=[q-l for q,l in zip(v,w)]
    def Q(y,i,j):return 3*y[i]*y[j]-(i==j)*sum(l*l for l in y)
    return [[-((a+b)/r*Q(v,i,j)+(c+d)/s*Q(w,i,j)+(a*d+b*c)/(r*s)*Q(diff,i,j))/P**2 for j in range(3)] for i in range(3)]
def f2(f):return [[f(i,j) for j in I] for i in I]
def norm(T):return math.sqrt(sum(u*u for row in T for u in row))
def subtract(A,B):return [[u-v for u,v in zip(a,b)] for a,b in zip(A,B)]
def shifted(x,h,k):
    return tuple(v+(j==k)*h for j,v in enumerate(x,1))
def jet(x,p,t,dynamic):
    P,C,_,_=geo(x,p)
    g=metric(x,p); H=exact(x,p)
    return f2(lambda i,j:g[i]*(i==j)-(t*t*(C/P)*H[i-1][j-1] if dynamic and i and j else 0.))
def shifted4(point,h,k):
    return tuple(v+(j==k)*h for j,v in enumerate(point))
def evaluate(x,p,h,dynamic):
    point=(0,)+x
    def met(y):return jet(y[1:],p,y[0],dynamic)
    def first(loc):
        ans=[]
        for k in I:
            a,b=met(shifted4(loc,h,k)),met(shifted4(loc,-h,k))
            ans.append(f2(lambda i,j:(a[i][j]-b[i][j])/(2*h)))
        return ans
    g=metric(x,p)
    N=math.sqrt(-g[0])
    def connection(loc):
        # For off-slice metrics invert the full spatial block.
        T=met(loc)
        inv=[row+[float(i==j) for j in I] for i,row in enumerate(T)]
        for i in I:
            inv[i]=[v/inv[i][i] for v in inv[i]]
            for j in I:
                if i!=j:inv[j]=[v-inv[j][i]*w for v,w in zip(inv[j],inv[i])]
        d=first(loc)
        return [f2(lambda a,b:sum(inv[k][4+m]*(d[a][m][b]+d[b][a][m]-d[m][a][b]) for m in I)/2) for k in I]
    G=connection(point)
    dG=[]
    for k in I:
        a,b=connection(shifted4(point,h,k)),connection(shifted4(point,-h,k))
        dG.append([f2(lambda i,j:(a[l][i][j]-b[l][i][j])/(2*h)) for l in I])
    def riem(a,b,c,d):
        return dG[c][a][d][b]-dG[d][a][c][b]+sum(G[a][c][l]*G[l][d][b]-G[a][d][l]*G[l][c][b] for l in I)
    ric=f2(lambda i,j:sum(riem(k,i,k,j) for k in I)/math.sqrt(abs(g[i]*g[j])))
    acceleration=[[-riem(i,0,j,0)/N**2 for j in J] for i in J]
    constraint=sum(riem(k,i,k,i)/g[i] for i in J for k in J)
    momentum=[sum(riem(k,0,k,i) for k in J)/(N*math.sqrt(g[i])) for i in J]
    H=exact(x,p)
    def Kdot(z):
        H=exact(z,p)
        return [[l/metric(z,p)[1] for l in row] for row in H]
    Hmix=Kdot(x)
    dH=[None]
    for i in J:
        plus,minus=Kdot(shifted(x,h,i)),Kdot(shifted(x,-h,i))
        dH.append([[v/(2*h) for v in row] for row in subtract(plus,minus)])
    mdot=[(sum(dH[j][j-1][i-1]-dH[i][j-1][j-1]+sum(G[j][j][l]*Hmix[l-1][i-1]-G[l][j][i]*Hmix[j-1][l-1] for l in J) for j in J))/math.sqrt(g[i]) for i in J]
    return dict(spacetime_ricci_norm=norm(ric),hamiltonian=constraint,momentum=norm([momentum]),vacuum_momentum_derivative=norm([mdot]),acceleration=acceleration)
def check(x,a,c,gauge):
    p=(a,c,-a,-c,4) if gauge=='pole' else (a,c,a,c,4)
    P,C,_,_=geo(x,p)
    Euclid=exact(x,(a,c,a,c,4))
    A=[[-v/P**4 for v in row] for row in Euclid]
    H=[[v/P**4 for v in row] for row in exact(x,p)]
    rows=[]
    for h in (.02,.01,.005,.0025,.00125):
        dyn=evaluate(x,p,h,True)
        stat=evaluate(x,p,h,False)
        rows.append(dict(step=h,vacuum=dyn,frozen_spacetime_ricci_norm=stat['spacetime_ricci_norm'],tidal_error=norm(subtract(A,dyn['acceleration'])),frozen_tidal_error=norm(subtract(A,stat['acceleration']))))
    return dict(x=x,p=p,gauge=gauge,N=C/P,H_frame=H,H_norm=norm(H),tidal_acceleration=A,steps=rows)
tests=[check(x,.2,c,gauge) for x in ((0,0,0),(0,2,0),(.5,1.2,-.3),(3.5,0,0),(-2.3,1.1,.5)) for c in (.15,0.) for gauge in ('pole','unit')]
for row in tests[:4]:print(row['gauge'],row['H_norm'],row['tidal_acceleration'][0],row['steps'][-1])
for key in ('spacetime_ricci_norm','hamiltonian','momentum','vacuum_momentum_derivative','tidal_error'):
    def read(rec):return abs(rec[key] if key in rec else rec['vacuum'][key])
    vals=[max(read(row['steps'][i]) for row in tests) for i in range(5)]
    print(key,vals)
    assert vals[-1]<4e-6 and (max(vals)<1e-13 or vals[0]>200*vals[-1])
Path(__file__).with_name('results.json').write_text(json.dumps(tests,indent=2)+'\n')
