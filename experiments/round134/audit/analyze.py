from generate import *
import cmath,statistics
def read(p):return json.loads(Path(str(p)+'.json').read_text())
def guess(z,t=1e-12):return 3*round(5*cmath.phase(z*z)/math.tau)%5 if abs(z)>t else None
def dist(z,truth):return abs(math.remainder(cmath.phase(z*z)-2*math.tau*truth/5,math.tau))
free={(d,s,L):[(complex(float(z[0]),float(z[1])),float(z[2]))for z in records]for (d,s,L,prec),records in read('free')}
obs={}
for key,row in read('modal'):
 d,q,a,b,s,g,L,c,A,t=key
 entries=[]
 for i,(n,x,y,z,w,u,v,m,pos,peak)in enumerate(row):
  assert n==[0,12,24,32,40][i]*d
  f=free[d,s,L][i][0] if c else 0j
  sig=complex(u,v)
  entries.append(dict(Z=complex(x,y),C=f+sig,free=f,change=sig,mass=m,pos=pos,peak=peak,drift=abs(complex(z,w)-f),rel=(f+sig)*20/m if m>1e-6 else 0j))
 obs[tuple(key)]=entries
def parent():
 for key,(_,row) in zip(primary(),read(data/'results')):
  yield key,[(complex(*r['Z']),complex(*r['C']),r['mass'],r['pos'])for r in row]
 for key,(_,row)in zip(contrast(),read(data/'contrast')['cases']):
  yield key,[(complex(x,y),complex(u,v),m,pos)for n,peak,x,y,u,v,m,pos in row]
errors=[]
for key,row in parent():
 for i,((z,c,m,pos),x)in enumerate(zip(row,obs[key])):
  errors.append(dict(job=key,idx=i,mean=abs(x['Z']-z),intensity=abs(x['C']-c),mass=abs(x['mass']-m),pos=abs(x['pos']-pos),contrast=abs(x['rel']-20*c/m)if m>1e-6 else 0,read_different=guess(x['C'])!=guess(c),relative_different=guess(x['rel'])!=(guess(20*c/m)if m>1e-6 else None)))
out={}
for i in [3,None]:
 err=[e for e in errors if i==None or e['idx']==i]
 out['compare_'+str(i)]=dict(n=len(err),**{k:max(e[k]for e in err)for k in ['mean','intensity','mass','pos','contrast']},**{k:sum(e[k]for e in err)for k in ['read_different','relative_different']})
 print(out['compare_'+str(i)])
def grid(d=8,q=1,s=1,L=40,c=.15,g=.001,A=.25,t=0,pairs=None):
 pairs=pairs if pairs!=None else [(a,b) for a in range(5)for b in range(5)]
 return [(q*a*b+t,(d,q,a,b,s,g,L,c,A,t))for a,b in pairs]
def summary(jobs,idx=3):
 z=[(target%5,obs[key][idx])for target,key in jobs]
 r=dict(n=len(z))
 for key in ['Z','C','rel']:
  r[key]=dict(correct=sum(guess(x[key])==t for t,x in z),silent=sum(guess(x[key])==None for _,x in z),min=min(abs(x[key])for _,x in z),max=max(abs(x[key])for _,x in z),max_angle=max(dist(x[key],t)for t,x in z),pass10=sum(guess(x[key],1e-10)==t for t,x in z),silent10=sum(guess(x[key],1e-10)==None for _,x in z))
 return r
g={}
pairs=[(2,b)for b in range(5)]
for A in [.25,1.5]:
 for kind,jobs in [('main',grid(A=A)),('missing',grid(A=A,pairs=[(a,b)for a in range(-1,5)for b in range(-1,5)if min(a,b)<0])),('reversed',grid(q=-1,A=A,pairs=pairs)),('flat',grid(q=0,A=A,pairs=pairs)),('zero',grid(A=A,pairs=pairs,g=0))]:
  g[str(A)+' '+kind]=summary(jobs)
for k,x in [('negative',grid(A=-1.5)),('absent clock',grid(c=0)),('shift',grid(A=1.5,pairs=pairs,t=1)),('reversed clock',grid(A=1.5,s=-1,pairs=pairs)),('stopped clock',grid(A=1.5,s=0,pairs=pairs)),('coarse',grid(d=4,A=1.5,pairs=pairs)),('fine',grid(d=16,A=1.5,pairs=pairs)),('coarse false',grid(d=4,g=0,pairs=pairs)),('bigger',grid(L=80,pairs=pairs[:3]))]:
 g[k]=summary(x)
out['groups']=g
for k,v in g.items():print(k,[(v[u]['correct'],v[u]['silent'])for u in ['Z','C','rel']],v['rel']['min'],v['rel']['max'])
out['times']={str(A):[summary(grid(A=A),i)for i in range(5)]for A in [.25,1.5]}
out['refinement']=[]
for d in [4,5,6,7,8,10,12,16]:
 base=obs[d,1,-1,-1,1,.001,40,.15,.25,0][3]
 for A in [.25,1.5]:
  v=obs[d,1,2,2,1,.001,40,.15,A,0][3]
  diff=(v['change']-base['change'])*20/v['mass']
  out['refinement'].append(dict(d=d,A=A,free=abs(v['free']),clock_only=abs(base['C']),drift=v['drift'],raw=abs(v['rel']),read=guess(v['rel']),diagnostic=abs(diff),diagnostic_angle=dist(diff,4),mean=abs(v['Z']),ratio=abs(v['C']/v['Z'])))
  if A==1.5:print(d,abs(v['free']),abs(base['C']),abs(diff),dist(diff,4),guess(v['rel']))
for A in [.25,1.5]:print('raw',g[str(A)+' main'])
print('total',len(obs))
Path('results.json').write_text(json.dumps(out,indent=1))
# Controls have no valid product even if their numerically reported residue equals nominal target.
for name in ['coarse false','0.25 zero','1.5 zero','0.25 missing','1.5 missing']:
 for key in ['Z','C','rel']:
  row=g[name][key]
  row['false_triggers']=g[name]['n']-row['silent']
  row['correct']=row['silent']
  row['pass10']=row['silent10']
  row.pop('max_angle')
out['direct_remainder_checks']=[]
for i in range(5):
 u=[(obs[key][i],target)for target,key in grid()]
 v=[(obs[key][i],target)for target,key in grid(A=1.5)]
 out['direct_remainder_checks'].append(dict(i=i,ratios=[abs(j['change']/x['change'])if x['change']else None for (x,_),(j,_) in zip(u,v)],clock_to_mean=[abs(t['C']/t['Z'])if t['Z']else None for t,_ in u],maximum_change_under_inversion=max(abs(obs[k][i]['change']-j['change'])for (_,k),(j,_)in zip(grid(A=-1.5),v))))
Path('results.json').write_text(json.dumps(out,indent=1))
