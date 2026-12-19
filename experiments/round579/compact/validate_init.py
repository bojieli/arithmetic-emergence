# Verify old/new equal geometry indistinguishability by constructing Cauchy states
# on the matched test grid and comparing every field before GPU call.
import numpy as np,json,hashlib
from pathlib import Path
old=Path('../../round572/compact')
def init(src,payload):
 source=src.read_text().replace("Path('sealed.json').read_bytes()","sealed_bytes").replace("Path('commitment.txt').read_text().strip()","hashlib.sha256(sealed_bytes).hexdigest()")
 source=source[:source.index(" buf=check_output")]+" return X"
 source=source.replace("from run import run as run_ref","")
 env=dict(sealed_bytes=json.dumps(payload).encode())
 exec(source,env)
 return env
# Test using only public R572 labels and a hypothetical D=290
payload=json.loads((old/'sealed.json').read_text())
for item in payload['cases']:item['distance']=290
for name in ['run.py','angular.py']:
 a=init(old/name,payload);b=init(Path(name),payload)
 for j in [0,1]:
    u=b['run'](j)
    print(name,j,u.shape)
    # Matched full 2-unit grid and interval for independent generation
    x=a['run'](('b',290,j,'blind',2,.05,1100))
    assert np.array_equal(x,u)
