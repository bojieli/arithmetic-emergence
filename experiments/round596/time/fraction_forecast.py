from continuous import *
f=Free()
x=np.load('../compact/fraction.npz')['raw']
for k,r in [('outer',1),('both',slice(None))]:
 for i,Y in enumerate(x.transpose(3,0,1,2)):
    t,rho,D,g,L,R,y=f.recover(Y,r)
    b=y-f.weights(D)@f.rate[:,0]
    print(k,i,D,L,R,b,y,t+400,g,1+rho)
