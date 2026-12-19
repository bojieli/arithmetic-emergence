from pathlib import Path
import sys,traceback,os
base=Path(__file__).resolve().parents[2]
os.chdir(base/'round1174/prediction')
sys.path.insert(0,'.')
from controller import *
def check(r,nominal):
 tags=[r+'-axial',r+'-heavy']
 S,a=process(['1159-rest','1148-rest'],0,nominal)
 U,b=process(tags,1/5**.5,nominal)
 L,W=[PchipInterpolator(p,S,extrapolate=False)(q) for p,q in zip(a,b)]
 for name,y in [('L',L),('W',W),('W-L',U+W-L)]:
  assert np.isfinite(y).all()
  print(name,scan(y,U,1000),'long',scan(y,U,3000)['worst'],'late',scan(y[2000:],U[2000:],1000)['worst'],'whole',1e6*((y[-1]-y[2000])/(U[-1]-U[2000])-1))
for r in sys.argv[1:]:
 for nominal in [True,False]:
  print(r,'nominal',nominal)
  try:check(r,nominal)
  except AssertionError:
   print('UNSCORABLE')
   traceback.print_exc(file=sys.stdout)
