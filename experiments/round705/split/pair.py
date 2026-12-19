from run import *
def recoil(job):
 name,a=job
 c=float(name.lstrip('ABc'))
 alpha=prediction(name,c)[-1]
 raw=subprocess.check_output(['./pair','1','.0625','50','25',str(c),str(a)],input=prep(name,1,1540))
 d=np.frombuffer(raw).reshape(-1,3,12)
 t=np.arange(len(d))*.5; mask=t>=940
 D,z,E,S,P,H,F,X,V,Y,M,N=d[:,1].T
 def slope(x):return np.polyfit(t[mask],x[mask],1)[0]
 return [name,a,alpha*(1+a),slope(z/D),slope(X),V[mask].mean(),alpha*(1+a)/c**2,alpha*(810+510*a),X[-1],P[-1],np.trapezoid(F-H,t),np.ptp(E)/E.mean()]
print('name weight alpha cenSlope shapeSlope tilt tiltPred Xpred Xend P1120 FminusH widthE')
with ThreadPoolExecutor(4) as p:
 for row in p.map(recoil,[(name,a)for name in ['Ac0.9','A1.0','A1.1','B0.9','B1.0','B1.1'] for a in [-1,-2]]):
   print(*row,flush=True)
