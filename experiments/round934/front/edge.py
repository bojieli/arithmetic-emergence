from acoustic import *
# conjugation partner at zone edge. test residual and overlap
for tag in ['tour','pal','cube']:
 k=np.pi/period
 w,g,wt,err,i,v=lowest(tag,k)
 op,group,pre,m=matrices(tag,k)
 a=data(tag)[0]
 x=np.arange(len(a))[:,None]
 phase=np.exp(-2j*np.pi*x/len(a))
 u=(phase*np.conj(v.reshape(len(a),-1))).ravel()
 print(tag,w,g,err,np.linalg.norm(op(u)-w*w*u),group(u)/w,abs(np.vdot(u,v)),i,flush=True)
