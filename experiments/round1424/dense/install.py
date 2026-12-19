import base64,concurrent.futures,hashlib,gzip,subprocess
from pathlib import Path
data=Path('tables.json').read_bytes()
digest=hashlib.sha256(data).hexdigest()
enc=base64.b64encode(gzip.compress(data)).decode()
def send(h):
 def run(c):return subprocess.check_output(['mier-connect','ssh',h,'--',c],timeout=90)
 folder='/dev/shm/ae1424'
 run('mkdir -p '+folder)
 for i in range(0,len(enc),78000):
  run(f'cd {folder} && echo {enc[i:i+78000]} '+('>>' if i else '>')+' table.b64')
 print(h,run(f'cd {folder} && base64 -d table.b64 | gzip -dc >table.tmp && echo "{digest}  table.tmp" | sha256sum -c - && mv table.tmp tables.json'))
with concurrent.futures.ThreadPoolExecutor(4) as pool:list(pool.map(send,['cloudml','cloudml2','cloudml4','cloudml5']))
Path('loader.py').write_text(f"""import hashlib,json
train=False
data=open('/dev/shm/ae1424/tables.json','rb').read()
assert hashlib.sha256(data).hexdigest()=='{digest}'
import numpy as np,base64,gzip
tables=dict()
for loc,(n,raw) in json.loads(data).items():
 y=np.frombuffer(gzip.decompress(base64.b64decode(raw)),dtype='<f8').reshape(-1,2)
 tables[loc+'36750']=y
 tables[loc+'29400']=y[:n]
""")
