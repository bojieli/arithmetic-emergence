from pathlib import Path
import subprocess as sp,sys,concurrent.futures as cf,os
studies='157/movingsource 160/refinedactive 161/perturb 179/primary 179/energy 175/dual 176/phase 177/feedback 178/feedback 179/null 179/analog 179/geometry 180/basis 181/equalize 147/volume/portable 182/joint'.split()
root=Path(__file__).resolve().parents[1]
def verify(i):
 folder=root/('round'+studies[i])
 def run(*cmd):
  return sp.check_output(cmd,cwd=folder,env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1'))
 if i==3:run(sys.executable,'score_primary.py')
 elif i==4:
  import json
  result=json.loads(run(sys.executable,'identity_replay.py'))
  assert result['packet_error']<1e-10 and result['grid_max_error']<1e-10
  run('shasum','-a','256','-c','identity.sha256')
 elif i==11:
  run(sys.executable,'geometry.py')
  run('shasum','-a','256','-c','replay.sha256')
 else:
  run('sh','replay.sh','scores')
  if i==2:run('sh','microreplay.sh')
 print(studies[i], 'verified',flush=True)
if __name__=='__main__':
 with cf.ThreadPoolExecutor(3)as pool:list(pool.map(verify,range(len(studies))))
