from calibrate import *
for k in [579,590,572]:
    folder=Path(f'../../round{k}/compact')
    labels=json.load(open(folder/'sealed.json'))['cases']
    raw=np.load(folder/'blind.npz')['raw']
    sets={'near':[563,566,572,579,590],'endpoints':[563,566,572]}
    for n,trainset in sets.items():
        trainset=[i for i in trainset if i!=k]
        if n=='endpoints':continue
        for start in (0,60,120):
            shifts=np.full(5,start)
            truth=[complex(*p['left']) for p in labels],[complex(*p['right']) for p in labels]
            ds=np.array([p.get('distance',290 if k==572 else 260) for p in labels])
            for row in infer_cal(raw[start:start+361],trainset):
                tag,i,d,a,b,bias,y,t,g,*_=row
                print(k,n,start,tag,i,t-start-400,d-ds[i],g-1,max(abs(a-truth[0][i]),abs(b-truth[1][i])))
