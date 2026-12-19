from pathlib import Path
import numpy as np
for f in sorted(Path('.').glob('pulse*.npz')):
 z=np.load(f)
 x,y=z['x'],z['y']
 m=abs(x)>1
 s=abs(x[m])@(y[m]**2)/(2*(y[m]@y[m]))
 print(f,s)
