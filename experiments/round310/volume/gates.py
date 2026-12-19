from config import *
from array import array
ref=json.loads(Path('R260-2.json').read_text())
def read(key):
 n,d=pairs[key]
 t0=40/dispersion(d,1)[1]
 T=280*d-1
 logs=[tuple(map(int,l.split()[1:])) for l in Path(key+'.log').read_text().splitlines() if l.startswith('trial ')]
 assert logs==trials(key)
 a=array('d');a.frombytes(Path(key+'.bin').read_bytes())
 if sys.byteorder!='little':a.byteswap()
 assert len(a)==40*T and all(isfinite(q) for q in a)
 out={}
 for gate in [10,7,5,-10]:
  base=ref[f'16/{abs(gate)}']['off']['flux']*(d/2)**3
  def get(m):
   start=(1-m)*20*T
   s=[fsum(a[start+20*i+j] for i in range(T) if -abs(gate)<=.2*(i+1)/d-t0<=max(gate,0)) for j in range(20)]
   F,Tn,X,Y=s[:4]
   rec=dict(flux=F/base,normal=Tn/base,theta=X/Tn,Ytheta=Y/Tn,effective=s[12]/s[11])
   if abs(F)>.1*base:
    rec.update(offset=s[6]/F,Yoffset=s[7]/F,eta=s[4]/F,effective_offset=s[16]/s[10])
   return rec
  off=get(0);on=get(1)
  response={k:on[k]-off[k] for k in off if k in on}
  out[gate]=dict(on=on,off=off,response=response)
  print(key,gate,round(off['flux'],8),round(off['normal'],8),*[round(response.get(k,float('nan'))*1.e6,7) for k in ('theta','eta','offset','Ytheta','Yoffset')])
 Path(key+'-gates.json').write_text(json.dumps(out,indent=1))
if __name__=='__main__':
 for key in sys.argv[1:] or pairs:read(key)
