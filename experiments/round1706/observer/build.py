from pathlib import Path
import json
src=Path('../../round1691/short')
s=(src/'remote.py').read_text()
c=next(r['c'] for r in json.loads(Path('../../round1703/average/fit.json').read_text()) if r['site']=='sensor')
s=s[:s.index('maps=')]+'coeff='+repr(c)+'''
def clock(site,z,row):
 p=np.unwrap(np.angle(z),axis=0)
 t=4+1200*(p-p[0])/[480.413,416.719]
 j=np.arange(2400,len(t)-24)
 s=np.vstack((np.zeros(2),np.cumsum(t,axis=0)))
 x=(s[j+25]-s[j-24])/49
 knots=np.arange(0,19651,75)
 y=x+np.column_stack([np.interp(a,knots,b) for a,b in zip(x.T,coeff)])
 return y-y[0],bool(x.min()>0 and x.max()<knots[-1] and np.diff(y,axis=0).min()>0)
'''+s[s.index('def standing'):]
Path('remote.py').write_text(s.replace('clean=max(worst(ca,tau)),','clean=max(worst(ca,tau)),cleanShort=max(worst(ca,tau,1200)),'))
s=(src/'score.py').read_text().replace('1685/pulse','1703/average').replace("t[:4]==['sensor',r['arm'],12,1200]","t['site']=='sensor' and t['arm']==r['arm']").replace("max(clean[5]))<1e-5","max(clean['standard']))<1e-5 and abs(r['cleanShort']-max(clean['short']))<1e-5")
Path('score.py').write_text(s)
