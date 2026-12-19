import product, tempfile, subprocess, json
from pathlib import Path
import cmath
with tempfile.TemporaryDirectory() as t:
 exe=t+'/product'
 subprocess.run(['c++','-std=c++17','-O3','-ffp-contract=off','product.cpp','-o',exe],check=True)
 tests=[product.analyze(exe,d,q) for d in range(13,17) for q in [1,-1,0]]
for test in tests:
 stat=dict()
 for threshold in (1e-10,1e-11):
  correct=wrong=faded=quiet=false=0
  for row in test['rows']:
   z=[[complex(*a) for a in w] for w in row['harmonics']]
   first=next((t for t in range(3) if min(map(abs,z[t]))>threshold),None)
   x,y=z[2]
   guess=round(cmath.phase(-x*x*y.conjugate())/product.delta)*3%5 if first==2 else None
   if row['truth']==None:
    if first==None: quiet+=1
    else: false+=1
   elif first==None: faded+=1
   elif guess==row['truth']: correct+=1
   else: wrong+=1
  stat[str(threshold)]=dict(correct=correct,wrong=wrong,faded=faded,quiet=quiet,false=false)
 print(test['d'],test['q'],stat)
 test['threshold']=stat
Path('follow.json').write_text(json.dumps(tests,indent=1)+'\n')
