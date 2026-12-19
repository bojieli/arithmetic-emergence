import csv,numpy as np
from measure import load
from scipy.interpolate import PchipInterpolator
refs={'moving':'rest','timem':'timer','finem':'finer','widem':'wider','symm':'symr','tm':'tr','match':'rest','widematch':'wider','timematch':'timer','tmatch':'tr','amp2':'symr','ax2':'symr','iso2':'symr','ax3':'tr','iso3':'tr','freem':'freer'}
rows=list(csv.DictReader(open('measure.csv')))
assert len(rows)==48 and len({(r['name'],r['mode']) for r in rows})==48
for r in rows:
 n=r['name'];m=int(r['mode'])
 p,t=load(refs[n],m);q,s=load(n,m)
 y=PchipInterpolator(p,t)(q)
 # Independent threshold verification by running extremes of corrected age differences
 a,b=map(int,[r['start'],r['end']]);E=float(r['worst'])*1e-6
 assert s[b]-s[a]>=1000
 assert abs(abs((y[b]-y[a])/(s[b]-s[a])-1)-E)<1e-12
 starts=np.searchsorted(s,s-1000,'right')-1
 use=np.flatnonzero(starts>=2000)
 for sign in [-1,1]:
  d=(y-s)*sign-E*s
  assert np.max(d[use]-np.minimum.accumulate(d[2000:])[starts[use]-2000])<1e-8
 if r['outer']=='moving':p,t,q,s=q,s,p,t
 a,b,i,j=map(int,[r[k] for k in ['a','b','i','j']])
 assert p[a]<=q[i]<q[j]<=p[b]
 A=t[b]-t[a];B=s[j]-s[i]
 assert min(A,B)>=1000 and abs((B-A)/(A+B)*1e6-float(r['lower']))<1e-7
print('Confirmed 48 maxima and phase nesting witnesses.')
