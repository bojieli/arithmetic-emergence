from pathlib import Path
import subprocess as sp,sys,os,hashlib
studies='209/moving/checks 209/moving/registration 247/resonance 249/site 249/sensor 250/projector 250/stress 251/gap 251/timefactor 251/metric 258/flow 258/speed'.split()
root=Path(__file__).resolve().parents[1]
def verify(study):
 folder=root/('round'+study)
 cmds=[['sh','replay.sh']]
 if study=='209/moving/checks':cmds=[['sh','replay.sh',x]for x in ('scores','noise')]
 if study=='209/moving/registration':cmds=[[sys.executable,'verify.py']]
 if study=='247/resonance':
  ref=[(folder/x).read_bytes()for x in ('certified.json','direct.json','extension.json')]
  cmds=[['shasum','-a','256','-c','protocol.sha256','scoring.sha256'],[sys.executable,'certificate.py'],[sys.executable,'direct.py'],[sys.executable,'extension.py']]
 if study=='249/site':(folder/'more.sh').chmod(0o700)
 if study=='249/sensor':cmds[0].append('--fresh')
 if study=='251/timefactor':cmds.append(['shasum','-a','256','-c','replay.sha256'])
 for cmd in cmds:sp.run(cmd,cwd=folder,env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1'),stdout=sp.DEVNULL,check=True)
 if study=='247/resonance':assert ref==[(folder/x).read_bytes()for x in ('certified.json','direct.json','extension.json')]
 print(study,'verified',flush=True)
if __name__=='__main__':
 for study in studies:verify(study)
