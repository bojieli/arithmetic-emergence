from fractions import Fraction as F
m=3424
assert (1+F(81,19)*F(2,m))**4<F(101,100)
# f_s=2/m on odd s, 1 at zero, 0 on other even s.
# c_j=1/m plus 1/m at j=0, minus 1/m at j=m/2.
a=[F(1+(j==0)-(j==m//2),m) for j in range(m)]
assert sum(a)==1 and min(a)==0 and max(min(j,m-j) for j,v in enumerate(a) if v)==1711
print('even-order witness verified')
