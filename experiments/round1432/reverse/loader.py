import hashlib,json
train=False
data=open('/dev/shm/ae1432/tables.json','rb').read()
assert hashlib.sha256(data).hexdigest()=='02adc694b4cea781a0651ef9e4de9a739fe5d71be85c35fd559982d6ef1f996a'
import numpy as np,base64,gzip
tables=dict()
for loc,(n,raw) in json.loads(data).items():
 y=np.frombuffer(gzip.decompress(base64.b64decode(raw)),dtype='<f8').reshape(-1,2)
 tables[loc+'29400']=y[:n]
