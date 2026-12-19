from math import prod
# All constants rounded conservatively using K0<.209 and |a_t−2|<.004.
m=[.1]
for t in range(3):
 x=m[-1]
 m.append((1.004 if t==0 else 2.004)*x+(m[-2] if t else 0)+.04*(.032*(6*6*1.209+16*6*.209)*x*x+x**5))
print('upper state',m)
assert all(x<y for x,y in zip(m[1:],[.11,.33,.78]))
M=[.1,.11,.33,.78]
delta=[.064*x for x in M]
lo=prod(1-x for x in delta);hi=prod(1+x for x in delta)
A=prod(1-x for x in delta[:2]);B=prod(1+x for x in delta[:2])
print('path factors',A,B,lo,hi)
print('ratios',2*lo/B,2*hi/A,hi/A)
assert 2*lo/B>1.8 and 2*hi/A<2.22 and hi/A<1.12
# Bound on the part other than transverse hops and unperturbed on-site factor.
# Four transverse coefficients, twice the W absolute row sum.
e=max(delta)
z=.04*(4*.209*(1+e)+4*(1.209+.209*e))
assert z<.24
print('z',z)
p=[.996,1.996,1.996,1.996]
q=[1.004,2.004,2.004,2.004]
L=sum(p[i]*p[j] for i in range(4) for j in range(i))*(1-e)**2-(3+3*.24*sum(q)+6*.24**2)*(1+e)**2
print('lower coefficient',L)
assert L>6.9
# Detector errors up to .1*rho^4 per normalized reading.
r2=(.04*.209)**2
print('perturbed ratios',(2*lo-.2)/(B+.2*r2),(2*hi+.2)/(A-.2*r2),(hi+.2)/(A-.2*r2))
assert (2*lo-.2)/(B+.2*r2)>1.5 and (2*hi+.2)/(A-.2*r2)<2.5 and (hi+.2)/(A-.2*r2)<1.5
