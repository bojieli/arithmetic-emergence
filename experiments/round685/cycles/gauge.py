import numpy as np, csv
from cases import cases
# Two possible coordinate histories that agree on all exchange events.
with open('ambiguity.csv','w') as f:
 w=csv.writer(f);w.writerow(['case','exchange','shift','difference','min_warp_slope','max_warp_slope'])
 for i,c in enumerate(cases):
    dt=c[-1]
    y=np.load(f'traces/{i}.npz')['y']
    p=np.unwrap(np.angle(y[:,2:7:3]+1j*y[:,3:7:3]),axis=0)/(2*np.pi)
    n=y[:,0]*dt
    def turn(l,s):
        k=np.where(y[:,7]==s)[0]-1
        u=y[:,l]
        return k,(k+.5*(u[k-1]-u[k+1])/(u[k-1]-2*u[k]+u[k+1]))*dt
    j,b=turn(4,1);k,a=turn(1,-1)
    for r in range(3):
        sa=np.interp(p[k[r-1]+1 if r else 0,0]+2.6,p[:,0],n)
        sb=np.interp(p[j[r]+1,1]+1.3,p[:,1],n)
        t=np.array([b[r],sb])
        change=.5
        # A'(t)=A(g(t)) with g identical at A's observable exchange events.
        # A's own launch trigger is earlier than sa, the return confirmation later than a.
        diff=np.mean(np.interp(t+change,n,p[:,0])-np.interp(t,n,p[:,0]))
        slopes=np.diff([sa,*list(t+change),a[r]-10])/np.diff([sa,*list(t),a[r]-10])
        assert diff>.02 and slopes.min()>0
        w.writerow([i,r+1,change,diff,slopes.min(),slopes.max()])
