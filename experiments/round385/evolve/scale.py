from pathlib import Path
import sys
s=Path('evolve.py').read_text()
s=s.replace(' dt=float',' q*=float(sys.argv[5]);p*=float(sys.argv[5])\n dt=float')
s=s.replace('    stats=[','''    def band(a):
        m=N//5
        freq=abs(fftfreq(m))
        z=fft(fft(a.reshape(m,5,m,5,5),axis=0),axis=2)
        return np.sum((abs(z)**2)*((freq[:,None]>.25)|(freq[None,:]>.25))[:,None,:,None,None])/m**2
    stats=[''').replace('/power.sum()]','/power.sum(),(band(q)+band(p))/power.sum(),float(sys.argv[5])]')
exec(s)
