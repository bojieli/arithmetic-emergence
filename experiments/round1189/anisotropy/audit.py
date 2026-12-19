"""R1182 verification on secondary R1185 and R1187 heavy apertures."""
import os,sys
from pathlib import Path
import numpy as np
sys.path.insert(0,'../../round1182/light')
import receiver,certify
for r in [1185,1187]:
 folder=Path(f'observed/{r}')
 dataset=folder/'readings'
 rest=Path('../../round1182/light/readings/k2rest.npz')
 if not (dataset/rest.name).exists():(dataset/rest.name).write_bytes(rest.read_bytes())
 src=Path('../../round1182/light/receiver.py').read_text().replace('../../round1148/space/',str(Path('../../round1148/space').absolute())+'/').replace('../heavy/',str(Path(f'../../round{r}/heavy').absolute())+'/')
 os.chdir(folder)
 ns={'__name__':'runner'}
 exec(compile(src,'receiver.py','exec'),ns)
 ns['run'](2)
 certify.verify(2,'.','heavy',1/np.sqrt(5),2/3)
 os.chdir('../..')
