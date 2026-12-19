import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
    from score import np,p,pair
a=np.array([pair(i) for i in range(5)])
e=p[:,1]-a
for i in range(5):print(i,*np.round([p[i,1,2],a[i,2],*e[i]],4))
for name,v in [('actual',a),('one-way',p[:,1]),('excess',e)]:
    print(name,'mean',v.mean(0),'span',np.ptp(v,0),'std',v.std(0))
rms=np.mean((e[1:,0]-e[0,0])**2)**.5
print('pre rms',rms,'pass',rms<1,np.ptp(e[:,2])>5,abs(e[:,2].mean()-26.043)<5)
