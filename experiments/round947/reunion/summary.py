exec(open('compare.py').read().rsplit('for law,e in',1)[0])
ages=[]
for law,e in [('low',.004),('high',.008)]:
 p=predict(e,1)
 y=np.array([measure(law,q,1) for q in 'lmp'])
 z=np.array([forecast(q,e,36)[:4] for q in 'lmp'])
 print(law,'age range',np.ptp(y[:,3])/p[-1],'x450 error',y[:,0]/p[0]-1)
 print('rms vs point vs forecast',np.mean((y[:,3]-p[-1])**2)**.5,np.mean((y-z)**2,0)**.5)
 ages.append(y[:,3])
print('ratios',ages[1]/ages[0])
