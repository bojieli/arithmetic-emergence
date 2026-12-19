from fractional import *
data=np.load('fraction.npz')['raw']
for mode,f in [('prior',train()),('projected',lambda q:0.)]:
    c=Clock(f)
    for i,y in enumerate(data.transpose(3,0,1,2)):
        t,r,D,g,a,b,bias,v=c.solve(y)
        print(mode,i,D,a,b,bias,v,t+400,g,r+1)
