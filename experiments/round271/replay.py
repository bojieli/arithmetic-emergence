from pathlib import Path
import subprocess as sp,sys,os
studies='257/pulses 262/review 263/metric 263/source 264/cutoff 268/alias 268/scatter 268/ward 269/binding 269/filter 271/echo 271/grid 271/selection 271/stride'.split()
root=Path(__file__).resolve().parents[1]
def verify(study):
 folder=root/('round'+study)
 cmds=[['sh','replay.sh']]
 if study in ('257/pulses','264/cutoff'):
  cmds=[['shasum','-a','256','-c','protocol.sha256','scoring.sha256','data.sha256']]
  if study=='264/cutoff':cmds.append([sys.executable,'certificate.py'])
  cmds.append([sys.executable,'run.py'])
 for cmd in cmds:sp.run(cmd,cwd=folder,env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1'),stdout=sp.DEVNULL,check=True)
 print(study,'verified',flush=True)
if __name__=='__main__':
 for study in studies:verify(study)
