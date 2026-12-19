"""Reconstruct normalized histogram(s) from a detector-by-time CSV. No detector labels required."""
from pathlib import Path
import numpy as np
import argparse
def recover(records, robust=False, width=0):
    n,s=records.shape
    assert n in (125,625) and s in (49,81) and np.isfinite(records).all()
    assert s==81 or not robust
    assert 0<=width<4
    path=Path(__file__).parent/f'w{n}_{2*(s-1)}_2_{int(robust)}.txt'
    weights=np.loadtxt(path)/1e18
    coeff=(records-records[:,0,None])@weights.T
    if np.any(coeff[:,0]<=0):raise ValueError('Expected positive gains and effective impulse')
    ranks=np.array([10,14 if n==125 else 16])
    omega=np.sqrt([(15-np.sqrt(5)-np.sqrt(70+2*np.sqrt(5)))/32,(5-np.sqrt(5))/16])
    return coeff[:,1:]/coeff[:,0,None]/ranks/np.sinc(omega*width/(2*np.pi))
if __name__=='__main__':
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('csv');a.add_argument('output');a.add_argument('--robust',action='store_true')
    a.add_argument('--width',type=float,default=0)
    args=a.parse_args()
    x=recover(np.loadtxt(args.csv,delimiter=','),args.robust,args.width)
    np.savetxt(args.output,np.sort(x,axis=0),delimiter=',')
