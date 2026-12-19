from run import *
from ast import literal_eval
from score import energy
import json
jobs=literal_eval(Path('jobs.txt').read_text());z={}
for key,num in jobs.items():
 u=np.load('u'+str(num)+'.npy')
 E=energy(u)
 assert E[0]>0
 z[num]=dict(energy=E.tolist(),peak=np.max(abs(u[:,0]),axis=(1,2,3)).tolist())
Path('energy.json').write_text(json.dumps(z,indent=2))
