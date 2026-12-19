from pathlib import Path
import numpy as np
header=Path('../../round640/full/weak_1e-05.bin').read_bytes()[:4375*4+7*8]
for fam in ('gaussian','random','higher','rest'):
 a=np.fromfile('../../round654/formation/'+fam+'_1e-05.bin',offset=625*4+5*8).reshape(2,125,801)
 r=np.arange(801)
 for eps in (0,1e-5,1e-3):
  seed=np.random.default_rng(640).normal(size=(2,5,125,1));seed-=seed.mean(1,keepdims=True)
  x=a[:,None]+eps*seed*np.array([1,.4])[:,None,None,None]*r*np.exp(-r*r/288)
  with open(f'{fam}_{eps}.bin','wb') as fp:fp.write(header);x.tofile(fp)
