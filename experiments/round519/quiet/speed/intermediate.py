from pathlib import Path
exec(Path('analyze.py').read_text().split('rows=[]')[0])
for label,w in zip('ABCD',[.394591845,.407,.38798,.3894]):
 for key in ['e150','e100','track']:
    a=np.load(f'../quad_{w}_180_0.016_1_0.05_905_1350.npz')
    b=np.load(f'speed_{w}_180_0.032_1_0.05_905_1350.npz')
    r0,M0,_=test(w,.016,key)
    r1,M1,_=test(w,.032,key)
    t=1.25/3
    x=1.5*((1-t)*a[key]+t*b[key]/2)
    mov=(1-t)*M0+t*M1
    pred={k:(1-t)*r0[k]+t*r1[k] for k in ['endpoint','mean']}
    pred.update(displacement=peak(x[-121:])/a['width'][0],residual=peak(vel(x)[-121:]),moving=peak(mov))
    print(label,key,'forecast',*(f'{val:.7g}' for val in pred.values()))
    if Path(f'speed_{w}_180_0.024_1_0.05_905_1350.npz').exists():
        obs,_,_=test(w,.024,key)
        print(label,key,'observed',*(f'{obs[k]:.7g}' for k in pred),obs['timing'],obs['reunion'])
