import run
from run import *
def cases():
 R=random.Random(310102)
 for n in (36,48,72,96,144,180,240,300):
  configs=[]
  for i in range(36):
   a,b=R.random()*tau,R.random()*tau
   configs.append([a,b,a,a,R.randrange(n*5),3])
  for mask in [3,2,1,0]:
   yield n,'mask'+str(mask),1,[c[:-1]+[mask] for c in configs]
def check(r):
 m=int(r['name'][-1]);counts=[0]*6;errors=[]
 for x in r['runs']:
  t=x['t'];v=x['frames']
  for i in range(2):
   kw='absolute' if not i else 'relative'
   def test(d):return d[0]!=None and (not i or min(d[3][:3])>.5*max(d[3][:3]))
   first=next((j for j,d in enumerate(v) if test(d)),None)
   x[kw]=first
   if t==None:
    counts[3*i+2]+=first!=None
   elif m==3:
    counts[3*i]+=first==t and v[t][0]==x['target']
    errors.append(x['err'])
   else:
    counts[3*i]+=first!=None
    counts[3*i+1]+=test(v[t])
 r['counts']=counts
 print('score',r['N'],m,counts,max(errors,default=0),flush=True)
 return r
if __name__=='__main__':
 with tempfile.TemporaryDirectory() as d:
  run.exe=d+'/sim'
  run.acquire='--fresh' in sys.argv
  if run.acquire:
   src=Path('meet.cpp').read_text().replace('if(pilots){','if(pilots&1){').replace('     u[id(35','    }\n    if(pilots&2){\n     u[id(35')
   src=src.replace('(z+q*x+50)%5','(z+5+(q>0?x%5:0))%5').replace('(z-q*x+50)%5','(z+5-(q>0?x%5:0))%5')
   Path(run.exe+'.cpp').write_text(src)
   subprocess.run(['c++','-O3','-std=c++17',run.exe+'.cpp','-o',run.exe],check=True)
  with ThreadPoolExecutor(5) as p:res=list(p.map(check,p.map(calc,cases())))
 Path('ratio.json').write_text(json.dumps(res,indent=1))
