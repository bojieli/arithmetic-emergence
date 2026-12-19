from pathlib import Path
import json
r=json.load(open('analysis.json'))
for g in ['0.001','0.032']:
 for multi in [1,1024]:
  ds=[x for x in r[g+'_'+str(multi)]if x['want']!=5]
  for channel in [0,1]:
   for field in ['report','available']:
    v=[]
    for x in ds:
     w=x['normal'][channel].get(field)
     if not w:continue
     t=w['time'];tau=w['tau'];a=w['age']
     v.append((t,t-tau,t-a,(t-a)/(t-tau),100*(a-tau)/tau,w['ageError'],w['intensity'],w['charge']))
    if v:print(g,multi,channel,field,len(v),[[round(min(z),6),round(max(z),6)]for z in zip(*v)])
