import sys
sys.path.insert(0,'../../round649/formation')
from run import *
for seed in (658,659,660,661):
 for kind in ('selected','random'):
  with open(f'{kind}{seed}_1e-05.bin','wb') as f:
   idx.tofile(f);w.tofile(f);launch(kind,70,14,1,seed,noise=1e-5).tofile(f)
