from pathlib import Path
import numpy as np,csv
def measure(law,fam,start,k,fine):
 if fine:path=Path(law)/f'{fam}_rest_0.0_1000_1.0_0.025_70.npz'
 elif law=='native':path=Path('../../round518/breath/r503_4')/f'{fam}_rest_2100_1.5_0.05_70.trace.npz'
 else:path=Path('../../round595/equilibrium')/f'{fam}_rest_0.0_1000_1.5_0.05_70.npz'
 t=np.arange(start,951)
 with np.load(path) as d:return abs(np.polyfit(t,d[k][t],1)[0])
def get(fine,start,k):
 def ratio(law):return measure(law,'mixed',start,k,fine)/measure(law,'pure',start,k,fine)
 return 1e6*(ratio('alt')/ratio('native')-1)
pred=1e6*(.39426322497197025/.39466277994123-1)
with open('scores.csv','w') as f:
 w=csv.writer(f)
 w.writerow(['start','channel','staticPPM','coarsePPM','finePPM','passes'])
 for start in [200,400]:
  for k in ['phase','pc']:
   coarse=get(False,start,k)
   try:fine=get(True,start,k);ok=max(abs(fine-coarse),abs(fine-pred))<10
   except FileNotFoundError:fine=ok=None
   w.writerow([start,k,pred,coarse,fine,ok]);print(start,k,pred,coarse,fine,ok)
