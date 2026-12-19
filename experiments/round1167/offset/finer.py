from transfer import *
import enclose,check,os
from pathlib import Path
if __name__=='__main__':
 run(1150)
 for j in range(2):enclose.q[j]=evalz.q[j]
 Path('time').mkdir(exist_ok=True)
 os.chdir('time')
 for flag in (True,False):enclose.run(flag)
 for name in ['aligned','zeroed']:check.check(name)
