from finite import *
def start(job):
 f,c,mode,N=job
 data=np.load(glob.glob('../../round494/moving/rawm0.394*_'+str(int(f=='pure'))+'.npz')[0])
 L=400
 X,r,w=data['A'][:L,:2*N+1],data['r'][:L],float(data['w'])
 F=np.array([0]+[j for j in range(1,N+1) for _ in range(2)])[None,:,None]**2
 Q=2*w*(r[1]-r[0])*np.sum(weights*F*X**2*r[:,None,None]**2)
 X,w,_=solve(X,r,w,1,Q);wbase=w
 v=.435
 if mode=='dilate':
  b=c**2;tmp=X.copy();tmp[:,0]-=1
  X=CubicSpline(r,tmp,axis=0)(r/b)/b**1.5
  X[:,0]*=b**(-.5);X[:,0]+=1;w=.415-(.415-w)/b**2
 try:
  X,w,it=solve(X,r,w,c*c,Q)
  Y,w2,it=solve(X,r,w,c*c+(c*c-1)*v*v/(1-v*v)/3,Q)
  print(*job,wbase,w,w2,(w/wbase-1)*1e6,(w2/w-1)*1e6,np.max(abs(X[:,3:])),flush=True)
 except Exception as exc:print('failed',job,str(exc),flush=True)
if __name__=='__main__':
 from concurrent.futures import ProcessPoolExecutor
 with ProcessPoolExecutor(3) as p:list(p.map(start,[(f,1.08,m,N) for f in ('mixed','pure') for m in ('dilate','cold') for N in (3,4)]))
