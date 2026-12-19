from score import *
def series(pre,s):
 base=read(pre+'.ref')[0]
 inv=PchipInterpolator(base,np.arange(len(base)),extrapolate=False)
 p,n=[inv(read(pre+'_'+str(s)+'_'+a+'.dat')[0]) for a in ['.001','-.001']]
 t=np.arange(len(p))
 inc=.001*s*np.sqrt(np.pi/2)*(erf((t+10-3500)/(2**.5*s))-erf((t-10-3500)/(2**.5*s)))/20
 return (p-n)/2,cumulative_trapezoid(inc,initial=0),inc
if __name__=='__main__':
 for s in [50,100,200,600]:
  blank=np.loadtxt('blank%d.dat'%s)[:,1:]
  d,y,b=series('1_.1_70',s)
  assert np.all(blank==blank[:,0:1])
  print(s,'blank ppm',max(abs(b-blank[:,0]))*1e6)
  if s<200:test('1_.1_70',s)
 for w in [60,80]:test('.5_.05_'+str(w),600)
 for s in [50,100,200,600]:
  for pre in (['1_.1_70'] if s!=600 else ['1_.1_70','.5_.05_70','.5_.05_60','.5_.05_80']):
   d,y,b=series(pre,s)
   e=d-y
   val=max(np.max(abs(e[i+1000:]-e[i])/np.arange(1000,len(e)-i)) for i in range(2000,7001))*1e6
   print(pre,s,val)
   assert abs(val-worst(e))<1e-7
if __name__=='__main__':
 test('.5_.05_70',50)
 _,_,exact=series('.5_.05_70',50)
 print('blank50fine',1e6*max(abs(exact-np.loadtxt('blank50fine.dat')[:,1])))
