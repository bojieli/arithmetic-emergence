from math import log
lines=open('observed.txt').read().splitlines()
assert lines[:3]==['edges 0 0','matched 60 29160','edges 2 19440']
r=1+.04*(.2*log(84.79318771573914)-.8)
J=1+.20890894205034952*(1-1/64)
target=(.04*J)**6/r
print('linearized prediction',target)
for l in lines[3:]:
 _,a,g,n,x,y,d=l.split()
 if int(n)==6:
  print(a,g,float(d),float(d)/target-1)
  assert abs(float(d)/target-1)<(.001 if float(g) else 1e-7)
 if int(n)<6 and not float(g):assert abs(float(d))<1e-15
assert len(lines)==67
