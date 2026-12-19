from fractions import Fraction as F
from math import factorial
import numpy as np
data=np.load('scan.npy')
den=25**12*factorial(24)
weights=[den//(25**d*factorial(2*d)) for d in range(13)]
target=int('1234',5)
bound=F(3,2)*F(336,25)**13/factorial(26)
maximum=0;smallest=den
for i,line in enumerate(open('coeff.txt')):
 j,*vals=map(int,line.split());assert j==i
 sig=[sum(w*vals[10*d+k]for d,w in enumerate(weights))for k in range(10)]
 maximum=max(maximum,max(abs(sig[k]/den-data[i,0,2+k//5,k%5])for k in range(10)))
 err=max(abs(sig[5*h+z]+sig[5*h+(2-2*h-z)%5])for h in range(2)for z in range(5))
 if j==target:assert err==0
 else:smallest=min(smallest,err)
assert i==624
margin=F(smallest,2*den)-bound
print('remainder bound, Fourier discrepancy, minimum non-target residual lower bound',float(bound),maximum,float(margin))
assert maximum<2e-11 and margin>F(75,10**7)
