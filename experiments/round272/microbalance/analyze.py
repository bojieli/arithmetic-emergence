from config import *
from array import array
def run(key):
 n,d=pairs[key];dt=.2/d
 t0=40/dispersion(d,1)[1]
 a=array('d');a.frombytes(Path(key+'.bin').read_bytes())
 if sys.byteorder!='little':a.byteswap()
 tags=[int(l.split()[1]) for l in Path(key+'.log').read_text().splitlines() if l.startswith('trial ')]
 assert tags==trials(key)
 T=280*d
 assert len(a)==T*12*len(tags) and all(isfinite(x) for x in a)
 data={}
 for j,m in enumerate(tags):
  u=[a[12*(j*T+i):12*(j*T+i+1)] for i in range(T)]
  for name,start in [('gate',t0-10),('extended',0.)]:
   start=ceil(start/dt);end=floor((t0+10)/dt)
   w=u[start:end+1]
   total=[dt*fsum(z) for z in zip(*w)]
   width=total[9]
   assert width>0 and total[10]>0
   row=dict(total=total[0]/width,neutral=total[1]/width,stabilizer=total[2]/width,charge=(total[0]-total[1]-total[2])/width,
     initial=(u[start-1][3] if start else 0)/width,final=u[end][3]/width,
     exit1=total[4]/width,exit5=total[5]/width,enter1=total[6]/width,enter5=total[7]/width,
     local=total[8]/width,centroid=total[11]/total[10],normal=width)
   row['entry']=row['enter1']+row['enter5'];row['exit']=row['exit1']+row['exit5']
   row['closure']=row['final']-row['initial']+row['exit']-row['entry']-row['total']
   row['diagnostic']=row['local']-row['exit']
   data[f'{m}/{name}']=row
   print(key,m,name,*[f'{k}={v*1.e6:.7g}' for k,v in row.items() if k!='normal'])
 Path(key+'.json').write_text(json.dumps(data,indent=1))
 active,vac=data['1/gate'],data['0/gate']
 assert all(abs(data['1/'+n]['closure'])<1.e-5*abs(data['1/'+n]['exit']) for n in ['gate','extended'])
 assert abs(vac['exit'])<.01*abs(active['exit'])
 return data
if __name__=='__main__':
 for k in sys.argv[1:] or pairs:run(k)
