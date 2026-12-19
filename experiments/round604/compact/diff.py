from local import *
x=Response((260,))
p,y=dev()
for i,c in enumerate(p):
 b=x.obs(260);z=feat(params(c))
 r=y[...,i]-b@z
 print(i,'std residual',r.std(0),'mean',r.mean(0),'std impact',(b[...,1:]@z[1:]).std(0))
