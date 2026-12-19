from bands import *
p=brentq(lambda p:calc(I,p,-p,0,1,4)[0],.1,.2)
print(p)
for f in F:
 g=np.array([[abs(calc(f,p,-p,k,l,4)[1]) for l in I] for k in I])
 print(''.join(map(str,f)),sum(g.flatten()>1e-9),g.max(),g[0,1],g[0,2])
