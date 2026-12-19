from step import *
from compact import score
for key in 'cd':
 dt=.05
 name=f'{key}_.05'
 if not Path('triple_'+name+'.npz').exists():continue
 d=np.load(name+'.npz');base=np.load('../../round714/matched/'+name+'.npz')
 extra=np.load('triple_'+name+'.npz')
 eq=Path('base_'+name+'.sha').read_text()==Path('null_'+name+'.sha').read_text()
 print(key,'carrier trace equal',eq,'peak massless amplitude',extra['unif'],'carrier shift',d['w0'][0]-base['w0'][0])
 row=values()[key,dt]
 true=np.array([row[j][2] for j in [1,2]])*1e12
 print('target growth',true)
 pred=np.array([row[j][-1] for j in [1,2]])*1e12
 print('target projected',pred)
 for r in [52,76]:
  b=score(base['w0'],base['z0'][0],dt,r)
  for tag,y in [('two',d['z0'][0]),('three',extra['q'])]:
   a=score(d['w0'],y,dt,r)
   g=a[[2,6]]*1e12
   print(tag,r,'projected',g,'error %',100*(g/pred-1),'j-1 ratio vs R714',a[[1,5]]/b[[1,5]],'mode2/mode1',a[-1])
 x=np.load('drift_'+name+'.npz')['x200000'][:,:,0];t=np.log(x[-1]/x[0])*5e6
 z=np.load('fit_'+name+'.npz')['w100000_500000_1'][:,0].real*1e12
 print('slope',t,'error %',100*(t/true-1),'envelope',z,'error %',100*(z/true-1))
