from compare import *
for p in ['D','H']:
 for d in [24,32,40]:
  t,_=readings(f'{p}{d}_0');u,_=readings(f'{p}{d}_1');i=load(f'{p}{d}_1')[1]
  assert len(u)>=sum(t<=d+24)
  print(p,d,len(u),len(t),i[2]/i[0]-1)
