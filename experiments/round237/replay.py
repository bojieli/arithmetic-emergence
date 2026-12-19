from pathlib import Path
import subprocess as sp,sys,os
studies='198/ledger 237/mixture'.split()
root=Path(__file__).resolve().parents[1]
def verify(study):
 folder=root/('round'+study)
 cmds=[[sys.executable,'portable.py'],[sys.executable,'check_independent.py'],[sys.executable,'exact.py'],[sys.executable,'certify.py'],['shasum','-a','256','-c','exact.sha256','independent-data.sha256']] if study=='198/ledger' else [['sh','replay.sh']]
 for cmd in cmds:sp.run(cmd,cwd=folder,env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1'),stdout=sp.DEVNULL,check=True)
 print(study,'verified',flush=True)
if __name__=='__main__':
 for study in studies:verify(study)
