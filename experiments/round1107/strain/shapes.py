import numpy as np
from pathlib import Path
for tag in ['symr','symm','amp2','iso2','ax2','tr','tm','tmatch','iso3','ax3']:
 x=Path('compact')/(tag+'-shape.npz')
 if not x.exists():continue
 f=np.load(x)
 y=(f['qz']/f['qr'])**.5
 print(tag,'axial/transverse RMS at launch',y[0],'median late',np.median(y[60:]),'late abs 90% departure',np.quantile(abs(y[60:]-1),.9),'late radial RMS per coordinate',np.median(f['qr'][60:]**.5))
