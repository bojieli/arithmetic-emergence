from pathlib import Path
import subprocess as sp,sys,concurrent.futures as cf,os
studies='215/orders 214/discover 190/matched 213/unknown 213/response 214/fourtick 217/nine'.split()
root=Path(__file__).resolve().parents[1]
def verify(study):
 folder=root/('round'+study)
 cmd=[sys.executable,'portable.py'] if study=='190/matched' else [sys.executable,'replay.py'] if (folder/'replay.py').exists() else ['sh','replay.sh']
 sp.run(cmd,cwd=folder,env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1'),stdout=sp.DEVNULL,check=True)
 print(study,'verified',flush=True)
if __name__=='__main__':
 with cf.ThreadPoolExecutor(3)as pool:list(pool.map(verify,studies))
