from score import *
def values():
 rows={}
 for line in Path('discrete.txt').read_text().splitlines():
  if not line.startswith('PRED'):continue
  _,key,dt,j,*vals=line.split()
  rows.setdefault((key,float(dt)),{})[int(j)]=np.array(vals,float)
 return rows
def baseline():
 rows=values()
 for dt in [.025,.05]:
  w=[];ratio=[]
  for key in 'abcd':
   if len(rows.get((key,dt),{}))!=2:continue
   r=rows[key,dt];q=r[2][2:]/r[1][2:]
   print(key,dt,'pole, measurement factor, flux ratio',*q)
   w.append(targets[key][0]);ratio.append(q)
  if len(w)==4:
   print(dt,'cross',*[np.interp(0,np.log(np.array(ratio)[:,i]),w) for i in [0,2]])
if __name__=='__main__':baseline()
