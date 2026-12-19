from pathlib import Path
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

coarse=tables
import hashlib,json
train=False
data=open('/dev/shm/ae1432/tables.json','rb').read()
assert hashlib.sha256(data).hexdigest()=='02adc694b4cea781a0651ef9e4de9a739fe5d71be85c35fd559982d6ef1f996a'
import numpy as np,base64,gzip
tables=dict()
for loc,(n,raw) in json.loads(data).items():
 y=np.frombuffer(gzip.decompress(base64.b64decode(raw)),dtype='<f8').reshape(-1,2)
 tables[loc+'29400']=y[:n]

fine=tables
gains=json.loads(Path('gains.json').read_text())
def mapped(age,loc,h):
 y=age*np.array(gains[loc][:2])
 c=coarse[loc+'29400'][::2]
 f=fine[loc+'29400'][::2]
 assert c.shape==f.shape
 result={}
 for tag,knots in [('coarse',c),('fine',f),('pred',f+(h*h-.25)*(c-f)/.75)]:
  assert np.diff(knots,axis=0).min()>0 and (knots[0]==0).all()
  mid=knots.mean(1)
  out=np.empty_like(y)
  for i in [0,1]:
   q=knots[:,i]
   j=np.clip(np.searchsorted(q,y[:,i])-1,0,len(q)-2)
   out[:,i]=mid[j]+(y[:,i]-q[j])*(mid[j+1]-mid[j])/(q[j+1]-q[j])
  assert np.diff(out,axis=0).min()>0
  x=(out[2400:]-out[:-2400])/1200-1
  result[tag+loc+'Gap']=float(abs(out[:,0]-out[:,1]).max())
  result[tag+loc+'Individual']=float(abs(x).max())
  result[tag+loc+'Pair']=float(abs(x[:,0]-x[:,1]).max())
 return result
