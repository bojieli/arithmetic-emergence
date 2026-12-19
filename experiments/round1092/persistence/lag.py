from pathlib import Path
exec(Path('causal.py').read_text().split('def metrics')[0])
rows=[]
for r in csv.DictReader(open('pairs.csv')):
 family,case,h,dt=[r[k] for k in ('family','case','h','dt')]
 def load(k):return np.load(f'compact/{family}_{k}_{case}_900_{h}_{dt}.npz')['data']
 a,b=load('rest'),load('motion')
 for j in range(2):
  q,p=a[j,2],b[j,2];x=b[j,0]
  for n in [11,21,41]:
   v=causal_speed(x,n)
   tau=np.r_[0,np.cumsum(np.sqrt(1-v*v))]
   path=np.r_[0,np.cumsum(v)];path+=x[200]-path[200]
   k=gradient(q[:201],201)[0]*v/np.sqrt(1-v*v)
   d=np.r_[0,k]*(x-path)
   y=p-np.interp(tau,np.arange(901),q)
   delta=lambda z:1e6*(z[300:]-z[200:-100])/(q[300:]-q[200:-100])
   old=delta(y);new=delta(y+d)
   rms=lambda x:np.mean(x*x)**.5
   row=dict(family=family,case=case,h=h,dt=dt,track=['peak','centroid'][j],history=n,oldmax=max(abs(old)),newmax=max(abs(new)),oldrms=rms(old),newrms=rms(new),maxdx=max(abs(x[200:]-path[200:])),usable=r['usable'])
   rows.append(row)
   if n==21: print(*[row[k] for k in ('family','case','h','dt','track')],*[round(row[k],3) for k in ('oldmax','newmax','oldrms','newrms','maxdx')])
with open('lag.csv','w') as f:
 w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
