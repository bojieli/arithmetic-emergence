import csv,numpy as np
from pathlib import Path
old=Path('score.py').read_text()
exec(old.replace("name+'.txt'","name+'.more'").replace('==18','==2').replace('scores.csv','extra.csv'))
for b in [1,-1]:
 rows=[]
 for line in Path('../../round1091/memory/final/lane'+str(2+(b<0))+'.txt').read_text().splitlines():
  rows.append(list(map(float,line.split()[3:])))
 z=data['native']['fine',4,b]
 delta=abs(z-np.array(rows))
 print('native archive J/ref, E/E0',max(delta[:,1])/ref,delta[:,4:].max()/rows[0][4])
