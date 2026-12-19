from pathlib import Path
import time,json,subprocess as sp,sys
r=int(sys.argv[1])
for i in range(120):
 if Path(f't{r}_12_250_0_0.triple').exists():break
 time.sleep(2)
else:raise TimeoutError
for s in ['31_3','0_0']:
 name=f't{r}_10_250_{s}'
 args=json.loads(Path(name+'.json').read_text())['args']
 print(name,flush=True)
 with open(name+'.triple.tmp','w') as out:sp.run(['./triple',*map(str,args)],stdout=out,check=True,timeout=500)
 Path(name+'.triple.tmp').rename(name+'.triple')
