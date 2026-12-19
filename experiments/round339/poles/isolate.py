from derive import *
print('n variant slope_skew independent_skew ax1 ax2 ax3 xy xz yz')
for n in (16,32,64,128):
 c,X=geo(n)
 for variant in ('full','nocurl','raw','nofilter','nobox','flatprop','lorentz','match','matchF','matchpoly'):
  d=elastic(n,1,X,variant=variant)
  x=parts(n,X,d)
  Z=anti(add(x[1],x[2]))
  print(n,variant,*['%.10g'%y for y in [skewsize(x[0]),maxabs(Z),*(Z[i][j]for i in I for j in I if i<j)]])
