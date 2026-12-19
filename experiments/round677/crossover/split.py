from wave import *
import inspect
from scipy.optimize import brentq
code=inspect.getsource(rates)
for name,variant in [('all',code),('via1',code.replace('for t in X for l in A','for t in ([1] if j==-1 else X) for l in A')),('via0',code.replace('for t in X for l in A','for t in ([0] if j==-1 else X) for l in A')),('direct',code.replace('for t in X for l in A','for t in ([2] if j==-1 else X) for l in A'))]:
 exec(variant.replace('def rates','def variant'))
 for i in range(3):
  for w in [.413,.414,.415]:print(name,i,w,variant(w,branch=i)[1])
