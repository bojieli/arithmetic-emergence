from core import *
rows=[];grid=[]
for a,W in cases():
 print(a,W,flush=True)
 s,l=timing(a,W,56)
 r,h=timing(a,W,72)
 rows.extend(r)
 np.savez_compressed(f'data/{a}_{W}.npz',**h)
 grid.append(dict(a=a,W=W,signals=max(abs(h[k]-l[k]).max() for k in h),ages=max(abs(u[k]-v[k]) for u,v in zip(r,s) for k in ['err1','err2']),rates=max(abs(u[k]-v[k]) for u,v in zip(r,s) for k in ['light','heavy','gap'])))
save('scores',rows);save('grid',grid)
