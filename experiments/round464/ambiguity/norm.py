from dynamic import *
from flint import nmod_mat
from math import sqrt
data=np.load('certificate.npz')
cols=data['columns']
P=np.rint(E*2500).astype(int)
assert nmod_mat((adj-np.eye(625)).astype(int).tolist(),10007).rank()==561
assert np.array_equal(P@P,P*2500)
assert np.array_equal(P,P.T)
assert np.array_equal(P@adj,P)
assert np.trace(P)==2500*64
B=np.array(list(group()))
N=0
for p in B:
    q=p[p]
    a,b,c,d=[int(P[nn,t].sum()) for t in (p,q,p[q],q[q])]
    N+=a**4+6*a*a*b*2500+3*b*b*2500**2+8*a*c*2500**2+6*d*2500**3
assert N==144*2500**4*24*10000
print('projector and invariant dimension verified',flush=True)
# <v_g,u_h>=2500 sum_{j in col_u} v_{h^-1 g}(j), each pair counted |G| times
G=[]
assert 1936**4*10000<2**63
for s in cols:
    v=P[s].sum(0)
    assert abs(v).max()<=484
    val=sum(v[B[:,cols[:,i]]] for i in range(4))
    G.append((val**4).sum(0))
G=np.array(G,dtype=object)*10000*2500**4
assert np.array_equal(G,G.T)
Z=np.array([[int(v) for v in row] for row in data['Z']],dtype=object)
D=data['D'].astype(object)
for z in Z.T:
    scale=z@G@z
    responses=D@z
    j=np.argmax(abs(responses))
    factor=sqrt(float(responses[j]**2/scale))
    print('largest sampled quadruple',data['trial'][j],'norm ratio',factor,'force gain',24*factor)
