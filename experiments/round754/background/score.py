from pathlib import Path
import numpy as np
for h in ('.04','.02'):
 tag=f'tour_vacuum_.0003_{h}'
 if not Path(tag+'.txt').exists():continue
 a=np.loadtxt(tag+'.txt')
 assert a.shape==(241,5) and np.isfinite(a).all()
 b=np.loadtxt(tag+'.log',usecols=(1,2,3,4,5))
 p=np.loadtxt('../../round750/gradient/tour_boost_.0003_'+h+'.log',usecols=(1,2,3,4,5))
 print(h,'bg amplitude',np.sqrt(a[:,1].max()),'max scalar departure',a[:,3].max())
 print('power fraction',b[:,2]/p[:,2],'initial second moment fraction',b[0,2]*(b[0,4]**2+(b[0,1]-p[0,1])**2)/(p[0,2]*p[0,4]**2))
