from base import *
import launch,lapse
def settings():
 inputs=[row['case'] for row in json.loads(Path('launches.json').read_text())['rows'][:12]]
 out=[dict(c,group='primary') for c in inputs]
 for i in [4,7]:
  c=inputs[i]
  for group,mods in [('mirror',dict(bx=-c['bx'])),('half',dict(strength=c['strength']//2)),('weak',dict(amp=.015))]:
   out.append(dict(c,index=len(out),group=group,origin=i,**mods))
 return out
def triplets(c):
 return [[dict(c,i=10*c['index']+n+3*block,j=sign*c['strength'],gamma=gamma) for n,sign in enumerate([0,1,-1])] for block,gamma in enumerate([.001,0.])]
def read(c):
 rows=[list(map(float,x.split())) for x in Path("raw%d.txt"%c['i']).read_text().splitlines()]
 assert len(rows)==1+c['steps']//8 and all(len(row)==42 and row[0]==c['i'] and row[1]==i*8 and all(map(isfinite,row)) for i,row in enumerate(rows))
 out=[]
 for j in (2,22):
  data=list(zip(*(row[j:j+20] for row in rows)))
  def z(i):return [complex(x,y) for x,y in zip(data[i],data[i+1])]
  def center(i):return [cmath.phase(v)*.2*c['m']/tau for v in z(i)]
  def normalized(i,den=0):return [x/y for x,y in zip(data[i],data[den])]
  out.append(dict(A=data[0],x=center(1),w=center(3),phi=normalized(5),gw=normalized(6),gx=normalized(7),wide=z(8),dwide=z(10),thin=z(12),dthin=z(14),gx_cos=normalized(16,1),filtered=normalized(17),nominal=normalized(18),gx_nom=normalized(19)))
 return out
if __name__=='__main__':
 verify()
 for c in settings():
  for trio in triplets(c):
   for d in trio:
    launch.run(d);read(d)
    print(d['i'],d['m'],d['gamma'],d['j'],flush=True)
