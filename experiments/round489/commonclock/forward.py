import numpy as np
from instrument import model
from test import radial
from pathlib import Path
import test,csv
with open('forward.csv','w') as fp:
 test.out=csv.writer(fp)
 c=test.score('base',radial('base'),None,True)
 k=model('base',radial('base'),None,True)
 for host in ['cloudml4','cloudml5']:
    d=np.load(host+'.npz')
    for tag in sorted(d):
        baseline=np.load(Path('frozen')/(tag+'.npz'))['W']
        w=d[tag]
        assert np.allclose(w[:len(baseline)],baseline,atol=1e-11,rtol=1e-11)
        test.score(tag,w,c,False)
        model('forward '+tag,w,k,False)
