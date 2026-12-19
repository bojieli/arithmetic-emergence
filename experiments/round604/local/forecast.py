from prior import *
m=Model()
n=corrected(m)
x=np.load('../compact/blind.npz')['raw']
assert x.shape==(361,4,5)
for i in range(5):
    for tag,v in [*sparse(m,x[...,i]),*extra(n,x[...,i])]:
        print(tag,i,*v,flush=True)
