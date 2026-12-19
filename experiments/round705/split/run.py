from concurrent.futures import ThreadPoolExecutor
import numpy as np,subprocess,sys
sys.path.insert(0,'../../round466/native')
from balance import coeff
from scipy.interpolate import CubicSpline
from theory import prediction
def prep(profile,h,outer=1140):
 r=np.arange(round(outer/h)+1)*h
 d=np.load(profile+'.npz')
 X,r0,w=d['X'],d['r'],float(d['w'])
 X[:,:,0]-=1
 M=CubicSpline(np.r_[-r0[0],r0],np.concatenate([X[:1],X]),axis=0)(np.minimum(r,r0[-1]))
 M[:,:,0]*=np.minimum(1,r0[-1]/np.maximum(1,r[:,None]))
 A=M@coeff(4).T
 z=np.arange(5)*4*np.pi/5
 u=A[:,:,0,None].real.copy()*np.ones(5);v=0*u
 for j in range(1,5):
    Q=A[:,:,j,None]*np.exp(1j*j*z)
    if j>=2:Q*=np.cos(.5*np.pi*np.clip((r-200)/80,0,1))[:,None,None]**2
    u+=2*Q.real;v+=2*j*w*Q.imag
 j=np.arange(25);x,z=j//5,j%5
 ids=np.stack([j,(j+5)%25,(j+20)%25,5*x+(z+x)%5,5*x+(z-x)%5],1)
 return ids.astype(np.int32).tobytes()+(u.reshape(-1,25)*r[:,None]).T.tobytes()+(v.reshape(-1,25)*r[:,None]).T.tobytes()
def measure(job):
 name,h,dt,w=job
 speed=float(name.lstrip('ABc'))
 q,gs,f,alpha=prediction(name,speed)
 raw=subprocess.check_output(['./test',str(h),str(dt),str(w),'25',str(speed)],input=prep(name,h))
 a=np.frombuffer(raw).reshape(-1,3,12)
 t=np.arange(len(a))*.5; mask=t>=640
 from scipy.integrate import cumulative_trapezoid
 rows=[]
 for k,R in enumerate([80,120,160]):
    D,z,E,S,P,H,F,X,V,Y,M,N=a[:,k].T
    op=lambda g:cumulative_trapezoid(g,t,initial=0)
    err=np.max(abs(P-P[0]-op(F-H)))/np.mean(E)
    def slope(C):
      return np.polyfit(t[mask],C[mask],1)[0]
    target=(M*(t-(260+w if w>0 else 0))+N/speed**2)/D
    v0,x0=np.linalg.lstsq(np.stack([target[mask],M[mask]/D[mask]],axis=1),(z/D)[mask],rcond=None)[0]
    rows.append(' '.join(map(str,job))+' '+str(R)+' '+' '.join('%.10g'%x for x in [alpha,q,E.mean(),S.mean(),P[0],op(F)[-1],op(H)[-1],P[-1],err,slope(z/D),slope(X),V[mask].mean(),np.sqrt((Y[mask]**2).mean()),v0,x0,np.ptp(E)/E.mean(),np.ptp(D)/D.mean()]))
 return rows
if __name__=='__main__':
 jobs=[(name,h,dt,w) for name in ['Ac0.9','A1.0','A1.1','B0.9','B1.0','B1.1','A0.9'] for h,dt,w in [(1,.0625,50),(1,.0625,-1),(1,.0625,100),(1,.03125,50),(.5,.03125,50)]]
 print('name h dt width R alpha Q Emean Smean P0 impulse shell P820 maxGap/E cenSlope shapeSlope tilt rmsShape cenFit intercept widthE widthD')
 with ThreadPoolExecutor(4) as p:
    for rows in p.map(measure,jobs):
        print(*rows,sep='\n',flush=True)
