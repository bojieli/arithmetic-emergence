import numpy as np
from pathlib import Path
print('run 4TB_Acore/Ainit 4TB_Acore/Acurrent 4TB_Ecore/Einit late_core/Ainit late_core/Acurrent late_Ecore/Einit late_A/Ainit late_A2/Ainit late_export/Einit max_budget_error')
for name in ['sys16','wide16','half16','free16','noseed16']:
 a=np.loadtxt(name+'.txt')
 assert a.shape[1]==31 and a[-1,0]==800
 t=a[:,0]/78.93747
 i=np.argmin(abs(t-4))
 x=np.array([a[:,7]/a[0,1],a[:,7]/a[:,1],a[:,30]/a[0,11],a[:,1]/a[0,1],a[:,2]/a[0,1],a[:,12]/a[0,11]])
 print(name,*np.round(x[:3,i],6),*np.round(x[:,t>=t[-1]-3].mean(axis=1),6),max(abs((a[:,11]+a[:,12])/a[0,11]-1)))
