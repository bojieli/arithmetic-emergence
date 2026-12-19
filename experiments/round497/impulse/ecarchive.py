import numpy as np,glob,sys
from read import lookup
from pathlib import Path
for style in sys.argv[1:]:
    out={}
    for name in sorted(glob.glob(style+'_*.npz')):
        try:
            d=np.load(name)
            t=d['t']
            arr=[t,d['width']]
            for key in ['peak','cent','track','e150','e100']:
                if key not in d:continue
                x=d[key]
                arr.append(x)
                a=lookup(d['z'],d['W'],x)
                arr.extend([a.real,a.imag,lookup(d['z'],d['Y'],x)])
            if 'mom' in d:arr.extend(d['mom'].T)
            out[name.split('.')[0] if False else name[:-4]]=np.stack(arr)
        except (OSError,ValueError,EOFError,KeyError):print('skipped',name,file=sys.stderr)
    np.savez_compressed(style+'-traces.npz',**out)
