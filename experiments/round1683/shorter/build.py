from pathlib import Path
import train,audit,json
spec=json.loads(Path('spectrum.json').read_text())
periods={site:[[round(p[1]) for p in r['peaks'][:4]] for r in spec if r['site']==site] for site in ('core','sensor')}
def build(name):
 s=(Path('../../round1675/sine')/name).read_text()
 s='periods='+repr(periods)+'\n'+s[s.index('from pathlib'):]
 s=s.replace('lag=2400','lag=1200').replace('excess/1200','excess/600').replace('in (1,3,5):','in (5,7,9,11):')
 s=s.replace('angle=2*np.pi*t/periods[site]','angle=2*np.pi*t[:,:,None]/np.array(periods[site])[None,:,:]')
 s=s.replace('[9600*np.sin(angle),9600*np.cos(angle)]','[9600*fn(angle[:,:,j]) for j in range(4) for fn in (np.sin,np.cos)]')
 s=s.replace('range(120):','range(480):').replace('if g[j-lag]>.001:', '''for start in range(0,len(g),1800):
       j=start+int(g[start:start+1800].argmax())+lag
       if g[j-lag]<=.002:continue''')
 return s.replace('standard=fixed(lag)','standard=fixed(2400)')
Path('fitclock.py').write_text(build('fitclock.py'))
rows=train.run('fitclock')
for r in rows:print(r['site'],r['degree'],float(audit.check(r)),r['upper'],r['forward'])
maps={(r['site'],r['degree']):r['coeff'] for r in rows}
Path('remote.py').write_text('maps='+repr(maps)+'\n'+build('remote.py'))
