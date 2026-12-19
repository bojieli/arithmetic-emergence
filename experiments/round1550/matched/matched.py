from pathlib import Path
import json,numpy as np,runpy
api=runpy.run_path('../../round1517/prospective/score.py')
baseline=api['metrics']
gains,decode=api['gains'],api['decode']
def build():
 training=[]
 for run,group in zip([1392,1343],api['training'],strict=True):
  f,=Path('../../round1550/matched/results',str(run)).glob('*/*.out')
  scale=np.array(json.loads(f.read_text()))[:,None,:]
  assert scale.shape==(2,1,2) and (scale>0).all()
  training.append(dict(site=group['site'],observer=group['observer']*scale))
 env={'np':np,'training':training}
 src=Path('../../round1517/prospective/score.py').read_text()
 exec(src[src.index('def mapping'):src.index('def evaluate')],env)
 return env['metrics']
matched=build()
