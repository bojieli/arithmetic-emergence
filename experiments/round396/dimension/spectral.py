import numpy as np
rng=np.random.default_rng(396)
def symbol(n):
 k=2*np.pi*np.fft.fftfreq(n)
 M=sum(a*(1-np.cos(j*k)) for a,j in zip([73920,13860,-9240,-2464,2016,264,-231],[1,4,6,9,11,14,16]))/312500
 v=4*np.sin(2.5*k)**2
 return M+v/25+v*v/300
scales=2.**np.arange(5,12)
def axis(L,w=0):
 return (np.exp(-scales[:,None]*symbol(L))*(1-np.cos(2*np.pi*np.fft.fftfreq(L)) if w else 1)).mean(1)
def detect(trace):
 return -2*np.log2(trace[1:]/trace[:-1])
for d in range(2,6):
 for kind in ['standard','compact','dipole']:
    c=axis(4096)**(d-1)*axis(24 if kind=='compact' else 4096,kind=='dipole')
    ans=detect(c*10**rng.uniform(-4,4))
    print(d,kind,'dimension',ans,'C512',c[4])
    if kind=='standard':assert abs(ans[2:5]-d).max()<.01
# Exact physical trace by explicit Fourier time evolution for 2D and 3D.
for d,N in [(2,240),(3,60)]:
 a=symbol(N)
 b=a
 for _ in range(d-1):b=b[...,None]+a
 freq=np.sqrt(b.flatten())
 times=np.arange(0,451,dtype=float)
 vel=np.array([np.cos(t*freq).mean() for t in times])
 vel[1:]*=2
 s=scales[:5,None]
 avg=(np.exp(-times**2/(4*s))@vel)/np.sqrt(4*np.pi*s[:,0])
 expected=axis(N)[:5]**d
 print('direct',d,N,'max relative',max(abs(avg/expected-1)),'apparent d',detect(avg))
 assert max(abs(avg/expected-1))<1e-7
