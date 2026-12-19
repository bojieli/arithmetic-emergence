from analyze import *
def spectral(name):
 cfg=json.loads(Path(name+'.json').read_text());N,R,dt,T,samp,bc,lin,amp,seed,damp,width=cfg['args']
 file=Path(name+'.bin')
 if not file.exists():return
 u=np.fromfile(file).reshape(-1,2,10,5)
 assert len(u)==1+round(T/dt)
 tau=np.arange(len(u))*dt
 a=np.loadtxt(name+'.txt')
 assert np.max(abs(u[::round(samp/dt),0,0,:].mean(axis=-1)-a[:,16]))<3.e-8
 data=np.fft.fft(u,axis=-1)[...,:3]/5
 m,A,B=np.fromfile(f'profile{R}.bin',count=3)
 for rec in traces(name):
  if rec['window'] not in ('early','settled','late'): continue
  omega=rec['omega'];mask=(tau>=rec['t0'])&(tau<=rec['t1'])
  t=tau[mask];motion=data[mask]
  h=np.hanning(len(t));h/=h.sum()
  for j in range(3):
   for p,k in enumerate(['q','P']):
    field=motion[:,p,:,j]
    centered=field-h@field
    sp=np.fft.fft(h[:,None]*centered,axis=0)
    power=abs(sp)**2;w=-np.fft.fftfreq(len(t),dt)*(2*np.pi)
    for i in range(10):
     k0=np.argmax(power[:,i])
     width=2*np.pi/(t[-1]-t[0])
     out=dict(name=name,window=rec['window'],channel=j,observable=k,position=i,omega=omega,peak=w[k0],peak_width=width,peak_amp=abs(sp[k0,i]),mean=abs(h@field[:,i]),sd=np.sqrt(h@abs(centered[:,i])**2))
     for hnum in range(-5,6):
      if hnum==0 or hnum%5!=j:continue
      w0=hnum*omega
      r=(h*np.exp(1j*t*w0))@centered
      out['harmonic%d'%hnum]=abs(r[i])
      out['angle%d'%hnum]=np.angle(r[i]*r[0].conjugate())
      out['fraction%d'%hnum]=power[abs(w-w0)<=max(4*width,.02*abs(w0)),i].sum()/max(power[:,i].sum(),1e-60)
     yield out
if __name__=='__main__':
 records=[z for name in (sys.argv[1:] or list(names())) for z in spectral(name)]
 write(records,'spectra.csv')
 for rec in records:
  if rec['observable']=='P' and rec['position'] in (0,9) and rec['window']=='late':
   print(rec['name'],rec['position'],rec['channel'],*[round(rec[k],9)for k in ('omega','peak','peak_amp','sd')])
