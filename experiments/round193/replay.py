from pathlib import Path
import subprocess as sp,sys,concurrent.futures as cf,os
studies='189/local 189/time 190/time 191/time 192/scale 193/event'.split()
root=Path(__file__).resolve().parents[1]
def verify(study):
 folder=root/('round'+study)
 sp.run(['sh','replay.sh','scores'],cwd=folder,env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1'),check=True,stdout=sp.DEVNULL)
 print(study,'verified',flush=True)
if __name__=='__main__':
 with cf.ThreadPoolExecutor(3)as pool:list(pool.map(verify,studies))
