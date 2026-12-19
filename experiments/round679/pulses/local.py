from pathlib import Path
import numpy as np, csv
exec(Path('run.py').read_text().split('def run(')[0])
with open('local.csv','w') as f:
 out=csv.writer(f)
 out.writerow('cells D h dt sig replies peakA peakB out delay back radar true error'.split())
 for cells in (1,5):
    for sig in (10,0):
        for D,h,dt,replies in [(60,.25,.1,1),(60,.25,.05,1),(60,.125,.05,1),(45,.25,.1,1),(80,.25,.1,1),(60,.25,.1,0)]:
            args=[D,h,dt,440,220,20,.001,sig,replies,1e-5,0,cells]
            tag='local_'+'_'.join(map(str,[cells,sig,D,h,dt,replies]))
            y=trajectory(tag,args); p=phase(y)
            times=np.where(y[:,-1])[0]; vals=[]
            def turn(i,j):
                a,b,c=y[i-2:i+1,j]
                return i-1+.5*(a-c)/(a-2*b+c)
            def r(i,l):return np.interp(i,y[:,0],p[:,l])
            if len(times)==2:
                j,k=times
                b=turn(j,4);a=turn(k,1)
                sa=np.interp(p[0,0]+1.3,p[:,0],y[:,0]);sb=np.interp(p[j,1]+1.3,p[:,1],y[:,0])
                radar=.5*(r(b,1)+r(sb,1)-r(sa,0)-r(a,0))
                truth=.5*(r(b,1)+r(sb,1)-r(b,0)-r(sb,0))
                vals=[(b-sa)*dt,(sb-b)*dt,(a-sb)*dt,radar,truth,radar-truth]
            out.writerow([cells,D,h,dt,sig,replies,-y[:,1].min(),y[:,4].max(),*vals])
