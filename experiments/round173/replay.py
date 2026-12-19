from pathlib import Path
import subprocess as sp,sys,concurrent.futures as cf
studies='166/train 167/carrier 168/capacity 168/seven 169/shared 170/reuse 171/swap 172/complete 173/modes 173/probes 174/bands 175/recombine'.split()
root=Path(__file__).resolve().parents[1]
def verify(chain):
 for i in chain:
  folder=root/('round'+studies[i])
  if i==9:
   sp.run([sys.executable,'round150/universality/checkpoint.py'],cwd=root,check=True)
  sp.run(['sh','replay.sh','scores'],cwd=folder,check=True,stdout=sp.DEVNULL)
  print(studies[i], 'fresh enumeration' if i==2 else 'verified from archived measurements',flush=True)
if __name__=='__main__':
 with cf.ThreadPoolExecutor(3)as executor:
  list(executor.map(verify,[[0,1,2,3],[4,5,6,7,8,10,11],[9]]))
