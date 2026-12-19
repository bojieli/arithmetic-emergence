import json
from score import read
D=json.load(open("summary.json"))
print('Total settings',len(D))
for key in ['dE','dM','overlap','edge']:print(key,max((x[key],n)for n,x in D.items()))
def windows(n,period='late'):
 x=D[n];a=x['early'];b=x[period]
 return [a['a50'][0],a['a50'][2],a['b50'][2],b['a50'][0],b['b50'][0],b['a50'][1],b['b50'][1],b['cross50'][1],*b['u50']]
def mean(n):return D[n]['late']['u50'][1]
def compare(inn,out,aa,ao,bo):
 if any(s not in D for s in [inn,out,aa,ao,bo]):return
 for key,alone in [(inn,aa),(out,ao)]:
  gain=mean(key)-mean(alone)-mean(bo)
  print(key,*['%.6f'%z for z in windows(key)],'gain',round(gain,6),'vs A',round(mean(key)-mean(alone),6),'B tag excess',round(D[key]['late']['b50'][1]-mean(bo),6))
 print('pair mean diff, B diff, abs energy mismatch',round(mean(inn)-mean(out),6),round(D[inn]['late']['b50'][1]-D[out]['late']['b50'][1],6),abs(D[inn]['E0']-D[out]['E0']))
print('label early A min max B max, final A B min, A B cross means, total min mean max')
for phase in ['','pi']:compare('in'+phase,'out'+phase,'ain','aout','b')
for a in ['0','.5','1','1.5']:
 compare('v1_'+a+'p','v-1_'+a+'p','omit1','omit-1','b')
for s in ['long1','long-1']:print(s,'extended',*['%.6f'%z for z in windows(s,'extra')])
for grid in ['std','refined','larger']:
 for a in ['0','.5','1','1.5']:compare(grid+'1p'+a,grid+'-1p'+a,grid+'1a',grid+'-1a',grid+'b')
print('resolution and domain tests, max abs final m50 trace, abs final m50 mean')
for d,primary in [('1','in'),('-1','out')]:
 for key,other in [(primary,'primfine'),(primary,'primlarge'),('v'+d+'_0p','fine'),('v'+d+'_0p','long'),('std'+d+'p0','refined'),('std'+d+'p0','larger')]:
  alt=other+d+('p0'if key.startswith('std')else '')
  if alt not in D:continue
  def m(x):return x[8]+x[9]+2*x[10]
  print(key,alt,'%.7g'%max(abs(m(a)-m(b))for a,b in zip(read(key),read(alt))if 20000<=a[0]<=24000),'%.7g'%abs(mean(key)-mean(alt)))
for grid in ['std','refined','larger']:
 for a in ['0','.5','1','1.5']:compare(grid+'2p'+a,grid+'-1p'+a,grid+'2a',grid+'-1a',grid+'b')
for key in ['std1p0','std2p0','std-1p0']:
 if key not in D:continue
 rows=read(key)
 print('first A >.15',key,next((x[0]for x in rows if x[8]>.15),None))
 spans=[]
 for x in rows:
  if x[9]>=.01:break
  if x[8]>.15:
   if spans and spans[-1][1]==x[0]-20:spans[-1][1]=x[0]
   else:spans.append([x[0],x[0]])
 print('longest precontact interval',key,max(spans,key=lambda p:p[1]-p[0],default=None),'first B >=.01',x[0])
 if key=='std2p0':
  for alt in ['refined2p0','larger2p0']:
   if alt in D:print(key,alt,'%.7g'%max(abs(m(a)-m(b))for a,b in zip(rows,read(alt))if 20000<=a[0]<=24000),'%.7g'%abs(mean(key)-mean(alt)))
for grid in ['heavystd','heavyrefined','heavylarger']:
 for a in ['0','.5','1','1.5']:compare(grid+'1p'+a,grid+'-1p'+a,grid+'1a',grid+'-1a',grid+'b')
for d in ('1','-1'):
 k='heavystd'+d+'p0'
 for alt in ['heavyrefined'+d+'p0','heavylarger'+d+'p0']:
  if alt in D:print(k,alt,'%.7g'%max(abs(m(a)-m(b))for a,b in zip(read(k),read(alt))if 20000<=a[0]<=24000),'%.7g'%abs(mean(k)-mean(alt)))
for grid in ['std','refined','larger','heavystd','heavyrefined','heavylarger']:
 for k in [grid+'1a',grid+'2a',grid+'-1a',grid+'b']:
  if k in D:print(k,'omission mean',mean(k))
