from pathlib import Path
s=Path('accurate.py').read_text().replace('from online import *','from online import *\nfrom agefn import agefn')
s=s.replace('        for n in vals:','        H=sign*E*remap(z["h"][:,None],t).ravel()\n        for n in vals:')
s=s.replace('            v=online(q,y+rng.normal(size=y.shape)*n,standard)','            obs=y+rng.normal(size=y.shape)*n\n            v=online(q,obs,standard)\n            age=local(obs,standard)[0]')
s=s[:s.index('            vals[n].append')]+'''            vals[n].append(agefn(age,v[:,0],target,H,t))
    np.save(f'age_{hold}_{q}_{sign}.npy',np.stack(list(vals.values())))
'''
Path('agefrac.py').write_text(s)
s=Path('simulate.py').read_text().replace('from online import *','from online import *\nfrom agefn import agefn')
s=s[:s.index('    if zero:np.save')]+'''    H,b=sign*E*drive(np.arange(len(a)))
    r0=ref(a)
    vals=[]
    for name in ['dense','random','coherent','5']:
        ix=indices(len(a),name,1022)
        age=local(z[ix],r0)[0]
        pred=online(q,z[ix],r0)[:,0]
        assert np.max(abs(pred-np.load(f'chirp_{q}_{sign}.npz')[name][:,0]))<1e-10
        vals.append(agefn(age,pred,b[ix],H[ix],ix))
    np.save(f'age_chirp_{q}_{sign}.npy',vals)
'''
Path('agechirp.py').write_text(s)
