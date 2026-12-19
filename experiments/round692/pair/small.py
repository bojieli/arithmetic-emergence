from static import *
import subprocess
from concurrent.futures import ThreadPoolExecutor
s=Path('evolve.cpp').read_text().replace("out[i++]=x[5][5];out[i++]=x[6][5];","for(int k:{160,161}){double v=0;for(int a=0;a<5;a++)v+=.4*x[a][k];out[i++]=(v+2*x[5][k]+x[6][k])/5;}")
Path('alternate.cpp').write_text(s)
subprocess.run('clang++ -mcpu=native -O3 -ffast-math -std=c++17 alternate.cpp -o alternate',shell=True,check=True)
X=np.mean([np.fromfile(f's_{q}.bin','d').reshape(2,7,-1) for q in [.002,-.002]],axis=0)
A=np.fft.fft(X[0,:5],axis=0)[2]/5
z=2*A*np.exp(8j*np.pi*np.arange(5)[:,None]/5)
def trial(q):
    u=X.copy()
    u[0,:5]+=q*z.real
    u[1,:5]+=.604*q*z.imag
    with open(f'small{q}.raw','wb') as out:
        subprocess.run(['./alternate','.1','400000',str(sorted(h1)[1])],input=u.tobytes(),stdout=out,check=True)
with ThreadPoolExecutor(2) as p:list(p.map(trial,[.0001,-.0001]))
