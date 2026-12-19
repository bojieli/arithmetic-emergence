from same import *
paths,m,n=variants([0,1])
X=np.r_[np.linspace(.00005,.007,32),np.linspace(.007,.025,10)]
Z=[]
for k in range(0,m+1,20):
 z=[]
 for a in paths:
    d=1/det(T[np.roll(a,k)],X)
    z.append(np.min((c-d)/X**2,axis=1))
 Z.append(np.min(z,0))
 print(k,np.min(np.max(Z,0)),np.sum(np.max(Z,0)<0),flush=True)
cuts=np.argmax(Z,0)*20
np.savetxt('cuts.txt',cuts,fmt='%d')
assert cuts.max()<=m
with open(sys.argv[1] if len(sys.argv)>1 else 'allwords.txt','w') as f:
 for a in paths:
    for j,k in enumerate(cuts):
        print(len(a),j,*np.rint(400*T[np.roll(a,k),j]).astype(int),file=f)
