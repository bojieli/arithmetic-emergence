from score import get
from pathlib import Path
import numpy as np
def report(name,start,end):
 cfg,a,y,m,A,B=get(name)
 t=y['t'];mask=(t>=start)&(t<=end)
 assert mask.sum()==(end-start)//2+1
 print(name,start,end,'init energy',round(a[0,11],5),'core mean,min,2R,export,angular',*np.round([y['ene1'][mask].mean(),y['ene1'][mask].min(),y['ene2'][mask].mean(),y['export'][mask][-1],y['anisotropy'][mask].max()],6))
for n in ['long1','long3','long4']:report(n,2400,3200)
for n in ['vol400_3','vol400_4','vol400_1','vol500_3','vol500_4','wide3','wide4','wide1']:
 report(n,600,800)
for n in sorted(Path('.').glob('pattern*.json')):report(n.stem,600,800)
