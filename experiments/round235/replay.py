from pathlib import Path
import subprocess as sp,sys,concurrent.futures as cf,os
studies='233/echoenergy 219/localorder 193/transfer 219/size 220/extensions 224/levelset 226/reconstruct 227/joint 229/hidden 230/spatial 232/drift 232/regular 232/transport 235/transverse 200/refined 202/interpolation'.split()
root=Path(__file__).resolve().parents[1]
def verify(study):
 folder=root/('round'+study)
 if study=="219/localorder":
  p=folder/"direct.sh";p.chmod(p.stat().st_mode|0o100)
 cmds=[[sys.executable,'portable.py']] if study=='193/transfer' else [['sh','replay.sh']]
 if study in ('232/transport','235/transverse'):cmds.append(['sh','direct_replay.sh'])
 for cmd in cmds:sp.run(cmd,cwd=folder,env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1'),stdout=sp.DEVNULL,check=True)
 print(study,'verified',flush=True)
if __name__=='__main__':
 with cf.ThreadPoolExecutor(3)as pool:list(pool.map(verify,studies))
