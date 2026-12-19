import numpy as np,csv
from cases import cases
from estimate import ticks
with open('sampling.csv','w') as f:
 w=csv.writer(f);w.writerow(['case','exchange','max_peak_sample_error','max_gain_difference','max_uniform_phase_ratio'])
 for i,c in enumerate(cases):
    y=np.load(f'traces/{i}.npz')['y']
    p=np.unwrap(np.angle(y[:,2:7:3]+1j*y[:,3:7:3]),axis=0)/(2*np.pi)
    j=np.where(y[:,7]==1)[0]-1;k=np.where(y[:,7]==-1)[0]-1
    for r in range(3):
        sa=p[k[r-1]+1 if r else 0,0]+1.3
        sb=p[j[r]+1,1]+1.3
        tm=np.interp(sb,p[:,1],p[:,0])
        pred=[];gdiff=[]
        for dj in [0,1]:
            for dk in [0,1]:
                a1=p[k[r]+dk,0]
                a_mid=ticks(sa,a1,p[:,0],y[:,8],1/8,1)
                gdiff.append(abs(a_mid-ticks(sa,a1,p[:,0],y[:,8],1/8,1.e4)))
                pred.append(abs((p[j[r]+dj,0]+tm)/2-a_mid))
        w.writerow([i,r+1,max(pred),max(gdiff),np.diff(p[:,0]).max()*8])
