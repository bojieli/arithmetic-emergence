from common import *
orders=[8,24,48,96]
def loadmodes():
 cases={}
 for row in rows(Path('modes.txt')):
  k,l,s,age,i=map(int,row[:5])
  assert k in orders and l==2*k
  v=cases.setdefault((s,age,k),[])
  assert i==len(v)
  v.append(row[5:])
 assert len(cases)==24 and all(len(v)==601 for v in cases.values())
 return cases
def comparison(target,pred,angle=0):
 x=[signal(target,j) for j in (1,3)]
 y=[signal(pred,j) for j in (1,3)]
 comp=assess(x,y,angle,.0002)
 comp['center']=max(abs(math.remainder(r[0]-q[0],100)) for r,q in zip(target,pred))
 comp['complex']=max(abs(u-v*cmath.exp(1j*angle*math.pi/4)) for u,v in zip(x[1],y[1]))/math.sqrt(statistics.fmean(abs(u)**2 for u in x[1]))
 return comp
def read(name,source=''):
 base=Path(source)
 a=rows(base/('spatial'+name))[-601:]
 b=rows(base/('truth'+name))
 return [[x[2],*x[3:]] for x in a],{k:[[x[7],*x[10:]] for x in b if x[1]==k] for k in (1,2,5,6)}
def main():
 for label in ['protocol','freeze','analysis']:verify(label)
 z=loadmodes()
 cases=[]
 for s in speeds:
  for age in ages:
   name=f'{s}_0_{age}.txt'
   if not Path('truth'+name).exists():continue
   a,f=read(name); old,b=read(name,'original')
   cases.append(dict(s=s,age=age,projection={str(k):comparison(a,z[s,age,k]) for k in orders},
      launch_tangent=comparison(old,a),
      records=[dict(k=k,matched=comparison(f[k],z[s,age,96],k),transfer=comparison(b[k],z[s,age,96],k),
      varied=comparison(f[k],a,k),original_varied=comparison(b[k],old,k),launch_target=comparison(b[k],f[k])) for k in [1,2,5,6]]))
 name='results.json' if len(cases)==6 else 'partial.json'
 Path(name).write_text(json.dumps(cases,indent=2,allow_nan=False)+'\n')
 def show(group):
  y=sum(group,[])
  if not y:return
  print('class fine mean clock local',*[sum(all(f(r) for r in q) for q in group) for f in [lambda v:v['full']['errors']==0,lambda v:v['full']['fine'],lambda v:v['mean'],lambda v:v['clock'],lambda v:v['local']]])
  print('center, complex, peak, carrier drift, tag drift, local tag',*(max(f(r) for r in y) for f in [lambda v:v['center'],lambda v:v['complex'],lambda v:v['full']['peak'],lambda v:v['carrier']['drift'],lambda v:v['tag']['drift'],lambda v:v['tag']['local']]))
 for order in orders:
  print(order);show([[q['projection'][str(order)]] for q in cases])
 print('launch_tangent');show([[q['launch_tangent']] for q in cases])
 for k in ['launch_target','varied','original_varied','matched','transfer']:
  print(k);show([[v[k] for v in q['records']] for q in cases])
if __name__=='__main__':main()
