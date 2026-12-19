from journey import *
import subprocess
original=subprocess.check_output
def override(args,**kw):
 args[0]='./single';return original(args,**kw)
subprocess.check_output=override
from lock import dip
w=float(sys.argv[1])
for L in [1300,800]:
 dispatch(w,L,.05,700,.02,160,dip,'dipbox',tail=120)
