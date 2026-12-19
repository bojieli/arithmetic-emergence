from pathlib import Path
import tarfile,numpy as np
pred={.394591845:5.918915645661717e-09,.4089:3.1649825075174265e-07,.412:1.4947771291482655e-09}
from io import BytesIO
for name in ['long','extension']:
 if not Path(name+'.tar.gz').exists():continue
 with tarfile.open(name+'.tar.gz') as tar:
  for f in tar.getmembers():
   if not f.name.endswith('.npz'):continue
   w=float(f.name[1:].split('_')[0]);P=pred[w]
   d=np.load(BytesIO(tar.extractfile(f).read()))
   x=d['mean'].reshape(-1,100,10).mean(1)
   y=(x[-1]-x[1])/((len(x)-2)*10000)
   print(f.name,*['%.8g'%k for k in [y[6]/P,-y[3]/P,y[9]*w/P,(y[8]+y[9])*w/P,d['lo'][:,2].min()/d['start'][4]]])
