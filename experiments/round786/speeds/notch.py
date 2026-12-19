from score import *
def run(r,D,lo,hi):
    i=load(r,'iso')[:,0,1,:]
    pair=load(r,f'pair{D}')[:,:,1,:]
    t=i[:,0]
    y=pair[:,0,3]-pair[:,1,3]
    phi=[i[:,6],pair[:,:,6].mean(1)]
    fixed=integral(integral(2*c**3*q/(D-y)**2))
    f=reg(t,phi,lo,hi,'p2')
    g=reg(t,phi,lo,hi,'bare')
    def smooth(y,n):
        for _ in range(n):y=np.convolve(y,np.ones(8)/8,'same')
        return y
    values=[f(y)[0]/f(fixed)[0]]
    for n in [4,6,8]:values.append(g(smooth(y,n))[0]/g(smooth(fixed,n))[0])
    return values
for r in [769,770,771]:
 for lo,hi in [(560,728),(580,728),(520,720)]:
    rows=np.array([run(r,D,lo,hi)for D in range(200,321,20)])
    print(r,lo,hi,'p2 box4 box6 box8',rows.mean(0),'max diff vs p2',abs(rows-rows[:,0:1]).max(0))
