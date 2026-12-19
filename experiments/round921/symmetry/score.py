import numpy as np
z=np.genfromtxt('patch.txt',names=True,dtype=None,encoding='utf8')
print('m n runs method primitive defects, mean stiffness pair and SE of gap, anisotropy mean')
for m in np.unique(z['patch']):
    for method in np.unique(z['method']):
        a=z[(z['patch']==m)&(z['method']==method)]
        k=a['second']-a['first']
        print(m,a['n'][0],len(a),method,*['%.7f'%x for x in [a['defect'].mean(),a['first'].mean(),a['second'].mean(),k.mean(),k.std(ddof=1)/np.sqrt(len(k)),(a['gap_aniso1']+a['gap_aniso2']).mean()/2]])
