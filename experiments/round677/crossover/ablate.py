from wave import *
import inspect
from scipy.optimize import brentq
code=inspect.getsource(rates)
for tag,variant in [('flat',code.replace('Z[2]+=a*Y**2-k*k','Z[2]+=a*(1 if j==-1 else Y**2)-k*k').replace('nu=k*k-a*Y[-1]**2','nu=k*k-a*(1 if j==-1 else Y[-1]**2)')),('direct',code.replace('for t in X for l in A','for t in ([2] if j==-1 else X) for l in A'))]:
 exec(variant.replace('def rates','def variant'))
 for i in range(3):
  def gap(w):
   x,y,_=variant(w,branch=i)
   return np.log(x/y)
  grid=np.arange(.409,.41551,.00025)
  g=[gap(w) for w in grid]
  roots=[brentq(gap,a,b) for a,b,ga,gb in zip(grid,grid[1:],g,g[1:]) if ga*gb<0]
  print(tag,i,'cross',roots,'at .414',variant(.414,branch=i))
