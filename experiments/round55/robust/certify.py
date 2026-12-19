"""Exact rational enclosures for the contraction argument in report.md."""
from fractions import Fraction as Q
from functools import lru_cache
@lru_cache(None)
def series(x):
 x=abs(x)
 assert Q('.11')<x<2
 z=(x-1)/(x+1)
 N=105
 assert 2*abs(z)**(2*N+1)/((2*N+1)*(1-z*z))<Q('1e-20')
 return 2*sum(z**(2*j+1)/(2*j+1) for j in range(N))
def mixed(x,a,s,der=False):
 def f(t):return series(t) if der else t*series(t)
 return f(x+a+s)-f(x+a)-f(x+s)+f(x)
x=Q('.87306967156727');y=Q('-.60389365199177')
a,b=Q('.01'),Q('.02')
for s in [1,-1]:
 assert abs(mixed(x,a,s)+mixed(y,b,s))+Q('16e-20')<Q('1e-14')
for z,A,s,c in [(x,a,1,'-.0060641'),(x,a,-1,'-.0934488'),(y,b,1,'.0829374'),(y,b,-1,'.0211312')]:
 assert abs(mixed(z,A,s,True)-Q(c))+Q('4e-20')<Q('1e-7')
assert Q('.09344')*Q('.08293')-Q('.00607')*Q('.02114')>Q('.0075')
assert Q('.105')/Q('.0075')<=14
assert 14*80*Q('1e-6')<Q('.002')
print('residual < 1e-14, inverse norm < 14, contraction < .002')
