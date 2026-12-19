"""Analyze all five counter translations exactly. Retrospective analysis."""
from pathlib import Path
from contextlib import redirect_stdout
import io,os,sys
here=Path.cwd()
os.chdir('../../round968/phase')
with redirect_stdout(io.StringIO()):
    exec(Path('score.py').read_text())
os.chdir(here)
def modes(z):
    return np.fft.rfft(z,axis=0)/len(z)
def rms_modes(a):
    return 2**.5*abs(modes(a)[1:])
print('windows pre post late')
for tag,a in [('observed',y),('linear',linear),('sample',s),('combined',linear+s),('error',linear+s-y)]:
    print(tag,'rms modes 1,2',rms_modes(a))
    np.testing.assert_allclose(np.linalg.norm(rms_modes(a),axis=0),np.std(a,axis=0))
    print('late coefficient',modes(a)[1:,-1])
for tag,a in [('linear',linear),('combined',linear+s)]:
    print(tag,'relative phases degrees',np.angle(modes(a)[1:]/modes(y)[1:],deg=True))
    print('keep only mode 1 or 2 error')
    for i in (1,2):
        b=modes(a)
        b[0]=0
        b[3-i]=0
        print(i,rms(np.fft.irfft(b,n=5,axis=0,norm="forward")-y))
for a in [linear,linear+s]:
    np.testing.assert_allclose(np.fft.irfft(modes(a),n=5,axis=0,norm='forward'),a,atol=1e-12)
    # Retrospective amplitude/phase calibration on first window only.
    gain=modes(y)[2,0]/modes(a)[2,0]
    print('pre gain',gain,'rms residual',np.hypot(np.sqrt(2)*abs(gain*modes(a)[2]-modes(y)[2]),rms_modes(y)[0]))
print('fraction of variance in first harmonic',rms_modes(y)[0]**2/np.var(y,axis=0))
