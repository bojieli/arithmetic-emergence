import math,json,tempfile,pathlib,numpy as np
data=[json.loads(line) for line in open('data.jsonl')]
with tempfile.TemporaryDirectory() as p:
    for n,a,d in data:
        pathlib.Path(p,n+'.light.jsonl').write_text(''.join(json.dumps(r)+'\n' for r in d))
    raw=pathlib.Path('../../round441/tools/multiper.py').read_text()
    exec(raw.replace('/public-tools/r410/runs',p).replace('("r440_ny5_orig","r439_orig_j38")',repr(tuple(n for n,_,_ in data))),{})
U=np.roll(np.eye(5),1,0)
m=np.array([np.linalg.eigvalsh((np.diag(4-2*np.cos(np.arange(5)*k*2*np.pi/5))-U-U.T)/8)[0]**.5 for k in [1,2]])
def fd(m):return 5*np.arcsin(.2*m)
print('Gaps exact and free leapfrog',m,fd(m))
def analyze(t,q,pred):
    q=q-np.polyval(np.polyfit(t,q,1),t)
    h=np.hanning(len(t))
    f=np.fft.rfftfreq(65536,t[1]-t[0])
    A=2*abs(np.fft.rfft(h*q,65536))/h.sum()
    peaks=np.where((A>np.roll(A,1))&(A>=np.roll(A,-1))&(f>=max(1/4000,3/np.ptp(t)))&(f<=.05))[0]
    top=peaks[np.argsort(-A[peaks])][:4]
    at=2*abs((h*q)@np.exp(-2j*np.pi*t/pred))/h.sum()
    print('%d-%d'%(t[0],t[-1]),'cycles %.2f A_pred %.3g'%(np.ptp(t)/pred,at),'peaks (T,A)',[(round(float(1/f[i]),2),round(float(A[i]),3)) for i in top])
for (n,a,d),omega,pred in zip(data,[.394592,.385336,.391,.3882],[221,726,438,1998]):
    t=np.array([r['t'] for r in d])
    q=np.array([r['N1']+r['N2'] for r in d])
    y=np.array([r['Y0'] for r in d])
    print(n,a['ic'],y[[0,-1]])
    print('periods: published, m1=.3591, exact, free FD all, free FD gaps only',pred,*[round(np.pi/abs(delta),2) for delta in [2*omega-.3591-m[1],2*omega-m.sum(),2*fd(omega)-fd(m).sum(),2*omega-fd(m).sum()]])
    analyze(t,q,pred)
    analyze(t[len(t)//2:],q[len(t)//2:],pred)
    for i in range(0,len(t)-500,500):analyze(t[i:i+501],q[i:i+501],pred)
for stride in [.4,10,100]:
    t=np.arange(0,20000,stride)
    print('synthetic stride',stride)
    analyze(t,np.cos(2*np.pi*t/438)+.8*np.cos(2*np.pi*t/1998),438)
    analyze(t,np.cos(5*.385336*t),438)
