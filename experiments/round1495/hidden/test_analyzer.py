import subprocess,base64,json
from pathlib import Path
from score import evaluate
source=Path('analyze.py').read_text().split('print(json.dumps(run(')[0]
source=source.replace("mode='r'","mode='c'").replace(' assert np.isfinite(a).all()',""" a[:,3:5]=a[:,1:3]
 assert np.isfinite(a).all()""")
tag='1.25_1_0.125_3_32_3201'
source+=f"\nprint(json.dumps(run('/dev/shm/ae1429/{tag}.raw'),allow_nan=False))"
cmd='cd /dev/shm/ae1466 && echo '+base64.b64encode(source.encode()).decode()+' | base64 -d | OPENBLAS_NUM_THREADS=1 python3'
data=json.loads(subprocess.check_output(['mier-connect','ssh','cloudml','--',cmd],timeout=150))
old=json.loads(Path('../../round1429/orthogonal/results/cloudml/'+tag+'.out').read_text())
checks,rows=evaluate(tag+'.out',data,old)
assert rows[0]['lateMax']==rows[0]['lateRatePPM']==rows[0]['lateEvenMax']==0
print('synthetic identical arms',len(checks),max(checks),rows[0])
