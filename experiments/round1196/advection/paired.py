from project import *
from predict_delta import obs,stats
A={r:obs(r) for r in [1185,1194,1182,1195]}
out=[]
for tag,R in [('width alone',[1194,1182]),('width advected',[1185,1195]),('advection contracted',[1194,1185]),('advection original',[1182,1195]),('interaction',[1182,1195,1185,1194])]:
 change=sum(A[b]-A[a] for a,b in zip(R[::2],R[1::2]))
 out.append(dict(contrast=tag,**stats(tau+change)))
write('factorial',out)
