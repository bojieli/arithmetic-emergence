import emit
from emit import *
from weights import weight
orig=emit.V
def adjusted(n,p,q,old=False):
 return scale(orig(n,p,q,old),sqrt(weight(n,p,1)*weight(n,q,1)))
import inspect
exec(inspect.getsource(run).replace("return [err,", "return [sc,length(div(d,new))/length(d),err,"),emit.__dict__)
run=emit.run
for i,ds in enumerate(sample()):
 for n in (4,16,64):
  emit.V=orig
  old=run(n,ds,.21)
  emit.V=adjusted
  x=run(n,ds,.21)
  print(i,n,*x[2:],x[1]/old[0],old[1]/old[0],x[1]/old[1])
