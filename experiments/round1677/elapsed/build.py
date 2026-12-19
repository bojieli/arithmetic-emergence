from pathlib import Path
fit=Path('../../round1675/sine/remote.py').read_text()
s=Path('../../round1646/lapse/remote.py').read_text()
s=fit[:fit.index('def sample')]+s[s.index('def incident'):]
s=s.replace('def worst(age,t):\n lag=2400','def worst(age,t,lag=2400):')
s=s[:s.index('  delta=p')] + fit[fit.index('  valid=row'):fit.index('   X,Y=age')].replace('(1,3,5)','(5,)')+s[s.index('   return age[2400:]'):]
s=s.replace('19201','38401').replace('16785','35985').replace('radius,width,2000','radius,576,12000').replace('late=2792','late=22792').replace('width=width','width=576')
s=s.replace("dict(valid=valid,raw=", "dict(valid=valid and rows[i]['pre']<1e-8,pre=rows[i]['pre'],short=worst(age,tau,1200),raw=")
s=s.replace('out.append(dict(site=site','out.append(dict(peak=max(float(abs(y-z).max()) for y in paths),site=site')
Path('remote.py').write_text(s)
