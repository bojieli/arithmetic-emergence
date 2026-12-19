from invert import *
import json
q=np.load('blind.npz')
payload=json.load(open('sealed.json'))
L,R=(np.array([complex(*b[k]) for b in payload['cases']]) for k in ('left','right'))
S=(L+R)/2;D=(R-L)/2
rms=lambda x:np.sqrt(np.mean(np.abs(x)**2))
print('D squared side power imbalance',abs(R)**2-abs(L)**2)
for mode,args in modes():
 vals=[inverse(q['s'][:,:,j],q['d'][:,:,j],*args) for j in range(5)]
 fitD=np.array([x[1] for x in vals])
 print(mode,'S,D RMS',rms([x[0]-S[j] for j,x in enumerate(vals)]),rms(fitD-D),'singular values',vals[0][3:])
odd=q['d']-U[:,:,None]*D.real-V[:,:,None]*D.imag
# The second D template uses i,1. Its equal magnitudes cancel the unequal quadratic power imbalance.
diff=abs(R)**2-abs(L)**2
reg=np.einsum('trj,j->tr',odd,diff)/(diff@diff)
print('odd RMS data',rms(q['d']),'residual',rms(odd),'residual after power regression',rms(odd-reg[:,:,None]*diff))
for name,x in [('dipole template U',U),('dipole template V',V),('unexplained odd',odd),('odd power coefficient',reg)]:
 power=abs(np.fft.fft(x*np.hanning(681).reshape((-1,)+(1,)*(x.ndim-1)),axis=0))**2
 power=power.reshape(681,-1).sum(1);freq=2*np.pi*np.fft.fftfreq(681)
 print(name,'power fraction |ω|<.1',power[abs(freq)<.1].sum()/power.sum(),'−.5<ω<−.25',power[(freq>-.5)&(freq<-.25)].sum()/power.sum())
 # Sensitivity in first differences for short windows as post hoc diagnosis
for count in [2,4,8,16,32,64,128,256,681]:
 vals=[inverse(q['s'][:,:,j],q['d'][:,:,j],np.s_[:count,:],1,4) for j in range(5)]
 A=np.array([x[0]-x[1] for x in vals]);B0=np.array([x[0]+x[1] for x in vals])
 print('differenced length',count,'worst amplitude',max(np.maximum(abs(A-L),abs(B0-R))))
