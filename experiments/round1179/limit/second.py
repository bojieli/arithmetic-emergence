import nonlinear as m
import numpy as np
t=np.linspace(0,m.T,4097)
xr,vr,*_=m.solve(0,t,1e-13)
m.w0[:]=0
sup=lambda z:np.max(abs(z))
for ready in [False,True]:
 if ready:m.q0-=m.a
 print('prepared',ready,'Ω x v v_corrected q_min')
 errors=[]
 for om in [32,64,128,256,512]:
    x,v,dx,dv,q,w,*_=m.solve(om,t,1e-11)
    correction=m.G.T@((w@m.mi)*(m.G@x+m.bc))/om
    errors.append([sup(x-xr),sup(v-vr),sup(v-vr-correction)])
    print(om,*[f'{z:.7g}' for z in errors[-1]],q.min())
 p=np.log2(np.array(errors[2])/errors[4])/2
 print('powers',p)
 assert min(p[0],p[2])>1.7 and (p[1]>1.7 if ready else .8<p[1]<1.2)
