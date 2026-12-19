import sys
sys.path.insert(0,'../../round793/phase')
from estimators import *
K=np.loadtxt('../../round786/speeds/coefficients.txt')
for law,n,u in [('tour',771,.73251581737),('balanced',769,.71477464589)]:
 k=K[(K[:,0]==n)&(K[:,1]==.04)][0,2:5]
 speeds=np.r_[np.sqrt(k),u,c]
 print(law,'neutral coherent independent calibrated transverse',speeds)
 rows=[]
 for tag in ['mixed','pure']:
  def rates(m):return evaluate(Path('../../round798/transfer')/tag/f'{law}_{m}_.04_1_240.txt',[.23,.55],96)[0,:2]
  w=rates('0')[1]
  for m in ['.15','.30','.42','.50']:
   v,b=rates(m);err=b/w-np.sqrt(1-(v/speeds)**2)
   print(tag,m,err)
   if m!='.50':rows.append(err)
 print('peak',np.max(np.abs(rows),axis=0),'rms',np.mean(np.square(rows),axis=0)**.5)
