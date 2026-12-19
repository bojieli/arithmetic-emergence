from pathlib import Path
import train,audit,json
def update(f):
 return (Path('../../round1640/periodic')/f).read_text().replace('19201','38401').replace('a[:,4]','a[:,2]').replace("['rows'][4]","['rows'][2]").replace('(T-5400)/4200','(T-10200)/9000').replace('4800*((t-4800)/4800)','9600*((t-9600)/9600)').replace('4800*np.','9600*np.').replace('for degree in (5,):','for degree in (1,3,5):').replace('np.cos(angle)],axis=2)','np.cos(angle)],axis=2)[:,:,:degree]')
Path('spectrum.py').write_text(update('spectrum.py'))
spec=train.run('spectrum')
periods={s:[r['period'] for r in spec if r['site']==s] for s in ['core','sensor']}
print(periods)
s=update('fitclock.py')
Path('fitclock.py').write_text('periods='+repr(periods)+'\n'+s[s.index('from pathlib'):])
rows=train.run('fitclock')
for r in rows:print(r['site'],r['degree'],float(audit.check(r)),r['upper'],r['forward'])
maps={(r['site'],r['degree']):r['coeff'] for r in rows}
s=update('remote.py')
s='maps='+repr(maps)+'\nperiods='+repr(periods)+'\n'+s[s.index('from pathlib'):]
Path('remote.py').write_text(s.replace('maps[site]','maps[site,degree]').replace('dict(site=site','dict(degree=degree,site=site'))
