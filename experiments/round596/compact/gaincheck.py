from infer import *
import json
cases=json.load(open('../../round590/compact/sealed.json'))['cases']
data=np.load('../../round590/compact/blind.npz')['raw']
for t in [0,60,120]:
 for i,p in enumerate(cases):
    y=data[t:t+361,...,i];a,b=complex(*p['left']),complex(*p['right'])
    for mode in ['direct','slope','true']:
        if mode=='true':q=p['distance'];g=1.
        else:
            q=minimize_scalar(lambda q:residual(y,t,q,mode)[0],bounds=(250,305),method='bounded').x
            _,g=residual(y,t,q,mode)
        err=[]
        for R in [slice(None),0,1]:
            l,r,*_=fit(y/g,*crop(q,t),.68,.92,R,False)
            err.append(max(abs(l-a),abs(r-b)))
        print(t,i,mode,*np.round([q-p['distance'],g,*err],5))
