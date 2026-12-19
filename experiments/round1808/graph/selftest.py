import numpy as np,subprocess,sys,tempfile,json
from pathlib import Path
def file(k,s,e):return np.loadtxt(f'../../round1807/transfer/{k}-60-{s}-{e}.txt')[:,1:]
def runs(k):return np.stack([file(k,s,e) for s in ['1.25','1.5'] for e in ['0','.02','-.02']],axis=1)
x=runs('phase');r=runs('run')
d=np.stack([1+r[:,:,0],np.ones_like(r[:,:,0]),r[:,:,3],1+r[:,:,1],r[:,:,4],1+r[:,:,2],r[:,:,5]],axis=-1)
with tempfile.NamedTemporaryFile() as f:
 x.tofile(f);d.tofile(f);f.flush()
 z=json.loads(subprocess.check_output([sys.executable,'analyze.py',f.name,'0']))
 assert z['replay']==0
 ref=Path('../../round1807/transfer/result60.txt').read_text().splitlines()
 for row,s in zip(z['rows'],ref,strict=True):
  a=s.split()
  assert row['passed']==(a[5]=='True')
  assert abs(row['pairs']-float(a[9]))<1e-6
 print(z['ret'],z['charge'],z['energy'],len(z['rows']))
