from pathlib import Path
import initial,predict,json,hashlib
def compare(a,b):
 rows=json.loads(a)
 stored=json.loads(Path(b).read_text())
 return max(abs(x/y-1) for r,s in zip(rows,stored) for x,y in zip(r['primary'],s['primary']))
if __name__=='__main__':
 print('initial quadrature and step refinements',compare(initial.calculate(512,2000),'initial_blind.json'))
 print('primary predictor reproduction',compare(initial.calculate(1024),'initial_blind.json'))
 for n in [512,1024]:
  a=json.loads(predict.forecast(n));b=json.loads(Path(f'model{n}.json').read_text())
  print(n,max(abs(x/y-1) for r,s in zip(a,b) for x,y in zip(r['pred'],s['pred'])))
