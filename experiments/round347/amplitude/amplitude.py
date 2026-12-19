from robust import *
from scipy.fft import dct
def cosine(M):
 N=M.shape[1]-1
 Q=dct(M,type=1,axis=1)/N
 Q[:,[0,-1]]*=.5
 return Q
def shifts(M,sw=False):return M[::(-1 if sw else 1)].reshape(-1,M.shape[-1])
def box(A,B,unknown=True):
 # Independent cosine moments. A has gain ratio in [0,1], B fixed.
 nr,m=A.shape
 if unknown:
  L=scaled(A,0.)
  C=np.c_[L,A,-B]
  E=np.zeros((2,3*m+1));E[0,0]=E[0,m]=E[1,2*m]=1.
  U=np.zeros((4*(m-1),3*m+1))
  idx=np.arange(m-1)
  for j in range(4):
   rows=j*(m-1)+idx;offset=m*(j//2)
   U[rows,offset]=-1
   U[rows,offset+idx+1]=1 if j%2 else -1
  z=[(0.,1.)]+[(None,None)]*(m-1)
  bounds=z+z+[(1,1)]+[(-1,1)]*(m-1)+[(0,None)]
 else:
  C=np.c_[A,-B];E=np.zeros((1,2*m+1));E[0,0]=1.
  U=np.zeros((0,2*m+1));bounds=([(1,1)]+[(-1,1)]*(m-1))*2+[(0,None)]
 C=np.r_[C,-C]
 U=np.r_[np.c_[C,-np.ones(len(C))],U]
 for tol in (1.e-9,1.e-8,1.e-7):
  ans=linprog(np.r_[np.zeros(C.shape[1]),1.],A_ub=U,b_ub=np.zeros(len(U)),A_eq=E,b_eq=np.ones(len(E)),bounds=bounds,method='highs',options={'primal_feasibility_tolerance':tol,'dual_feasibility_tolerance':tol,'time_limit':5.})
  if ans.success:break
 if not ans.success:raise ValueError(ans.message)
 w=-ans.ineqlin.marginals[:2*nr]
 w=w[:nr]-w[nr:]
 return w/max(1,np.sum(abs(w))),float(ans.fun)
def approx(q):return float(q[0]-np.sum(abs(q[1:])))
def search(N):
 k=np.arange(N+1)*2/N;t=np.arange(65)/2
 R=responses('01234',k,t,False)
 A=cosine(sysmat(R,k,False,False));D={}
 for j,tag in enumerate(tags):
  if tag=='01234':continue
  M=responses(tag,k,t,False)
  for sw in (0,1):
   B=cosine(sysmat(M,k,sw,False))
   for rev,(X,Y) in enumerate(((A,B),(B,A),(A,B))):
    un=rev!=2
    if un:X,Y=scaled(X,.5),scaled(Y,.5)
    w,s=box(X,Y,un)
    L=approx(w@X)
    if un:L=min(L,approx(w@scaled(X,0)))
    L+=approx(-w@Y)
    D[f'{rev}/{tag}/{sw}']=dict(w=sparse(w),grid=L,lp=s)
  if j%4==0:print(j,tag,min(v['grid'] for v in D.values()),flush=True)
 print('bottom',sorted((v['grid'],t) for t,v in D.items())[:5],flush=True)
 return D
if __name__=='__main__':Path('weights.json').write_text(json.dumps(search(48)))
