import numpy as np,glob,csv
from scipy.interpolate import CubicSpline
ref=np.load('templates.npz')
interp=CubicSpline(ref['freq'],ref['A'],extrapolate=False)
rows=[]
for f in sorted(glob.glob('feature_*.npz')):
    d=np.load(f)
    for i,t in enumerate(d['t']):
        w=d['w'][i]
        template=interp(w)
        co=np.stack([d['a'][i],d['b'][i]],axis=1)
        delta=np.linalg.norm(co-template,axis=0)/np.linalg.norm(template,axis=0)
        phase=np.angle(np.sum(template.conj()*co,axis=0))
        row=dict(name=f[8:-4],t=t,w=w,d1=delta[0],d2=delta[1],phase2=phase[1])
        row.update(dict(zip('r1 r2 e50 sd50 e200 flux work err amp'.split(),d['y'][i])))
        row['pass']=row['r1']<.05 and row['e50']>=.25 and delta.max()<.1
        rows.append(row)
        if i in [0,len(d['t'])-1]:
            print(row['name'],t,*('%.5g'%row[k] for k in 'w r1 r2 d1 d2 phase2 e50 flux err'.split()),int(row['pass']))
with open('results.csv','w') as f:
    o=csv.DictWriter(f,fieldnames=list(rows[0]));o.writeheader();o.writerows(rows)
