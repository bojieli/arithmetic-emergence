from pathlib import Path
import subprocess as sp,sys,concurrent.futures as cf
studies='160/geometry 160/reference 161/arrival 162/drift 163/schedule 164/rank 164/even'.split()
def verify(chain):
 for i in chain:
  folder=Path(__file__).resolve().parents[1]/('round'+studies[i])
  command=['sh','replay.sh']
  if i in (1,6):command+=['scores']
  elif i in (2,3,4):command+=['--score']
  sp.run(command,cwd=folder,check=True,stdout=sp.DEVNULL)
  print(studies[i], 'fresh calculation' if i in (0,5)else 'verified from archived measurements',flush=True)
if __name__=='__main__':
 with cf.ThreadPoolExecutor(3)as executor:
  list(executor.map(verify,[[0,5],[1,3,4],[2,6]]))
