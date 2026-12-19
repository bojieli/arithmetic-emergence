from pathlib import Path
s=Path('../../round1679/axes/remote.py').read_text()
m=Path('../../round1677/elapsed/remote.py').read_text()
s=s[:s.index('def clock')]+m[m.index('def incident'):m.index('def sample')]+s[s.index('def standing'):]
s=s.replace('sample(name,trial)','sample(name,trial,arm)').replace('u=a[:,2]','u=a[:,arm]').replace("['rows'][2]","['rows'][arm]").replace('x=dict(trial=trial','x=dict(arm=arm,trial=trial')
s=s[:s.index('  clean_age,control=clock(z)')]+'''  ca,cok=clock('sensor',z,row)
  obs,ook=clock('sensor',y,row)
  T=np.arange(len(ca))*.5
  shift=[0,.02,-.02,.02,-.02][arm]*incident(T+1204,10.,576,12000,arm>2)
  tau=T+shift
  x.update(deviation=float(abs(obs-ca).max()),maximum=max(worst(obs,tau)),clean=max(worst(ca,tau)),short=max(worst(obs,tau,1200)),late=max(worst(obs[22792:],T[22792:])))
  x['passed']=bool(good and cok and ook and row['pre']<1e-8 and x['deviation']<.05 and x['maximum']<=500)
 return hashlib.sha256(a).hexdigest(),out
def allarms(name):
 rows=[]
 for arm in range(5):
  sha,rr=sample(name,16800+arm,arm)
  rows.extend(rr)
 return sha,rows
print(json.dumps({n:allarms(n) for n in names},allow_nan=False))
'''
s=s.replace("assert abs(stats(z,8)[1]-row['remote'])<1e-6","if row['remote']!=None:assert abs(stats(z,8)[1]-row['remote'])<1e-6")
Path('remote.py').write_text(s)
