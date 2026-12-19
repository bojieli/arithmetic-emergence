from invert import *
q=np.load('blind.npz');cal=np.load('cal.npz');kind='variance'
for mode,sl,r,l in modes():
 if mode not in ['diff2','diff3','diff4','diff8','diff16','inner3','outer3','pair1000']:continue
 amps=[];rates=[]
 for j in range(5):
    w=q[kind][...,j]
    def est(u):
        S,D,y,*_=inv(cal[kind],u,sl,r,l)
        return np.array([(S-D).real,(S-D).imag,(S+D).real,(S+D).imag,y])
    h=1e-10
    J=[]
    for n in range(w[sl,r].size):
        x=np.zeros_like(w);v=np.zeros_like(w[sl,r]);v.flat[n]=h;x[sl,r]=v
        J.append((est(w+x)-est(w-x))/(2*h))
    A=np.array(J)
    amps.append(max(np.linalg.norm(A[:,:2]),np.linalg.norm(A[:,2:4])))
    rates.append(np.linalg.norm(A[:,4]))
 print(mode,'worst linearized RMS amplitude,ppm at iid 1e-8 scalar error per frame and mode',max(amps)*1e-8,max(rates)*1e-8)
