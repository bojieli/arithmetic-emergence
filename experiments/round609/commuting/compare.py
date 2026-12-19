from pathlib import Path
import numpy as np,csv
refs={(r['family'],int(r['start'])):float(r['rest_freq']) for r in csv.DictReader(open('../../round602/abelian/scores.csv')) if r['tag']=='native' and r['track']=='peak'}
for line in open('pre611.txt'):
 f,m,l,h,_,pred,*_=line.split()
 if m=='mapped':continue
 p=next(Path('../../round611').glob(f'*/{f}_{m}_rest_0.0_*.npz'),None)
 if p is None:continue
 t=np.arange(int(l),int(h)+1);d=np.load(p)
 shift=1e6*(abs(np.polyfit(t,d['phase'][t],1)[0])/refs[f,int(l)]-1)
 print(f,m,l,'radial',pred,'axial',round(shift,5),'delta',round(shift-float(pred),5))
