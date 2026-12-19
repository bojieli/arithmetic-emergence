from pathlib import Path
import subprocess as sp,sys,concurrent.futures as cf,os
studies='177/zero 180/dressed 181/coherent 182/rays 188/medium 192/discrimination 194/continuum 195/cross 196/localized 197/apart 198/linear 198/shellretarded 199/ranging 200/double 200/quiet 201/refit 202/orientation 203/gauge 204/cover 205/even 205/energy'.split()
root=Path(__file__).resolve().parents[1]
def verify(study):
 folder=root/('round'+study)
 cmd=[sys.executable,'portable.py']if study in ['180/dressed','182/rays']else ['sh','replay.sh'] if study=='200/quiet' else ['sh','replay.sh','scores']
 sp.run(cmd,cwd=folder,env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1'),stdout=sp.DEVNULL,check=True)
 print(study,'verified',flush=True)
if __name__=='__main__':
 with cf.ThreadPoolExecutor(3)as pool:list(pool.map(verify,studies))
