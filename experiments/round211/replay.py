from pathlib import Path
import subprocess as sp,sys,concurrent.futures as cf,os
studies='207/echo 207/growth 208/endpoints 209/mark 210/groupclock 211/mean'.split()
root=Path(__file__).resolve().parents[1]
def verify(study):
 folder=root/('round'+study)
 sp.run(['sh','replay.sh'],cwd=folder,env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1'),stdout=sp.DEVNULL,check=True)
 print(study,'verified',flush=True)
if __name__=='__main__':
 with cf.ThreadPoolExecutor(3)as pool:list(pool.map(verify,studies))
