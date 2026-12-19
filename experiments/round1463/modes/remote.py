import numpy as np,json,hashlib,subprocess,tempfile,re
from pathlib import Path
source=Path('equilibrium.cu').read_text()
cpp='#include <bits/stdc++.h>\nusing namespace std; int main(int argc,char**argv){\n'+source[source.index(' mt19937_64'):source.index(' double modes[8]')]+'''
for(int i:{0,2})for(auto a:{dis[i],vel[i]})fwrite(a,8,125,stdout);
}'''
A=np.zeros((125,125))
for key in ['nx','px','ny','py']:
 v=np.fromstring(re.search(key+r'\[125\]=\{([^}]+)',Path('graph.h').read_text())[1],sep=',',dtype=int)
 A[np.arange(125),v]=1
assert np.array_equal(A,A.T) and np.all(A.sum(0)==4)
eig,U=np.linalg.eigh((4*np.eye(125)-A)/8)
w=np.sqrt(eig+.95*1.5/400)
def run(name):
 seed=Path(name).stem.split('_')[-1]
 x=np.frombuffer(subprocess.check_output([exe,'0','0','0','0','0',seed],stderr=subprocess.PIPE),dtype='<f8').reshape(2,2,125)
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(60001,5,389))
 arms=[1] if seed=='158' else [0,1]
 out={}
 for j in arms:
  q=(a[0,1+2*j,134:259]-a[0,2+2*j,134:259])/(2*.006*.0512*np.exp(-.125))
  assert abs(q-x[j,0]).max()<1e-10
  z=x[j]@U
  assert np.max(abs(np.sum(x[j]**2,axis=1)-np.sum(z**2,axis=1)))<1e-9
  e=z[1]**2+(w*z[0])**2
  out[j]=[float(np.average(b,weights=e)) for b in (w,1/w)]
 return hashlib.sha256(a).hexdigest(),out
with tempfile.TemporaryDirectory() as tmp:
 exe=tmp+'/vectors'
 subprocess.run(['g++','-std=c++17','-x','c++','-','-o',exe],input=cpp.encode(),check=True)
 print(json.dumps({n:run(n) for n in names},allow_nan=False))
