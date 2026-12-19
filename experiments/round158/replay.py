from pathlib import Path
import subprocess as sp,sys,concurrent.futures as cf
studies='152/equalenergy 153/branchenergy 154/charges 154/aperture 155/radius 156/scale 157/causal 158/smooth 158/scaling 159/point'.split()
def verify(i):
 folder=Path(__file__).resolve().parents[1]/('round'+studies[i])
 cmd=[sys.executable,'score.py'] if i<3 else ['sh','replay.sh','--score']
 sp.run(cmd,cwd=folder,check=True,stdout=sp.DEVNULL)
 return studies[i]+' verified from archived measurements'
if __name__=='__main__':
 with cf.ThreadPoolExecutor(3)as executor:
  for result in executor.map(verify,range(len(studies))):print(result,flush=True)
