# summary of radial evolutions: ev_*.txt -> evsum.txt
import glob,numpy as np
for f in sorted(glob.glob('ev_*.txt')):
    src=open(f).readline().strip()
    try:a=np.loadtxt(f)
    except Exception as e:print(f,'unreadable',e);continue
    if a.ndim<2 or len(a)<5:print(f,'short');continue
    t=a[:,0];E=a[:,1];J=a[:,2];J30=a[:,3];Y0=a[:,4];pm=a[:,6];fr=a[:,7]
    def at(tt):return Y0[np.argmin(abs(t-tt))]
    late=t>.5*t[-1]
    s='%s tmax=%g Edrift=%.1e J30/J: start %.3f end(mean late) %.3f | Y0: start %.4f t=375 %.4f 750 %.4f 1500 %.4f 3000 %.4f | late mean %.4f sd %.4f | psimax start %.4f late %.4f | corefreq late %.4f'%(f,t[-1],abs(E-E[1]).max()/abs(E[1]),J30[0]/J[0],J30[late].mean()/J[0],Y0[0],at(375),at(750),at(1500),at(3000),Y0[late].mean(),Y0[late].std(),pm[0],pm[late].mean(),np.median(fr[late]))
    if '_ir_d1_' in f:
        k=(t>50)&(Y0>.3);p=np.polyfit(t[k],Y0[k],1);s+=' | linear slope dY0/dt=%.4e (E/2=%.4e)'%(p[0],E[1]/2)
    if '_ir_d2_' in f:
        k=t>300;p=np.polyfit(np.log(t[k]),Y0[k],1);s+=' | log slope dY0/dln t=%.4e (E/2pi=%.4e)'%(p[0],E[1]/(2*np.pi))
    print(s)
