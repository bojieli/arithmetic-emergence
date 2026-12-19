from analyze import *
key=sys.argv[1]
runs=sys.argv[2:]
data={}
for name in runs:
 p=Path(name+'.bin')
 if not p.is_file():continue
 v=np.fromfile(p);u=v.astype('f')
 data[name]=u if np.array_equal(v,u) else v
 print(key,name,v.nbytes,data[name].nbytes)
np.savez_compressed('points'+key+'.npz',**data)
