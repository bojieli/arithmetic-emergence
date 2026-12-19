from collections import defaultdict
import numpy as np,csv,sys
path=sys.argv[1] if len(sys.argv)>1 else 'holdout.csv'
r=list(csv.DictReader(open(path)))
if not r:exit()
names=['sqrt','fourth','linear','exp','reciprocal']
for typ in ['free','anchor','two']:
 print(typ,'rms winner count in order',*names,'; sqrt min/max rms then fourth min/max rms')
 def summary(label,sel):
    d=defaultdict(list)
    for z in r:
        if sel(z):d[tuple(z[k]for k in ['clock','tracker','lo','hi'])].append([float(z[n+'_'+typ])for n in names])
    err=np.array(list(d.values()))
    rms=np.sqrt(np.mean(err**2,axis=1))
    print(label,len(rms),np.bincount(rms.argmin(axis=1),minlength=5),np.round([rms[:,0].min(),rms[:,0].max(),rms[:,1].min(),rms[:,1].max()],7),'pass count',np.sum(np.max(abs(err),axis=1)<.003,axis=0))
 summary('all',lambda z:True)
 for tr in ['primary','charge','mass','mid']:
    summary(tr,lambda z:z['tracker']==tr)
 for c in ['causal','hilbert','raw']:
    summary(c,lambda z:z['clock']==c)
print('40–200 measured v and r, anchored sqrt fourth linear, causal only')
for z in r:
 if z['clock']=='causal' and z['lo']=='40' and z['hi']=='200':
    print(z['mode'],z['tracker'],*(f"{float(z[k]):.7f}"for k in ['v','r','sqrt_anchor','fourth_anchor','linear_anchor']))
print('empirical anchored sqrt forecast error decomposition')
for z in r:
 if z['clock']=='causal' and z['lo']=='40' and z['hi']=='200' and z['tracker']=='primary':
    g=next(q for q in csv.DictReader(open('forecast.csv'))if float(q['k'])==float(z['mode']) and q['clock']=='causal' and q['source']=='empirical')
    exact=float(z['sqrt_anchor'])
    full=float(g['sqrt_anchor'])-float(z['r'])
    print(z['mode'],full,exact,full-exact)
