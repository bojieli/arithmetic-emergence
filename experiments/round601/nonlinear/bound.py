from math import ceil,log10
for d in (14,34):
    D=(4*11)**d
    Delta=11**(3*(d-1))
    denom=D*Delta
    B=200*33*(4*11)**(d-1)*Delta
    print('levels',d,'lower bound 10^-',ceil(log10(denom)+31*log10(B)))
