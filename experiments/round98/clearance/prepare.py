from pathlib import Path
import json
src=Path('../../round96/core')
s=(src/'matter.cu').read_text().replace('clip3((r-35)/13)+clip3((z-60)/32)','clip3((r-22)/11)+clip3((z-39)/19)')
assert '(r-22)' in s
Path('matter.cu').write_text(s)
s=(src/'launch.py').read_text().replace('import subprocess','import os,subprocess').replace('export CUDA_VISIBLE_DEVICES=0','export CUDA_VISIBLE_DEVICES="""+str(int(os.environ["GPU"]))+"""').replace('[0,1,2,3]','[0,1,2]')
Path('launch.py').write_text(s)
Path('cases.json').write_text(json.dumps(json.loads((src/'cases.json').read_text())[:3],indent=1)+'\n')
s=(src/'run.py').read_text().replace('70 if case==3 else 60','39')
s=s.split('def run():')[0]
Path('reduce.py').write_text(s)
