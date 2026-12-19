import json,subprocess,sys
from pathlib import Path
cases=json.loads(Path('schedule.json').read_text())[:4]
code=Path('independent.py').read_text().replace("json.loads(Path('schedule.json').read_text())",repr(cases))
s=subprocess.check_output(['ssh','-T','-o','BatchMode=yes','cloudml','CUDA_VISIBLE_DEVICES=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -'],input=code,text=True)
if '--verify' in sys.argv:assert json.loads(s)==json.loads(Path('independent.json').read_text())
else:Path('independent.json').write_text(s)
