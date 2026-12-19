from run import *
for tag,kind,E in [('gaussian','selected',14),('higher','selected',16),('random','random',14),('uniform','uniform',14),('rest','all',14),('random16','random',16)]:
 for noise in [0.,1e-5]:
   x=launch(kind,70,E,1,noise=noise)
   base=f'{tag}_{noise}.bin'
   with open(base,'wb') as f:
       idx.tofile(f);w.tofile(f);x.tofile(f)
   assert Path(base).stat().st_size==Path('../../round634/weak/weak_0.bin').stat().st_size
   print(base)
