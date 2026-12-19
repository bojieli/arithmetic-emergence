import hashlib,json
train=False
data=open('/dev/shm/ae1424/tables.json','rb').read()
assert hashlib.sha256(data).hexdigest()=='8ca47a701b13981e870399a35f550b8e80f0a55c11d2f490f583b8f26c721054'
import numpy as np,base64,gzip
tables=dict()
for loc,(n,raw) in json.loads(data).items():
 y=np.frombuffer(gzip.decompress(base64.b64decode(raw)),dtype='<f8').reshape(-1,2)
 tables[loc+'36750']=y
 tables[loc+'29400']=y[:n]
