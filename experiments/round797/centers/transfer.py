import numpy as np
from pathlib import Path
d={}
for row in Path('full.txt').read_text().splitlines()[1:]:
    law,D,dr,start,mode,kind,R,*x=row.split()
    d[law,int(D),int(dr),int(start),mode,kind,int(R)]=np.array(x,float)
for D in [200,320]:
 for dr in [1,2]:
    if ('tour',D,dr,560,'fixed','both',40) not in d or ('xy',D,dr,560,'fixed','both',40) not in d:continue
    for label in ['pos','both','axis']:
        for mode in ['fixed','phase','multi','bare']:
            if mode in ['phase','multi'] and dr==1:continue
            if dr==1 and label=='axis':continue
            v=[]
            for start in [560,600]:
                u=[]
                for R in ([28,36,42] if label=='axis' else [32,40,44]):
                     a,b=(d[law,D,dr,start,mode,label,R]for law in ['xy','tour'])
                     u.append(a[1]/b[1])
                v.append(u)
            print(D,dr,label,mode,'XY/tour K',*np.round(np.ravel(v),6),'range',np.min(v),np.max(v))
