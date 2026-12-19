import subprocess,base64
src="""from pathlib import Path
import tempfile,subprocess,json,numpy as np,base64
old=Path('/dev/shm/ae1466/1.25_1_0.125_3_32_3201.raw')
with tempfile.TemporaryDirectory(dir='.') as d:
 p=Path(d)/(old.stem+'_0.006.raw')
 p.symlink_to(old)
 a=json.loads(subprocess.check_output(['python3','analyze.py',str(p)]))
 b=json.loads(old.with_suffix('.out').read_text())
 assert a['sha256']==a['reference']==b['sha256']
 assert a['rows']==b['rows'] and a['metrics']==b['metrics']
 y=np.frombuffer(base64.b64decode(a['change']),dtype='<f8')
 assert len(y)==30001 and abs(abs(y).max()-b['metrics']['lateMax'])<1e-9
 print('Archived R1466 seed 3201 matched all',len(a['rows']),'rows and all metrics. Late samples',len(y))
"""
subprocess.run(['mier-connect','ssh','cloudml','--','cd /dev/shm/ae1526 && echo '+base64.b64encode(src.encode()).decode()+'|base64 -d|OPENBLAS_NUM_THREADS=1 python3'],check=True)
