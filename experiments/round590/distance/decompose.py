from score import *
from bias import correct,debias
x=np.load(folder/'blind.npz')['raw']
c=Range()
anchors=folders.copy();anchors[270]='../../round583/continuous'
w=Range(anchors)
for k,model in [('primary',c),('four',w)]:
 print(k,'D calibrated zero error, true-input bias and full errors, amplitude errors at exact D, timing and bias error at exact D')
 for i,p in enumerate(cases):
    L,R=complex(*p['left']),complex(*p['right'])
    u,v=(L+R)/2,(R-L)/2
    D=p['distance']
    cf=model.weights(D)@model.rate
    z=rows[k][i][-1];y=rows[k][i][-2]
    pred=cf@even(u,v)[:5]
    _,l,h,b,m=correct(model,x[...,i],D)
    print(D,cf[0]-z,pred-y-cf[0]+z,pred-y,max(abs(l-L),abs(h-R)),m-y,b-y+z)
