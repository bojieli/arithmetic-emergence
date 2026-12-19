from evaluate import *
def cert(t,ch):
 rows=[json.loads(gzip.decompress((Path('sweep')/(str(i)+'.gz')).read_bytes()))[t-260][18:]for i in range(9)]
 def dft(x):return [sum(z*cmath.exp(-1j*m*i*math.tau/9)for i,z in enumerate(x))/9 for m in range(9)]
 fs=[dft([complex(*x[k:k+2])for x in rows])for k in (2*ch,4,6)]; fe=dft([x[8]for x in rows])
 lo=lambda f:abs(f[0])-sum(map(abs,f[1:]))
 hi=lambda f:sum(map(abs,f))
 def dev(f):return math.pi if lo(f)<=0 else math.asin(min(1.,sum(map(abs,f[1:]))/abs(f[0])))
 center=fs[0][0]*fs[1][0]*fs[2][0].conjugate()
 d0=abs(cmath.phase(center*center))*.5
 phase_bound=d0+sum(dev(f)for f in fs)
 amp_bound=lo(fs[0])/(1e-12 if ch else hi(fe)*1.024e-9)
 ref=min(lo(fs[1]),lo(fs[2]))/1e-6
 cert=phase_bound<D/4 and min(amp_bound,ref)>1 and (ch==1 or lo(fe)>1e-6)
 print('V'if ch else'I',t,'yes'if cert else'no','center + excursions',*[round(v,7)for v in [d0,*map(dev,fs)]],'total',round(phase_bound,6),'relative signal,refs',round(amp_bound,3),round(ref,2))
for t in range(374,387):
 for ch in (0,1):cert(t,ch)
