from score import *
def summary(case):
 q=np.load(case+'.npz')
 print(case)
 for name in ['W','M','M-W']:
  print(name,'odd / even mean and rate')
  for key in ('age','pred_age','x','pred_x','identity','motion_age','fixed','path1','path11','path31'):
   u,v=[1e6*q[f'{s}_{name}_{key}'] for s in ['odd','even']]
   print(key,*np.round([g for y in (u,v) for g in [np.mean(y[540:]),slopes(y,540),slopes(y,600),y[-1]]],3))
 with open('score.csv') as f: rows=list(csv.DictReader(f))
 for name in ['W','M','M-W']:
  for s in ['odd','even']:
   for key in ['age','x','identity']:
    z=[r for r in rows if r['case']==case and r['receiver']==name and r['sign']==s and r['quantity']==key]
    print(name,s,key,'R28/36/42 spreads of means, rates 540 and 600',*[round(np.ptp([float(r[k]) for r in z])*1e6,6) for k in ['late','slope540','slope600']])
def compare(a,b,powers):
 print('compare',a,b)
 for name in ['W','M','M-W']:
  for s,scale in zip(['odd','even'],powers):
   for key in ['x','age','da','dx','fixed']:
    k=f'{s}_{name}_{key}'
    y=(np.load(a+'.npz')[k]-np.load(b+'.npz')[k]*scale)*1e6
    print(name,s,key,'mean/RMS/540-720 slope/600-720 slope',*np.round([y[540:].mean(),rms(y[540:]),slopes(y,540),slopes(y,600)],6))
available={row['case'] for row in csv.DictReader(open('score.csv'))}
for case in profiles:
 if case in available:summary(case)
if {'single','quarter'}<=available:compare('single','quarter',(4,16))
if {'single','opposed'}<=available:compare('single','opposed',(1,1))
