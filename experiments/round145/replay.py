from pathlib import Path
import hashlib,subprocess as sp,sys
from concurrent.futures import ThreadPoolExecutor
root=Path(__file__).resolve().parents[1]
studies='142/causal 142/crop 143/delivery 144/decoder 144/retention 144/stress 144/dimension 145/disorder'.split()
def verify(study):
 d=root/('round'+study)
 def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
 old={p:sha(p) for p in d.glob('*.json')}
 if study=='144/dimension':
  old.update({p:sha(p) for p in d.glob('*.txt')})
  (d/'enclose.sh').chmod(0o755)
 full='--full'in sys.argv or study in ('144/dimension','144/stress')
 opt=[]if full else ['scores' if study in ('142/crop','144/retention')else '--score']
 sp.run(['sh','replay.sh',*opt],cwd=d,stdout=sp.DEVNULL,check=True)
 for p,v in old.items():assert sha(p)==v,p
 print(study,'full'if full else 'saved records',len(old),'output hashes and script checks passed',flush=True)
if __name__=='__main__':
 with ThreadPoolExecutor(3)as pool:list(pool.map(verify,studies))
