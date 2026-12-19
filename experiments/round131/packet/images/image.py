import sys,os
from pathlib import Path
root=Path.cwd()
os.chdir('..')
sys.path.insert(0,str(Path.cwd()))
from gpu import *
from math import pi
os.chdir(root)
def schedules():
    rows={}
    for m in (320,400):
        N=m*m/(2*pi*.2*27.63408)
        for g in (1,0):
            c=jobs(1)[f'p1lowW{g}']
            c.update(m=m,n=2*m,steps=8*round(2*N/8))
            rows[f'low{m}_{g}']=c
    return rows
if __name__=='__main__':
    subprocess.run(['shasum','-a','256','-c','protocol.sha256'],check=True)
    batch(schedules())
