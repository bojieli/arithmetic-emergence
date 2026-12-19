from estimate import *
from array import array
def study(key):
 dist,shift=keys[key]
 log=[tuple(map(int,s.split()[1:])) for s in Path(key+'.log').read_text().splitlines() if s.startswith('trial ')]
 assert log==trials(key)
 data={}
 with open(key+'.bin','rb') as f:
  for tag in log:
   a=array('d');a.fromfile(f,301*49)
   if sys.byteorder!='little':a.byteswap()
   data[tag]={b:a[b+24::49] for b in range(-24,25)}
  assert not f.read()
 result=compare(data[1,1],data[1,-1],data[1,0],dist)
 result['truth']=shift
 if key=='validation':
  known=json.loads(Path('retrospective.json').read_text())['cell']['readout']
  vals={tag:{b:r[b] for b in range(-24,25,4) if b} for tag,r in data.items()}
  co=compare(vals[1,1],vals[1,-1],vals[1,0],dist,False)
  result['coarse']=co
  result['maxdiff']=max(abs(co['readout'][b]['control']/known[str(b)]['control']-1) for b in (8,16))
  assert result['maxdiff']<.01
 if key=='center':
  z=reference(dist)
  errs=[]
  for sign in (1,-1):
   for b in (10,14):
    v=data[0,sign];amplitude=.0004*sign*disk(600,b)
    errs.extend(abs((p-q)/(amplitude*e[i%4])-z[i]) for i,(p,q) in enumerate(zip(v[b],v[-b])))
  result['vacuum']=max(errs)
 print(key,result)
 Path(key+'.json').write_text(json.dumps(result,indent=1))
if __name__=='__main__':
 for tag in sys.argv[1:] or keys:study(tag)
