from refine import *
def scales():
 x,y=json.loads(Path('profiles.json').read_text())
 coeff=[]
 for mode in (0,1):
  a=b=c=0
  for i,h in enumerate(x['log']):
   fac=1. if not mode or i%5==0 else .30901699437494745
   for j,k in enumerate(y['log']):
    u,v=min(i,500-i),min(j,150-j)
    g=fac*math.exp(-.05*.04*(u*u+v*v)/1.01);s=fac*math.exp(h+k)
    a+=g*s;b+=s*s;c+=g*g
  coeff.append(dict(scale=a/b,remaining=math.sqrt(1-a*a/b/c)))
 return coeff
def predict():
 coef=scales()
 with tempfile.TemporaryDirectory() as b:
  p=Path(b)/'ls.cpp'
  p.write_text(Path('modes.cpp').read_text().replace('for(int k:{8,24,48,96})','for(int k:{96})').replace('=osc(s)*env;',f'=osc(s)*env*{coef[0]["scale"]};').replace('polar(.004*A.size*env,',f'polar(.004*A.size*env*{coef[1]["scale"]},'))
  exe=Path(b)/'ls'
  subprocess.run(['c++','-O3','-std=c++17',str(p),'-o',str(exe)],check=True)
  with open('projected.txt','w') as f,open('projected.log','w') as e:subprocess.run([str(exe)],stdout=f,stderr=e,check=True)
def main():
 if '--generate' in sys.argv:predict()
 data=dict(coeff=scales(),cases=[])
 print(data['coeff'])
 y={}
 for row in rows(Path('projected.txt')):
  k,l,s,age,i=map(int,row[:5])
  assert (k,l)==(96,192)
  z=y.setdefault((s,age),[]);assert len(z)==i
  z.append(row[5:])
 assert len(y)==6 and all(len(z)==601 for z in y.values())
 for (s,age),z in y.items():
  a,f=read(f'{s}_0_{age}.txt','original')
  p=dict(s=s,age=age,tangent=comparison(a,z),targets=[comparison(f[k],z,k) for k in sorted(f)])
  data['cases'].append(p)
  v=p['tangent']
  print(s,age,'tangent',v['center'],v['carrier']['drift'],v['full']['peak'],v['tag']['local'],'finite',*[max(q[key]['peak'] for q in p['targets']) for key in ['full','late']],max(q['tag']['local'] for q in p['targets']))
 for name in ['mean','clock','local']:
  print(name,sum(all(q[name] for q in p['targets']) for p in data['cases']))
 print('fine',sum(all(q['full']['fine'] for q in p['targets']) for p in data['cases']))
 Path('projected.json').write_text(json.dumps(data,indent=2,allow_nan=False)+'\n')
if __name__=='__main__':main()
