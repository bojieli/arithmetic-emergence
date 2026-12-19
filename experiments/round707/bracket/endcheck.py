from score import *
data=[l.split() for l in Path('../../round703/switch/compact.txt').read_text().splitlines()[1:9]]
rows={}
for l in Path('ends.txt').read_text().splitlines():
 if l.startswith('PRED'):
  _,label,dt,mode,*v=l.split()
  rows[label+mode,float(dt)]=np.array(v,float)
for t in data:
 key,dt=t[0],float(t[1]);row=rows[key,dt]
 print(key,dt,'err pct for nominal, discrete, projected',round(float(t[6])*100,5),round(100*(float(t[4])/row[2]-1),5),round(100*(float(t[4])/row[-1]-1),5))
