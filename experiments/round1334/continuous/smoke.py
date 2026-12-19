from pathlib import Path
import base64,subprocess
code=Path('fit.py').read_text()+Path('analyze.py').read_text().replace('from fit import continuous','').replace('[.3125,.4375,.53125,.59375,.65625][i]','i/4').replace('[1334,seed','[1313,seed').split('digest,rows=run')[0]+'''
digest,rows=run("1.25_1_0.125_1_1_121.raw")
for x in rows:print(x["lam"],x["noise"],x["estimate"],x["B"],x["joint"])
'''
payload=base64.b64encode(code.encode()).decode()
subprocess.run(['mier-connect','ssh','cloudml2','--',f'cd /dev/shm/ae1313 && echo {payload} | base64 -d | OPENBLAS_NUM_THREADS=1 python3 -'],check=True)
