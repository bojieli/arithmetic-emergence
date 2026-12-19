"""Retrospective cost of supplying a reference b and symmetry of the B-only projection."""
from run import *
out=[]
for rule in range(4):
 d=load(f'{rule}.txt')
 for bl in range(2):
  sig=[x for x in d if x[0]==bl and x[3]==2]
  w=filter_weights(2,0)
  labels=['matching','b0','opposite','plus1','average']
  row=dict(rule=rule,blank=bl)
  for label in labels:
   cases=[]
   for key in sig:
    _,a,b,k,t=key
    ref={'matching':[b],'b0':[0],'opposite':[-b%5],'plus1':[(b+1)%5],'average':list(range(5))}[label]
    refs=[d[bl,-1,x,0,t] for x in ref]
    y=[v-sum(z)/len(z) for v,z in zip(d[key],zip(*refs))]
    pred,mag=response(w,y)
    cases.append((a*b%5,pred))
   row[label]=[sum(x==y for x,y in cases),sum(x==y and x!=0 for x,y in cases)]
  row['even_error']=max(abs(v[i]-v[i//9*9+8-i%9]) for x,v in d.items() if x[0]==bl and x[1]==-1 for i in range(len(v)))
  row['opposite_error']=max(abs(i-j) for (bb,a,b,k,t),v in d.items() if bb==bl and a==-1 for i,j in zip(v,d[bl,-1,-b%5,0,t]))
  out.append(row);print(row)
Path('controls.json').write_text(json.dumps(out,indent=1)+'\n')
