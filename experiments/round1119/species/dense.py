from run import *
def one(item):
 s,dt,a=item
 n=name(s,1,dt,a,600)
 with open('dense/'+n+'.bin','wb') as f,open('dense/'+n+'.energy','wb') as e:
  subprocess.run(['./fast',*map(str,[*cases[s],1,dt,a,600])],stdout=f,stderr=e,check=True)
 print(n,flush=True)
if __name__=='__main__':
 Path('dense').mkdir(exist_ok=True)
 plans=[(k,d,a) for d in [.1,.05,.025] for k in ['first','second','scaled','mix1','mix2'] for a in [0,.001,-.001]]
 with ThreadPoolExecutor(5) as pool:list(pool.map(one,plans))
