from radiative import *
from pathlib import Path
import sys
def compute(q,n,eta,count):
    solver=matrix(q)
    data=[]
    for i in range(count+1):
        om=i*2*np.pi/n+1j*eta
        a=solver(om)
        print(q,n,eta,i,*np.stack([a.real,a.imag],axis=1).ravel(),flush=True)
        data.append(a)
    np.savez(f'freq_{q}_{n}_{eta}.npz',fr=data,n=n,eta=eta)
if __name__=='__main__':
    n,eta,count=6400,.0013,72
    for q in sys.argv[1:]:compute(q,n,eta,count)
