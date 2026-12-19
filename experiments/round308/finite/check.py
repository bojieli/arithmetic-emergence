from choose import *
import sys
g=json.loads(Path('forecast.json').read_text())
def load(key):
 f=g[key.replace('-','/')]
 raw={}
 for line in Path(key+'.dat').read_text().splitlines():
  tag,am,nl,t,k,x=line.split();A=float(am) if int(nl) else 0.
  raw[tag,A,int(t),int(k)]=float(x)
 assert len(raw)==len(f['selected'])*5*8*5
 error=max(abs(raw[tag,0,t,k]-f['free'][tag][str(t)][k+2]) for tag in f['selected'] for t in times for k in range(-2,3))
 print(key,len(raw),error)
 assert error<1.e-8 and all(math.isfinite(v) for v in raw.values())
 return raw
if __name__=='__main__':load(sys.argv[1])
