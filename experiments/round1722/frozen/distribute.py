from pathlib import Path
import hashlib,base64,json,subprocess,concurrent.futures
root=Path('../../round1719/state')
f=next(Path('../../round1676/late/results/cloudml').glob('*4401.out'))
sha=json.loads(f.read_text())['sha256']
s=(root/'common.py').read_text().split('   P,U,V=')[0]+'''   return np.stack([phase,A,B])
import base64
a=np.memmap("'''+f.stem+'''.raw",dtype='<f8',mode='r',shape=(38401,5,388))
assert hashlib.sha256(a).hexdigest()=="'''+sha+'''"
b=np.stack([features(a,[{}],site,.5,1) for site in ['core','sensor']]).astype('<f8')
print(hashlib.sha256(b).hexdigest())
print(base64.b64encode(b.tobytes()).decode())
'''
def run(h,cmd):return subprocess.check_output(['mier-connect','ssh',h,'--',cmd],timeout=90).decode()
f=Path('template.bin')
if not f.exists():
 lines=run('cloudml','cd /dev/shm/ae1676 && echo '+base64.b64encode(s.encode()).decode()+' | base64 -d | OPENBLAS_NUM_THREADS=1 python3').splitlines()
 b=base64.b64decode(lines[-1])
 assert hashlib.sha256(b).hexdigest()==lines[-2]
 f.write_bytes(b)
b=f.read_bytes();digest=hashlib.sha256(b).hexdigest()
assert len(b)==2*3*38337*2*8
print(len(b),digest,flush=True)
def send(h):
 path='/dev/shm/ae1722/'+digest
 if run(h,'mkdir -p /dev/shm/ae1722;test -f '+path+' && sha256sum '+path+' || true').startswith(digest):return
 for i in range(0,len(b),54000):
  run(h,'echo '+base64.b64encode(b[i:i+54000]).decode()+' | base64 -d '+('>>' if i else '>')+path+'.tmp')
 assert run(h,'sha256sum '+path+'.tmp').startswith(digest)
 run(h,'mv '+path+'.tmp '+path)
 print(h,'verified',flush=True)
with concurrent.futures.ThreadPoolExecutor(4) as pool:list(pool.map(send,['cloudml','cloudml2','cloudml4','cloudml5']))
