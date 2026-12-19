from model import *
from chirp import drive
paths=['fit','current']
models=[np.load(k+'.npz')for k in paths]
def online(q,z,r):
    y,x=local(z,r)
    return np.column_stack([x[:,0]+regressors(y,x,int(m['scheme']))@m['beta']['lmp'.index(q)]for m in models]+[x[:,0]])
def observe(q,a,z,ix):
    r=ref(a)
    s=online(q,z[ix],r)
    y=emit(z[ix],r)[0]
    assert np.max(abs(s[:100]-online(q,z[ix[:100]],r)))<1e-10
    naive=(1+z[ix].mean(1))/(1+a[:len(ix)].mean(1))-1
    return np.column_stack([s,naive,np.diff(y,prepend=-1)-1])
def sets(q,a,z,seed):
    out={}
    for name in ['dense','random','coherent','5','10']:
        ix=indices(len(a),name,seed)
        try:pred=observe(q,a,z,ix)
        except (ValueError,AssertionError):
            if name!='10':raise
            continue
        out[name]=pred
    return out
