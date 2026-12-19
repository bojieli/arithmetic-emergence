from theory import *
def compare(x,y):
 if isinstance(x,list):
  assert len(x)==len(y)
  for a,b in zip(x,y):compare(a,b)
 elif isinstance(x,dict):
  assert x.keys()==y.keys()
  for k in x:compare(x[k],y[k])
 elif isinstance(x,float):assert math.isclose(x,y,rel_tol=1e-7,abs_tol=2e-7),(x,y)
 else:assert x==y
if __name__=='__main__':
 here=Path(__file__).resolve().parent
 compare(json.loads((here/'predictions.json').read_text()),calculate())
 print("Recalculated all modal recurrences, continuum and fixed-wavelength forecasts")
