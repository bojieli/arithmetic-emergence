"""Which half-interval constraints obstruct any coefficient? Post-hoc diagnostic."""
from score import *
from scipy.optimize import linprog
def certificate(q,d,dt):
 a=read(refpath(q,dt))[0];z=read(moving(q,d,dt))[0]
 U=proj(a,z)
 R=half(d,U)
 assert R['meanClear']
 L=R['cap']/2
 I=np.arange(880,961)
 Y=np.vstack((U[450]-L*e0,U[I]-U[450]-L*e0))
 times=np.r_[450,I]
 # Minimize the worst excess among 1st and each of the last 81 2nd intervals.
 sol=linprog([0.,1.],A_ub=np.c_[Y[:,1],-np.ones(len(Y))],b_ub=-Y[:,0],bounds=[(None,None),(None,None)],method='highs')
 if sol.status==3:return None
 assert sol.success
 w=-sol.ineqlin.marginals
 ids=np.flatnonzero(w>1e-10)
 assert abs(w.sum()-1)<1e-8 and abs(w@Y[:,1])<1e-7 and abs(w@Y[:,0]-sol.fun)<1e-6
 i,k=ids
 return dict(q=q,d=d,dt=dt,t0=times[i],t1=times[k],a0=Y[i,0],a1=Y[k,0],h0=Y[i,1],h1=Y[k,1],weight1=w[k],minimax=sol.fun,c=sol.x[0])
if __name__=='__main__':
 rows=[]
 for r in csv.DictReader(open('main.csv')):
    out=certificate(r['q'],int(r['d']),float(r['dt']))
    if out:
        rows.append(out);print(out['q'],out['d'],out['dt'],out['t0'],out['t1'],round(out['weight1'],6),round(out['minimax'],6))
 if rows:
    with open('certificates.csv','w') as fp:
        wr=csv.DictWriter(fp,fieldnames=rows[0]);wr.writeheader();wr.writerows(rows)
