import sys
from pathlib import Path
root=Path('../../round976/stationary')
sys.path.insert(0,str(root))
import predict as model
from freeze import forecast
import numpy as np
def state(q,m):
    prefix=root/'fields_' if m==1 else Path(f's{m}_fields_')
    return np.load(f'{prefix}{model.tag[q]}_1.0_0.0625_1.npz')
model.state=state
for s in (1,2,3):
    model.T=np.arange(529+552*s)
    print('s',s,'end',model.T[-1]-373)
    for q in 'lmp':
        odd,even,gain,readout=forecast(q,s)
        idx=model.T[-89:-8]
        print(q,'odd and even mean slope and neutral')
        print(np.round(np.stack([np.mean(v[idx],0) for v in [odd,even]]),3))
        print(np.round(np.polyfit(idx,even[idx],1)[0],4),np.round(state(q,s)['y'][idx].mean()*model.E**2*1e6,6))
