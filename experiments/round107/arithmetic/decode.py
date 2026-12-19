from explore import *
from concurrent.futures import ThreadPoolExecutor
import tempfile,subprocess,sys
jobs=[(48,q,12,g)for q in [1,-1,2] for g in [.008,-.008,.013,-.013]]+[(36,1,54,.001)]
def acquire():
 with tempfile.TemporaryDirectory() as t:
  exe=t+'/solve'
  subprocess.run(['c++','-std=c++17','-O3','solve.cpp','-o',exe],check=True)
  def job(row):
   i,c=row
   data=subprocess.check_output([exe,*map(str,c)])
   Path(str(200+i)+'.bin').write_bytes(data)
  with ThreadPoolExecutor(3) as pool:list(pool.map(job,enumerate(jobs)))
if __name__=='__main__':
 if '--acquire' in sys.argv:acquire()
 results=[]
 for i,c in enumerate(jobs):
  score=analyze(200+i,c)
  r=evaluate(200+i,c[0],c[1])
  assert all(t['first']==(2 if t['active'] else None) for t in score['results'])
  o=dict(case=c,old=score['summary']['correct'],new=sum(row[0] for row in r),gap=min(row[1] for row in r),silent=score['summary']['blank'],rows=r)
  results.append(o)
  print(c,o['old'],o['new'],o['gap'])
 print('total',*[sum(o[k] for o in results)for k in ['old','new','silent']])
 Path('decode.json').write_text(json.dumps(results,indent=1))
