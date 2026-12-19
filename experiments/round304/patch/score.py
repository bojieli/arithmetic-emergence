from choose import *
out=json.loads(Path('results.json').read_text())
ori=json.loads(Path('original.json').read_text())
new=json.loads(Path('patch.json').read_text())
assert choose(r['values'])==ori
assert choose(new['values'])==new['plans']
assert out['raw']['40/0']==new['values']
def assess(m,plan,skew):
 c=plan['times'];v=plan['target']
 siz=math.sqrt(sum(y*y for y in v))
 unit=[y/siz for y in v]
 limiting=None;g=100;fn=fp=0;noise=100
 for tag,row in m.items():
  values=[row[str(t)] for t in c]
  if isinstance(values[0],float):values=[[y] for y in values]
  elif not skew:values=[[y[2]] for y in values]
  aff=tag==r['ref']
  xx=100
  for yy in itertools.product(*values):
   length=math.sqrt(sum(x*x for x in yy))
   dot=abs(sum(x*y for x,y in zip(yy,unit)))/length
   delta=(plan['radius']-math.sqrt(max(0,2-2*dot)))*(1 if aff else -1)
   xx=min(delta,xx)
   noise=min(noise,delta*length/2/math.sqrt(len(c)))
  if xx<0:
   if aff:fn+=r['classes'][tag]
   else:fp+=r['classes'][tag]
  if xx<g:g=xx;limiting=tag
 return dict(margin=g,fp=fp,fn=fn,limiting=limiting,noise=max(noise,0))
summary={}
for key,m in out['raw'].items():
 R,d=key.split('/')
 smooth=out['raw'][R+'/0']
 err=max(abs((v if d=='0' else v[2])-smooth[tag][t]) for tag,row in m.items() for t,v in row.items())
 s={'smooth_error':err}
 for source,plans in [('ori',ori),('new',new['plans'])]:
  for k,p in plans.items():
   for skew in ([False,True] if d!='0' else [False]):
    s[f'{source}/{k}/'+('skew' if skew else 'exact')]=assess(m,p,skew)
 summary[key]=s
 print(key,round(err,6))
 for source in ('ori','new'):
  for label in (['exact','skew'] if d!='0' else ['exact']):
   print(source,label,*[(round(z['margin'],4),z['fn'],z['fp'],round(z['noise'],6)) for z in (s[f'{source}/{k}/{label}'] for k in (2,3,4))])
for R in (20,40,80):
 print('max pad',R,max(q['error'] for k,q in out['pad'].items() if k.split('/')[1]==str(R)))
Path('summary.json').write_text(json.dumps(summary,indent=1))
