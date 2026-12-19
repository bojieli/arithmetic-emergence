from pathlib import Path
exec(Path('../../round666/window/poles.py').read_text().split('\nexec(s)')[0])
s=s.replace("f'core_", "f'../../round666/window/core_")
s=s[:s.index('  np.savez_compressed')]+'''
  # Full source for the massless mode of the transformed radial equation
  f=np.zeros((len(jj),len(r)),complex)
  for j in jj:
   for t in A:
    if -j-t in A:
     # mean Hessian force, using M transpose in each channel
     f[j+N]+=np.mean(xx[:,j+N]*((A[t]*A[-j-t])@mat(-j).T)/2,axis=1)
     f[j+N]+=np.mean((A[-j-t]@mat(-j-t).T)*A[t]*xx[:,j+N],axis=1)
  B=A.copy()
  B[0]=A[0]-1
  t1=2*np.mean(xx[:,N+1]*(A[-1]@mat(-1).T),axis=1)
  t2=2*np.mean(xx[:,N+2]*(A[-2]@mat(-2).T),axis=1)
  t3=np.mean(xx[:,N+2]*(((A[-1]**2)@mat(-2).T)/2+(A[-1]@mat(-1).T)*A[-1]),axis=1)
  np.savez_compressed(f'terms_{w}_{ratio}.npz',f=f,z=z,F=F,r=r,x=xx[:,N+2],x1=xx[:,N+1],x0=xx[:,N],t1=t1,t2=t2,t3=t3)
'''
exec(s)
if __name__=='__main__':
 from concurrent.futures import ProcessPoolExecutor
 jobs=[(w,1,R,4,r) for w,R,ratios in [(.407,500,[2.89762]),(.414,500,[2.78015,2.80232]),(.415,1000,[2.751714,2.761292]),(.4154,1200,[2.738898,2.742531])] for r in ratios]
 with ProcessPoolExecutor(2) as pool:list(pool.map(solve_case,jobs))
