from pathlib import Path
from launch_energy import energy
import numpy as np
ref=Path('../../round1185/heavy/overtone.cu').read_text()
assert ref.replace('wz2=wr2*(1-v*v)','wz2=wr2')==Path('overtone.cu').read_text()
args=Path('plan').read_text().split()
assert args[1:]==Path('../../round1185/heavy/plan').read_text().split()[1:]
v=1/np.sqrt(5.);m=np.sqrt((1-np.cos(4*np.pi/5))/4)
assert abs(float(args[5])-v)<1e-15
print('k, Omega, peak',.5*m,np.sqrt(1.25)*m,.009208151015845567)
E=energy(v,h=2/3)
prev=np.load('../../round1182/heavy/compact/heavy.npz')['total']
print('launch energy predicted, increment vs measured R1182, fraction',E,E-prev,E/prev-1)
