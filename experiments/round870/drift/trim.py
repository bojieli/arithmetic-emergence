from study import *
for dt in [.125,.0625]:
 for tag,p in periods.items():
  ref,var=load(tag,dt)
  z,r,ph=ref;y,b,d=var
  w=slope(t,ph);f=2*np.pi/p
  for duration in (3600,5400,7200):
   out=[]
   for start in range(540,8641-duration,90):
    I=slice(start,start+duration+1)
    o,s=spec(t[I],z[I],y[I],w,f*.3)
    out.append(s/o*1e6)
   print(dt,tag,duration,'spectral shifts ppm min,median,max',np.round(np.percentile(out,[0,50,100]),4))
