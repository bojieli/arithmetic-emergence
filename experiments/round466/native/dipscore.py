import numpy as np
for tag in ['dip4','dip5','dipfine']:
    z=np.array([list(map(float,line.split()[1:])) for line in open(tag+'.log') if line.startswith(tag+' ')])
    assert len(z)==13 and np.allclose(z[:,1],z[:,2:].sum(1),rtol=1e-8,atol=0)
    print(tag,'ω P total 2ω light 2ω third 3ω total higher')
    print(z)
    print('minimum',z[z[:,1].argmin()])
