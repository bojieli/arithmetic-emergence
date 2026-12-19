"""Diagnostic using only finite-radius outputs from R983. No field evolution."""
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.integrate import simpson,cumulative_simpson
import sys
base=Path('../../round983/energy')
sys.path.insert(0,str(base))
from sumrule import launchenergy
L0=96/.712768189823743
def one(tag,radius):
 data=np.load(base/f'charge{tag}_0.5_0.04.npz')
 E=launchenergy(tag,.2)
 q=data['q'][:,(radius-150)//50]
 u=np.arange(len(q))*.2-radius
 qp=CubicSpline(u,q)(u,1)
 L=cumulative_simpson(qp**2,x=u,initial=0)
 B=0*u
 for k in range(3):
    B+=u**(2-k)*[1,-2,1][k]*cumulative_simpson((u**k)*qp**2,x=u,initial=0)
 # Source impulse H and waveform agree only asymptotically
 for wgt,I in zip([150,300,450,600],data['imp']):
    J=simpson(I,dx=1)
    x=(u-225)/wgt
    m=(x>=-1e-12)&(x<=1+1e-12)
    v=x[m]
    p=30*v*v*(1-v)**2/wgt
    p2=60*(1-6*v+6*v*v)/wgt**3
    def av(z,w=p):return simpson(w*z[m],x=u[m])
    lp=av(L)
    part=av(B,p2)/2
    qq=av(q)
    assert abs(lp-part)<1.e-9 and abs(av(np.ones(len(q)))-1)<5e-11
    # If scalar exterior is free outside radius r, then B_inside-Bideal_inside
    # is bounded by E*r² times 16/3, and lies in [-16/3,1]*E*r²
    bound=10/np.sqrt(3)*(1+16/3)*(radius/wgt)**2
    var=np.sqrt(max(av(q*q)-qq**2,0))
    assert var<=(np.sqrt(wgt*(L[m][-1]-L[m][0]))+.0000001)/2
    yield [tag,radius,wgt,E,J,qq,lp,L[-1]-lp,(E-J-lp)*1e6/E,(E-qq-lp)*1e6/E,var,bound,abs(lp-part)]
if __name__=='__main__':
 print('tag R W E source waveform weighted_loss extra_loss source_res_ppm shell_res_ppm shell_std conditional_bound outgoing_moment_error')
 for tag in ('weak','mixed','pure'):
    for r in (150,300):
        for a in one(tag,r):print(*[format(y,'.10g') if isinstance(y,float) else str(y) for y in a])
