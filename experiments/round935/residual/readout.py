records=[]
for j in range(2):
 q=subprocess.check_output(['./scatter',str(L),str(h),str(dt),str(T),str(D),str(code)],input=idx.astype('i').tobytes()+np.bincount(cl).astype('i').tobytes()+pre[0]+pre[j])
 z=np.frombuffer(q,'d').reshape(T+1,-1)
 R,Z=z[:,:-3].reshape(T+1,2,65)[:,:,cl].transpose(1,0,2)
 C,U,V=z[:,-3:].T
 def phase(q):
  w=mode(q)
  return np.r_[0,np.cumsum(np.angle((w[:-1].conj()*w[1:]).sum(1)))]
 ref=phase(R);obs=phase(R+Z+(C+U+V)[:,None])
 records.append([CubicSpline(ref,t,extrapolate=False)(obs)-t,ref,obs,C,U,V])
np.savez_compressed(f'scalar{code}_{D}_{h}_{dt}.npz',t=t,x=records)
