from pole import *
from scipy.optimize import brentq
for law in ['b','s']:
 d=np.loadtxt('../../round669/rotation/'+law+'pair_1e-05_.05.txt')
 norm=d[(d[:,0]>=1.e6)&(d[:,0]<2.e6),3].mean()
 print('preloss mean core',law,norm)
 # approximate interpolation to measured core norm
 a=case(law,Q=10.75);b=case(law,Q=11.2)
 q=round(10.75+(norm-a)*.45/(b-a),5)
 print('estimated Q',q)
 for h,N,L in [(.5,4,360),(.5,5,500),(.25,4,800)]:
    case(law,h,N,q)
    solve_pole((law,h,N,L,q))
