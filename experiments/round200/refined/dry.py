"""Check indexing with R182 records, using synthetic zeros for the missing emitter-only control."""
import tempfile,shutil,os
from analyze import *
with tempfile.TemporaryDirectory() as folder:
 for f in ['small.bin','small.json','coarse-flat.json']:shutil.copy(f,folder)
 os.chdir(folder)
 flat=json.load(open('coarse-flat.json'))
 old=unpack('small.bin',301*490*4)
 vals=array('d')
 with open('coarse.log','w') as lg:
  for mode,s in trials('coarse'):
   print('trial',mode,s,file=lg)
   for i in range(241):
    for w in (18,20,22):
     for a in [0,1]:
      for b in range(-26,27,2):
       j=(mode*2+int(s<0))*301*490+(w-14)//2*70+a*35+b//2+17+490*i
       y=old[j] if mode<4 and s else flat[f'{mode}/{s}'][i][(w-18)//2] if mode==4 else 0.
       vals.append(y)
 with open('coarse.bin','wb') as f:vals.tofile(f)
 study('coarse')
