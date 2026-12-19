from runner import *
j=int(sys.argv[1])
data=np.load('media.npz')
v=data['v']; media=data['media'][j];ids=data['ids'];case=data['scenarios']
for key,where,kwargs in [('main',np.arange(120),{}),('linear',np.r_[0:6,24:30],{'lin':1}),('missing',np.r_[0:6,24:30],{'control':1}),('fine',np.arange(24,30),{'rate':200})]:
    print('start',key,flush=True)
    vals=[]
    for block in np.array_split(where,max(1,len(where)//4)):
        vals.append(execute('./xor',media,case[block],polar=v,**kwargs))
        print(key,block[-1],flush=True)
    with open(f'{j}_{key}.tmp','wb')as f:np.save(f,np.concatenate(vals,axis=1))
    Path(f'{j}_{key}.tmp').rename(f'{j}_{key}.npy')
print('DONE')
