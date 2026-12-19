import json
from calibrate import *
data=Path('../../round590/compact')
cases=json.loads((data/'sealed.json').read_text())['cases']
Y=np.load(data/'blind.npz')['raw']
rates=np.array([float(p['trueY']) for p in csv.DictReader(open(data/'scores.csv')) if p['mode']=='primary'])
for k in (0,1,2):
 start=(np.arange(5)*30+k*43)%121
 gain=np.linspace(.8,1.2,5)
 raw=np.stack([Y[t:t+361,:,:,i]*gain[i] for i,t in enumerate(start)],axis=-1)
 out={}
 for tag,i,q,a,b,bias,y,t,g,loss,alt,norm,smin in infer_cal(raw,[563,566,572,579]):
    p=cases[i]
    err=[t-start[i]-400,q-p['distance'],g-gain[i],max(abs(a-complex(*p['left'])),abs(b-complex(*p['right']))),y-rates[i]]
    out.setdefault(tag,[]).append(err)
 for tag,values in out.items():
    z=np.array(values)
    print(k,tag,'max(abs(dt,D,g,amp,y))',abs(z).max(axis=0),'D',z[:,1])
