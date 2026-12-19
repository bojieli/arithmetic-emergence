import csv,hashlib
from pathlib import Path
import numpy as np
from scipy.stats import binomtest
from explore665 import endpoints
def verify(root):
    for line in (root/'frozen.sha256').read_text().splitlines():
        digest,p=line.split()
        assert hashlib.sha256((root/p).read_bytes()).hexdigest()==digest,p
def evaluate(root,prefix,indices):
    verify(root)
    F=[root/f'{prefix}{j}{label}_1e-05_.05.txt' for j in indices for label in 'ab']
    pending=[p.name for p in F if not p.is_file() or sum(1 for line in p.open())<20001]
    if pending:
        print('Awaiting',*pending)
        return
    return np.stack([endpoints(p) for p in F]).reshape(len(indices),2,7)
def summary(label,data):
    print(label)
    print('Pair retentionA retentionB diff lateE100A lateE100B lateShareA lateShareB')
    for i,(a,b) in enumerate(data,1):
        print(i,*['%.8g'%v for v in [a[0],b[0],a[0]-b[0],a[1],b[1],a[1]/14,b[1]/14]])
    print('metric wins mean median deltas')
    for name,d in zip(['retention','absolute','ret50','ret150','late1M','ref50_100k','refE100'],(data[:,0,:]-data[:,1,:]).T):
        print(name,sum(d>0),*['%.8g'%v for v in [np.mean(d),np.median(d),*d]])
    d=data[:,0,0]-data[:,1,0]
    print('ties within .01',sum(abs(d)<=.01),'directional',sum(d>0)>=len(d)-1 and np.mean(d)>0)
    if np.count_nonzero(d):print('fair-sign reference',binomtest(sum(d>0),np.count_nonzero(d),alternative='greater').pvalue)
