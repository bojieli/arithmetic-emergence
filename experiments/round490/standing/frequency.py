# Estimate signed carrier from transverse projection with raw stride 10. Alias convention explicit.
from score import *
for name in ['stand','ell001','ell01','ell05','rotate','odd','native','neutral','neutral01']:
    f=Path('data/'+name+'.txt')
    if not f.exists():continue
    y=read(f)
    print(name)
    for j in [0,2]:
        # x-projected lowest radial mode for j_y=1 from R470
        A=y[:,17+2*j]+1j*y[:,18+2*j]
        print('z',j,'positive/negative side alias assuming true |frequency| in [.35,.45]')
        for t in range(0,int(y[-1,0])-9999,10000):
            z=A[(y[:,0]>=t)&(y[:,0]<t+10000)]
            F=np.abs(np.fft.fft(z*np.hanning(len(z)),n=16384))
            om=np.fft.fftfreq(len(F),10)*2*np.pi
            valid=(om>.178)&(om<.278)
            ip=np.argmax(F*valid);im=np.argmax(F*valid[::-1])
            print(t,'%.6f %.6f %.5g %.5g'%(2*np.pi/10-om[ip],2*np.pi/10+om[im],F[ip],F[im]))
