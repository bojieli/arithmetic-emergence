from pathlib import Path
import glob,numpy as np
exec(Path('fit.py').read_text().split('def compare')[0])
for f in sorted(glob.glob('r526/*_0.005_*.npz')):
 for k in ('kick','rest','boost'):
  paths=[f.replace('kick',k).replace('r526/','r518_4/' if k!='kick' else 'r526/').replace('_0.005_',sig) for sig in ('_0.005_','_-0.005_')]
  if k=='kick':paths+=[f.replace('r526/','r503_4/').replace('_0.005_','_')]
  for start in [100,200,400]:
   y=[];q=(np.arange(2101)>=start)&(np.arange(2101)<=2050)
   t=np.arange(2101)[q]
   for p in paths:
    a=np.load(p)
    y.append(np.log(a['amp'][q]))
   y.append(y[0]-y[1])
   print(f.split('/')[1].split('_')[0],k,start,'+ - base(if kick) diff',np.round([fit(t,z)[:3] for z in y],5).tolist())
