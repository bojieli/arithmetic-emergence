"""Compare symmetric axis to R675 and rotated ± dipole to each other."""
from argparse import ArgumentParser
import numpy as np
from score import load,derived

parser=ArgumentParser()
parser.add_argument('axis')
parser.add_argument('plus')
parser.add_argument('minus')
parser.add_argument('--reference',default='../../round675/open/pilot.txt')
parser.add_argument('--rot')
parser.add_argument('--Taxis',type=int,default=1500)
parser.add_argument('--Tpair',type=int,default=1500)
a=parser.parse_args()

def read(name,t):
    x=load(name)
    assert x[-1,0]>=t and t%50==0
    return x[:t//50+1]

def check(label,x,y,atol=1e-10):
    np.testing.assert_allclose(x,y,rtol=1e-7,atol=atol)
    print(label,'max absolute error',np.max(np.abs(x-y)))

axis=read(a.axis,a.Taxis)
ref=np.loadtxt(a.reference,ndmin=2)
check('R675 through t%d'%a.Taxis,axis[:,:8],ref[:len(axis),:8])
check('axis mirror moments',axis[:,[8,9,10,14,15,16,18,19,20,21]],0,1e-7)
check('axis odd power',axis[:,17],0,1e-18)
check('axis signed probes',axis[:,5],axis[:,22])
plus,minus=map(lambda p: read(p,a.Tpair),[a.plus,a.minus])
inv=minus.copy()
inv[:,[8,9,10,18,19,20,21]]*=-1
inv[:,[5,22]]=minus[:,[22,5]]
check('inversion through t%d'%a.Tpair,plus[:,:23],inv[:,:23],1e-8)
check('signed probes',plus[:,5],minus[:,22])
assert np.all(abs(plus[0,14:17])>1) and plus[0,17]>1e-5
assert abs(derived(plus)[0,9])>1e-7
for x in (axis,plus,minus):
    check('quadrupole identity',x[:,6],(x[:,11]-x[:,12])/x[:,11:14].sum(1))
if a.rot:
    rot=read(a.rot,a.Tpair)
    check('rotated odd power',rot[:,17],0,1e-18)
    print('relative energy change',plus[0,3]/rot[0,3]-1)
