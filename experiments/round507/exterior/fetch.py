import glob,sys,io
import numpy as np
data={}
for path in sorted(glob.glob('*_1100.npz')):
    tag=path.split('_')
    if len(tag)!=7 or tag[3] not in ('rest','pair','grad','reverse'):continue
    f=np.load(path)
    mean=f['mean']
    z=f['z']
    data['z'+tag[4]]=z
    data[path[:-4]]=mean[800::4]
    if tag[3]=='rest':
        data[path[:-4]+'_initial']=mean[0]
buf=io.BytesIO()
np.savez_compressed(buf,**data)
sys.stdout.buffer.write(buf.getvalue())
