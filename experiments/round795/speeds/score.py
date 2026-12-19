import sys
sys.path.insert(0,'../../round793/phase')
from estimators import *
for law in ['tour','balanced']:
 def read(mode):
  p=Path('../../round792/mixing') if mode in ('boost','rest') else Path('.')
  return evaluate(p/f'{law}_{mode}_.04_1_240.txt',[.23,.55],96)
 rest=read('rest')
 rates=[]
 for mode in ['.15','.30','.42','boost']:
  try:b=read(mode)
  except FileNotFoundError:continue
  ratios=b[0,1:4]/rest[0,1:4]
  rates.append([b[0,0],*ratios,b[2,4]])
  print(law,mode,'v carrier delay raw positiveLate',rates[-1])
 if len(rates)==4:
  v,a,d,raw,p=np.array(rates).T
  u=v[-1]/np.sqrt(1-a[-1]**2)
  err=a-np.sqrt(1-(v/u)**2)
  print(law,'speed',u,'errors',err,'passes',np.max(abs(err))<.003,'polarization',np.all(np.diff(p)<0) if law=='tour' else np.min(p)>.99)
