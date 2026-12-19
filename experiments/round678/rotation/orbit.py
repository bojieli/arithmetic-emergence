from bank import *
from explore665 import X,p,prev,endpoints,partial,corr,loo
from scipy.stats import rankdata
def images():
    for sx in (1,-1):
        for sy in (1,-1):
            for switch in (False,True):
                dx,dy=(sx*y,sy*x) if switch else (sx*x,sy*y)
                zoff=sx*sy*x*y if switch else 0
                det=sx*sy*(-1 if switch else 1)
                a=ref[5*(dx%5)+(dy%5)]*np.exp(4j*np.pi*zoff/5)
                if det<0:a=a.conj()
                assert abs(dense(2)@a-mu*a).max()<1e-12
                yield a
centers=[]
for a in images():
    print('best translation score',max(abs(orbit.conj()@a)**2)/12.5**2)
    for i in range(5):
        for j in range(5):
            z=a[(x+i)%5*5+(y+j)%5]*np.exp(4j*np.pi*i*y/5)
            if centers and max(abs(np.array(centers).conj()@z)**2)/12.5**2>1-1.e-10:continue
            centers.append(z)
print('expanded orbit length',len(centers))
def ov(c):return max(abs(np.array(centers).conj()@(U@c))**2)/12.5**2
Z=X.copy()
Z[:,1]=[ov(orientation(int(r['case'][-5:]))) for r in p]
Y=np.array([endpoints(prev/(r['case']+'_1e-05_.05.txt'))[0] for r in p])
print('new overlap',Z[:,1])
print('partial',corr(*partial(rankdata(Z,axis=0),rankdata(Y),0,[1,2])[:2]))
for inds in [[1],[1,2],[0,1,2]]:
    pred,c=loo(Z,Y,inds,'raw')
    print(inds,np.mean((Y-pred)**2)**.5)
for row in csv.DictReader(open('predictions.csv')):
    c=np.array([complex(float(row['re'+str(i)]),float(row['im'+str(i)])) for i in range(5)])
    print(row['case'],row['overlap'],ov(c))
