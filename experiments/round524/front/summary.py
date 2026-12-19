from front import *
eps=[.01,1e-4,1e-6,1e-8]
def read(h,r,d,L=480,dt=.05):
    a=np.load(f'traces/{d}_{h}_{r}_{L}_{dt}.npz')
    return a['t'],a['x'],a['y']
def times(h,r,d,L=480,dt=.05):
    t,x,y=read(h,r,d,L,dt)
    ans=np.full((2,4,3),np.nan)
    for z,thresh in enumerate(eps):
        for i,v in enumerate(abs(y).T):
            ix=np.flatnonzero(v>=thresh)
            if len(ix):
                k=ix[0]
                ans[i//3,z,i%3]=t[k-1]+dt*(thresh-v[k-1])/(v[k]-v[k-1])
    return x,ans
def test():
    with open('arrivals.csv','w')as f:
        w=csv.writer(f);w.writerow('h direction species profile threshold x1 x2 x3 t1 t2 t3 speed far_ratio'.split())
        for h in [.5,.25,.125,.0625]:
            for d in directions:
                for r in range(3):
                    x,a=times(h,r,d)
                    v=(x[2]-x[0])/(a[:,:,2]-a[:,:,0])
                    for i in range(2):
                        for k,e in enumerate(eps):w.writerow([h,d,r,['point','compact'][i],e,*x,*a[i,k],v[i,k],x[2]/a[i,k,2]])
                    print(h,d,r,'point',' '.join('%.5f'%u for u in v[0]),'compact',' '.join('%.5f'%u for u in v[1]))
    for d in ['y','tilt']:
        for r in range(3):
            x,a=times(.25,r,d)
            b=times(.25,r,d,960)[1]
            c=times(.25,r,d,480,.025)[1]
            print('controls',d,r,'double L, half sampling, wave error L',np.nanmax(abs(b-a)),np.nanmax(abs(c-a)),np.max(abs(read(.25,r,d)[2]-read(.25,r,d,960)[2])))
if __name__=='__main__':test()
