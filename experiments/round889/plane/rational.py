from fractions import Fraction as F
from run import *
x=np.rint(400*T).astype(int)
def tensor(g):
    u=x[:,g];v=x[moves[:,34],g]
    k=sum(F(int(a)*int(b),int(a+b)) for a,b in zip(u,v))/(400*N)
    t=F(N,400)/sum(F(1,int(a+b))for a,b in zip(u,v))
    s=sum(F(int(a),int(a+b))for a,b in zip(u,v))/N
    return k+t*s*s,-k+t*s*(1-s),k+t*(1-s)**2
w=[tensor(g)for g in range(N)]
assert abs(w[0][1]-w[5][1])>F(26,1000)
assert abs(sum(a[1] for a in w)/N)>F(33,1000)
print('exact arithmetic confirms mixed-entry difference > .026, mean magnitude > .033')
