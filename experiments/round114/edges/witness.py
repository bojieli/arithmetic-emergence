import math,itertools
k=.20890894205034952;C=12*(1+k)
sites=list(itertools.product(range(10),repeat=3))
nodes=[a+(z,) for a in sites for z in range(5)]
def edges(p):
 x,y,t,z=p
 for d in [-5,-1,1,5]:
  c=1 if abs(d)==5 else k
  yield ((x+d)%10,y,t,z),c
  yield (x,(y+d)%10,t,(z+d*x)%5),c
  yield (x,y,(t+d)%10,z),c
def lap(v,p):return math.fsum(c*(v[p]-v[q]) for q,c in edges(p))
U={p:1.5-2.25*(-1)**p[2] for p in nodes}
W={p:(1+p[2]%2)*math.cos(p[3]*math.tau/5) for p in nodes}
S={p:U[p]-lap(U,p)/C for p in nodes}
b={p:(1+S[p]**2)**(-1.5) for p in nodes}
J={p:W[p]*lap(W,p) for p in nodes}
M={p:.5*math.fsum(c*(W[p]-W[q])**2 for q,c in edges(p)) for p in nodes}
W2={p:W[p]**2 for p in nodes}
assert max(abs(M[p]-J[p]+lap(W2,p)/2) for p in nodes)<1e-13
z=[math.fsum(v[p]*(b[p] if sat else 1) for p in nodes)/len(nodes) for sat in [False,True] for v in (J,M)]
print('S',min(S.values()),max(S.values()))
print('linear site, linear edge, saturated site, saturated edge',z)
assert abs(z[0]-z[1])<1e-13 and z[2]<0<z[3]
