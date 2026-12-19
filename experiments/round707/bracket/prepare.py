from pathlib import Path
s=Path('../../round703/switch/prepare.py').read_text()
s=s.replace("[('lo',.412,[1,2]),('hi',.414,[1,2])]","[('a',.41320446,[1]),('b',.413285,[1]),('c',.41335446,[1]),('d',.41350446,[1])]")
s=s.replace('round666/window','round677/crossover').replace("tag=='lo'","tag=='a'")
s=s.replace('U[:,branch,None]','(U[:,1,None]+U[:,2,None])/np.sqrt(2)').replace("f'{tag}{branch}.bin'","f'{tag}.bin'")
exec(s)
from pathlib import Path
import numpy as np
with open('forecast.replay','w') as f:
 print('case omega Omega1 Omega2 g01 g11 g1 g02 g12 g2 ratio',file=f)
 for key,w in zip('abcd',[.41320446,.413285,.41335446,.41350446]):
  rows=[]
  for file in ('direct','extra'):
   for line in Path(f'../../round677/crossover/{file}.txt').read_text().splitlines():
    if line.startswith('CHECK '+str(w)+' '):rows.append(list(map(float,line.split()[1:])))
  y,z=sorted(rows,key=lambda row:row[2])
  print(key,w,y[3],z[3],*y[4:],*z[4:],z[-1]/y[-1],file=f)
