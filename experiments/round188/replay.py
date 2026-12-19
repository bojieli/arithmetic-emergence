from pathlib import Path
import subprocess as sp,sys,concurrent.futures as cf,os
studies='147/volume/duration/portable 150/universality/spectral 150/universality/transit 162/heldout 163/flux 163/image 178/linearity 183/parity 184/clock 184/dimensions 184/interfere 185/local 185/filter 186/snapshot 186/metric 187/transfer 187/cross 188/pairs'.split()
root=Path(__file__).resolve().parents[1]
def verify(study):
 folder=root/('round'+study)
 cmd=([sys.executable,'portable.py']if study in ['150/universality/spectral','150/universality/transit','163/flux']else ['sh','replay.sh','--score' if study=='184/clock' else 'scores'])
 sp.run(cmd,cwd=folder,env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1'),check=True,stdout=sp.DEVNULL)
 print(study,'verified',flush=True)
if __name__=='__main__':
 with cf.ThreadPoolExecutor(3)as pool:list(pool.map(verify,studies))
