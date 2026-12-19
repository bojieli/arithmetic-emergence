from memory import memory,Path,np
import hashlib,json,subprocess,base64
for n in (1814,1818):
 for f in sorted(Path('..').glob(f'round{n}/*/results/*/*.out')):
  k=int(f.stem.split('_')[-1])
  if n==1814 and f.stem!='0.125_0.0625_0':continue
  width=576 if n==1814 else k//10
  if width not in (72,576):continue
  d=json.loads(f.read_text())
  assert all(r['valid'] for r in d['rows'] if r['stride']==4)
  b=subprocess.check_output(['mier-connect','ssh',f.parent.name,'--',f'base64 -w0 /dev/shm/ae{n}/{f.stem}.raw'],timeout=90)
  raw=base64.b64decode(max(b.splitlines(),key=len),validate=True)
  assert hashlib.sha256(raw).hexdigest()==d['sha256']
  x=np.frombuffer(raw,dtype='<f8')[:19201*78].reshape(19201,2,3,13)[::4]
  for row in memory(x,width):print(f.stem,width,*row)
