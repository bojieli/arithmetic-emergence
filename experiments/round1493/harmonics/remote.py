from pathlib import Path
import numpy as np,json,hashlib,base64
def run(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(30001,5,389))
 q=np.ascontiguousarray(a[:,[0,3],4],dtype='<f8')
 return hashlib.sha256(a).hexdigest(),base64.b64encode(q.tobytes()).decode()
print(json.dumps({n:run(n) for n in names}))
