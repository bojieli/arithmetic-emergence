from pathlib import Path
import base64,subprocess,tempfile,json,sys
from jobs import schedule
s=Path('coupling.cu').read_text()
cpp='#include <bits/stdc++.h>\nusing namespace std;\n'+'\n'.join(l for l in Path('graph.h').read_text().splitlines() if l.startswith('constexpr'))+'\n'+s[s.index('int main('):s.index(' double *a,*v;')].replace('T=29400','T=240')+'''
 for(auto a:{&x,&p})fwrite(a->data(),8,a->size(),stdout);
}
'''
code='cpp='+repr(cpp)+'\n'+'''
import numpy as np,tempfile,subprocess
with tempfile.TemporaryDirectory() as d:
 exe=d+'/profile'
 subprocess.run(['g++','-std=c++17','-O3','-x','c++','-','-o',exe],input=cpp.encode(),check=True)
 for seed in range(3601,3609):
  g=np.array([np.frombuffer(subprocess.check_output([exe,'1.75',str(2/3),'.0625','1',str(i),str(seed)]),dtype='<f8').reshape(2,5,-1,125) for i in range(3)])
  assert np.isfinite(g).all() and np.max(np.ptp(g[:,:,0],axis=0))==0
  worst=np.max(np.ptp(g[:,:,:,:19],axis=0))
  assert worst<1e-12
  for i in range(1,5):
   delta=g[:,:,i]-g[:,:,0]
   energy=(delta**2).sum((2,3))
   assert abs(energy/energy[1]-1).max()<1e-10
   change=((delta-delta[1])**2).sum((2,3))/energy[1]
   assert change[[0,2]].min()>.01
  print(seed,worst,abs(energy/energy[1]-1).max(),change[0,0])
'''
subprocess.run(['mier-connect','ssh','cloudml','--','cd /dev/shm/ae1434 && echo '+base64.b64encode(code.encode()).decode()+' | base64 -d | python3'],check=True)
with tempfile.TemporaryDirectory() as d:
 folder=Path(d)/'results'/'mock';folder.mkdir(parents=True)
 for rank,job in schedule():
  obj=json.loads(next(Path('../../round1434/spatial/results').glob('*/1.75_0.666*_3301.out')).read_text())
  obj.update(launch=[[0.]*375]*5,sha256=str(rank))
  for r in obj['rows']:r.update(seed=job[-1],initial=1.)
  (folder/('_'.join(map(str,job))+'.out')).write_text(json.dumps(obj))
 text=subprocess.check_output([sys.executable,str(Path('score.py').resolve())],cwd=d).decode()
 assert 'matched 8 30000 0' in text
 print(text.splitlines()[-1])
