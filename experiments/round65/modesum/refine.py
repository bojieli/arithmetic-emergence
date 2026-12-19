from run import *
import tempfile,subprocess,sys
def generate():
 with tempfile.TemporaryDirectory() as b:
  p=Path(b)/'large.cpp'
  p.write_text(Path('modes.cpp').read_text().replace('A(96,false),B(192,true)','A(192,false),B(384,true)').replace('for(int k:{8,24,48,96})','for(int k:{192})'))
  exe=Path(b)/'larger'
  subprocess.run(['c++','-O3','-std=c++17',str(p),'-o',str(exe)],check=True)
  with open('large.txt','w') as f, open('larger.log','w') as e:subprocess.run([str(exe)],stdout=f,stderr=e,check=True)
def mismatch():
 x,y=json.loads(Path('profiles.json').read_text())
 target={};r={}
 for mode in ('neutral','pilot'):
  sq=err=0.
  for i,a in enumerate(x['log']):
   u=min(i,500-i)
   g=1. if mode=='neutral' or i%5==0 else .30901699437494745
   for j,b in enumerate(y['log']):
    v=min(j,150-j)
    gauss=math.exp(-.05*.04*(u*u+v*v)/1.01)
    sq+=(g*gauss)**2
    err+=(g*(math.exp(a+b)-gauss))**2
  r[mode]=math.sqrt(err/sq)
 return r
def main():
 if '--generate' in sys.argv:generate()
 y={}
 for row in rows(Path('large.txt')):
  k,l,s,age,i=map(int,row[:5])
  assert k==192 and l==384
  v=y.setdefault((s,age),[])
  assert len(v)==i
  v.append(row[5:])
 assert len(y)==6 and all(len(v)==601 for v in y.values())
 q=dict(initial=mismatch(),records=[])
 for (s,age),z in y.items():
  name=f'spatial{s}_0_{age}.txt'
  a=[[x[2],*x[3:]] for x in rows(Path(name))[-601:]]
  b=[[x[2],*x[3:]] for x in rows(Path('original')/name)[-601:]]
  q['records'].append(dict(s=s,age=age,projection=comparison(a,z),launch_tangent=comparison(b,a)))
 Path('refinement.json').write_text(json.dumps(q,indent=2,allow_nan=False)+'\n')
 print(q['initial'])
 for k in ['projection','launch_tangent']:
  for case in q['records']:
   r=case[k]
   print(k,case['s'],case['age'],*[f'{v:.5g}' for v in [r['center'],r['complex'],r['carrier']['drift'],r['full']['peak'],r['tag']['local']]])
if __name__=='__main__':main()
