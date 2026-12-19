names=[]
exec(open('remote.py').read())
a=np.zeros((60001,2,7))
t=np.arange(60001)*.5
for j in range(2):
 v=np.array([2,-1,3,-1,-.5])*1e-7*(1+j)
 a[:,j,2:]=v
 a[:,j,0]=1+t*v[:4].sum()
 a[:,j,1]=.8+t*(v[:2].sum()+v[4])
r=compute(a)[2]
assert not r['flag'] and abs(r['net']-29400*3e-7)<1e-12 and abs(r['core']-29400*.5e-7)<1e-12
a[:,1,6]*=-1
assert compute(a)[2]['flag']
print('analytic mean and reversed flux checks passed')
