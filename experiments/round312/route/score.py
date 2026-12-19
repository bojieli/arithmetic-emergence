from config import *
from array import array
def study(key):
 n,d=pairs[key]
 t0=40/dispersion(d,1)[1]
 T=280*d-1
 logs=[tuple(map(int,l.split()[1:])) for l in Path(key+'.log').read_text().splitlines() if l.startswith('trial ')]
 assert logs==trials(key)
 tags=[(m,o) for b,m,s,o in logs if s==-1]
 a=array('d');a.frombytes(Path(key+'.bin').read_bytes())
 if sys.byteorder!='little':a.byteswap()
 assert len(a)==24*T*len(tags) and all(isfinite(q) for q in a)
 out={}
 for gate in (10,7,5):
  def read(m,o):
   start=24*T*tags.index((m,o))
   q=[fsum(a[start+24*i+j] for i in range(T) if abs(.2*(i+1)/d-t0)<=gate) for j in range(24)]
   F=q[0];P=q[20];M=q[21]
   assert P>0 and M>0
   ratio=F/(P+M)
   rec=dict(F=F,P=P,M=M,ratio=ratio,closure=(F-P+M)/(P+M),T=q[1],X=q[2],Y=q[3],plus=q[22]/P,minus=q[23]/M)
   if abs(ratio)>.1:
    rec.update(theta=q[2]/q[1],Ytheta=q[3]/q[1],eta=q[4]/F,Yeta=q[5]/F,offset=q[6]/F,Yoffset=q[7]/F,weighted=q[12]/q[11],weighted_offset=q[16]/q[10])
   return rec
  for md,o in tags:
   if not md:continue
   off=read(0,o);on=read(1,o)
   response={k:on[k]-off[k] for k in off.keys()&on.keys() if k not in ('F','P','M','ratio','closure','T','X','Y')}
   out[f'{o}/{gate}']=dict(off=off,on=on,response=dict(sorted(response.items())))
   print(key,gate,o,round(off['ratio'],8),round(on['ratio'],8),*[round(response.get(k,float('nan'))*1.e6,7) for k in ('theta','eta','offset','plus','minus','Ytheta','Yoffset')])
 if key=='d2':
  pos=out['1/10']['off'];neg=out['-1/10']['off']
  print('standing',out['0/10']['off']['ratio'],'mirror',pos['ratio']+neg['ratio'],1+pos['F']/neg['F'])
 print('closure',max(abs(r[m]['closure']) for r in out.values() for m in ['off','on']))
 Path(key+'.json').write_text(json.dumps(out,indent=1))
if __name__=='__main__':
 for key in sys.argv[1:] or pairs:study(key)
