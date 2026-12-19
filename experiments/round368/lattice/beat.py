from analyze import *
def lines(name):
 cfg,a,y,m,A,B=get(name);N,R,h,T,samp,bc,lin,amp,seed,damp,width=cfg['args']
 if T/B<100:return
 p=np.fromfile(name+'.bin').reshape(-1,2,10,5)
 t=h*np.arange(len(p))
 mask=(t>=50*B)&(t<=100*B)
 z=np.fft.fft(p[mask,1],axis=-1)/5
 z=np.column_stack([z[:,0,1],z[:,0,2],z[:,[3,6,9],0]])
 n=len(z);win=np.hanning(n);win/=np.sqrt(n*(win@win))
 Z=np.fft.fft(win[:,None]*z,axis=0)
 w=-2*np.pi*np.fft.fftfreq(n,h)
 dw=2*np.pi/(h*n)
 r=next(d for d in traces(name)if d['window']=='late')
 ref=np.loadtxt('long%d.txt'%R,max_rows=1)
 out=dict(name=name,R=R,dw=dw,startJ=r['J0']/(ref[33]+2*ref[34])-1,startE=r['E0']/ref[11]-1,coreJ=r['J2'],totalJ=r['J'],slopeJ=r['J_slope'],rate0=r['ex0_slope'],rate1=r['ex1_slope'],rate2=r['ex2_slope'],rate=r['export_slope'],error=r['error'])
 def peak(label,sel,lo,hi):
  k=abs(Z[:,sel])**2
  if k.ndim>1:k=k.mean(axis=1)
  good=(w>=lo)&(w<=hi);i=(k*good).argmax()
  left,top,right=np.log(k[i-1:i+2])
  frac=(right-left)/(2*(2*top-left-right))
  out[label+'freq']=w[i]-dw*frac
  out[label+'power']=k[good].sum()
  out[label+'ratio']=k[i-2:i+3].sum()/k[good].sum()
 peak('base',0,.28,.38);peak('high',1,.44,.52)
 peak('low',1,.345,.43);peak('forced',1,.58,.74)
 peak('beat',slice(2,None),.15,.20)
 peak('full',slice(2,None),.04,.28)
 peak("lowerbeat",slice(2,None),.235,.31)
 out['closure']=2*out['basefreq']-out['highfreq']-out['beatfreq']
 out['binerr']=out['closure']/dw
 out['lowclosure']=2*out['basefreq']-out['lowfreq']-out['lowerbeatfreq']
 out['lowbinerr']=out['lowclosure']/dw
 return out
rows=[lines(n) for n in names() if n.startswith('long') and Path(n+'.bin').exists()]
rows=[r for r in rows if r]
if rows:write(rows,'beat.csv')
for r in rows:
 ref=next(k for k in rows if k['name']=='long%d'%r['R'])
 print(r['name'],*['%.6g'%r[k]for k in ['startJ','startE','coreJ','basefreq','highfreq','beatfreq','binerr']],*['%.5g'%(r[k]/ref[k])for k in ['highpower','lowpower','beatpower','fullpower','rate0','rate']])
