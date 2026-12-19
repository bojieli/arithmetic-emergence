import numpy as np,sys,subprocess
from pathlib import Path
q=sys.argv[1]
sys.argv=['',{'l':'weak','m':'mixed','p':'pure'}[q],'1','.0625','2184']
exec(Path('../../round946/impulse/high.py').read_text().split('q=subprocess')[0])
v=np.load(f'drive_{q}.npz')['v']
poly=np.polynomial.Polynomial([1,0,-1])**4
time=np.arange(-800,801)/800
scale=16/poly(time).sum()
delta=np.zeros((T+L+1)*16);delta[205*16:1762*16:16]=v
pulse=scale*np.convolve(delta,poly(time),'same')
# exact integrated waveform via differenced analytic primitive
primitive=scale*50*poly.integ()(time)
H=np.cumsum(np.convolve(delta,np.diff(primitive,prepend=primitive[0]),'same'))
print(q,'area',H[-1],'peak',max(abs(pulse)),'intensity spectral power fraction above .2 cycles/unit',np.sum(abs(np.fft.rfft(pulse))[np.fft.rfftfreq(len(pulse),1/16)>.2]**2)/np.sum(abs(np.fft.rfft(pulse))**2))
assert abs(H[-1])<1e-7
H[1811*16:]=0
out=subprocess.check_output(['./forward',str(L),'1','.0625','2184','1','1'],input=idx.astype('i').tobytes()+f.tobytes()+pulse.tobytes()+H.tobytes())
z=np.frombuffer(out,'d').reshape(T+1,-1)
a,p,_=z[:,:-1].reshape(T+1,3,65)[:,:,cl].transpose(1,0,2)
p=p+z[:,-1:]
assert np.max(abs(a-np.load('../../round984/stretch/s3_fields_'+tag+'_1.0_0.0625_4.npz')['a']))<1e-8
assert np.max(abs(z[:,-1]-pulse[:16*T+1:16]))<1e-10
obs=np.concatenate([np.load('../../round987/adjoint/obs_'+q+'.npy')[:1],np.load('../../round994/flat/obs_'+q+'.npy')])
o=np.einsum('ijk,jk->i',obs,p[:2177])*3165.5
print(q,'forward tangent raw, derivatives',o,'all clocks',o[0]+np.load('parameters.npz')[q]@o[1:])
