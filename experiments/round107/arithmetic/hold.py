from factor import *
from concurrent.futures import ThreadPoolExecutor
import tempfile,subprocess,sys
jobs=[(l,q,e,threshold(l,e)*sign)for l,e,q in [(12,8,1),(48,10,1),(84,20,1),(36,35,-1),(48,20,2)]for sign in [.999,1.001]]
def simulate():
 with tempfile.TemporaryDirectory() as t:
  exe=t+'/solve'
  subprocess.run(['c++','-std=c++17','-O3','solve.cpp','-o',exe],check=True)
  def job(row):
   i,c=row
   data=subprocess.check_output([exe,*map(str,c)])
   Path(str(100+i)+'.bin').write_bytes(data)
  with ThreadPoolExecutor(3) as pool:list(pool.map(job,enumerate(jobs)))
if __name__=='__main__':
 if '--acquire' in sys.argv:simulate()
 out=[]
 for i,(l,q,e,g) in enumerate(jobs):
  a=analyze(100+i,(l,q,e,g))
  miss=[];err=[];fail=[];forecast=[]
  for r in a['results']:
   if not r['active']:continue
   X,Y,G=pred(l,q,e,g,r['a'],r['b'])
   theta=cmath.phase(-(X+G*ratio(e))**2*Y.conjugate())
   err.append(abs(remainder(theta-r['angle'],2*pi)))
   miss.append(abs(complex(*r['explicit1'])/(G*ratio(e))-1))
   if r['truth']!=r['guess']:fail.append([r['a'],r['b']])
   if r['b'] in (2,3) and r['truth'] in (2,3) and i%2:forecast.append([r['a'],r['b']])
  score=a['summary']
  a.update(phase=max(err),explicit=max(miss),fail=fail,forecast=forecast)
  print(l,q,e,g,score['correct'],score['blank'],max(err),max(miss),fail,forecast==fail)
  out.append(a)
 Path('hold.json').write_text(json.dumps(out,indent=1))
