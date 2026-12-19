from score import *
def check(data):
 ref=angle(next(r for j,r in data if j[4]==0))
 floors=next(r[0][13:26:5] for j,r in data if j[2:5]==[-1,-1,1] and j[6])
 print('reference weights',floors)
 for fixed in [False,True]:
  count=Counter();lat=[];rel=[];age=[];tim=[];peak=[];conc=[];waiting=[];latest=[];free=[];toler=[];firstrow=[]
  for j,r in data:
   if fixed:
    r=[x.copy() for x in r]
    for x in r:
     for i,y in enumerate(floors):
      x[11+5*i]*=min(1,x[13+5*i]/y)
   z=summarize(j,r,ref)
   u=z['normal'][0]
   if z['want']==5:
    count['quiet'if not u['active']else 'false']+=1
    continue
   count['correct']+=u['label']==z['want']
   count['joint']+=passing(z)
   count['any_wrong']+=u['wrong']>0
   if 'report' not in u:continue
   a=u['report'];b=u['available']
   n=round(u['source']['time']*10);i=round(a['time']*10)
   end=next((m for m in range(i,len(r))if min(r[m][6:8])<.5),len(r))-1
   waiting.append((i-n)*.1);latest.append(round(a['time']-b['time'],6))
   if end>=i:
    lat.append((end-i)*.1)
    rel.append(max((1.1+abs(r[end][4]-r[t][10]))/(c*(r[end][0]-r[t][0]))for t in [n-2,n-1,n]))
   age.append(abs(b['age']-a['tau'])/a['tau']);tim.append(b['ageError'])
   peak.append(a['peak']);conc.append(min(a['charge'],a['intensity']));firstrow.append(a['time'])
  print('fixed',fixed,count)
  for k,v in zip('extra fraction stale calibrated peak enclosure transit phaselag arrival'.split(),[lat,rel,age,tim,peak,conc,waiting,latest,firstrow]):
   if v:print(k,min(v),max(v))
if __name__=='__main__':
 r=[(j,t)for j,t in json.load(open('primary.json'))if j[-1]==19.5]
 if Path('holdout.json').exists():r+=[(j,t)for j,t in json.load(open('holdout.json'))if j[1]==1 and j[4]==1 and j[7]==120]
 check(r)
