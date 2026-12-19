import numpy as np
for tag in ['npair','nsel']:
    d=np.loadtxt('../../round669/rotation/'+tag+'_1e-05_.05.txt',max_rows=2)
    for onset in [400,1200]:
        f=open(tag+str(onset)+'.check').readlines()
        e=np.array([list(map(float,s.split()[1:])) for s in f if s.startswith('E')])
        err=np.abs(e[:,1:3]-4*np.pi*d[:,6:8]).max()
        assert err<(1e-9 if onset==400 else .005)
        print(tag,onset,'E100/150 max error',err)
