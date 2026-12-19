from pathlib import Path
import numpy as np
all=[]
for j in [646,647,651]:
 scores=[]
 for file in Path('../../round'+str(j)).glob('*/*_.05.txt'):
  parity,seed,_=file.stem.split('_');key={'all':'full','odd':'odd','even':'even'}[parity]
  f='forecast.txt' if j==646 else 'second.txt'
  match=next(row.split() for row in open(f) if row.startswith(seed+' ') and (j!=646 or row.split()[1]==key))
  predicted=int(match[4 if j==646 else 2]);t,E=np.loadtxt(file,usecols=(0,6)).T
  E/=np.median(E[(t>=5000)&(t<=20000)])
  if not np.any(E<.99):continue
  obs=t[E<.99][0]
  scores.append((seed,key,predicted,int(obs),100*(predicted/obs-1),100*(934000/obs-1)))
 print(j)
 for row in sorted(scores):print(*row[:4],*np.round(row[4:],4))
 if scores:
  print('mean errors',np.mean(abs(np.array([x[4:] for x in scores])),axis=0))
  all.extend(scores)
print('pooled',len(all),np.mean(abs(np.array([x[4:] for x in all])),axis=0))
