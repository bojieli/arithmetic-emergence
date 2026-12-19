from pathlib import Path
s=Path('../../round1724/population/remote.py').read_text().replace('site,h,count):','site,h,count,matched):').replace('   assert np.diff(P','   if matched:P,U,V=phase,A,B\n   assert np.diff(P')
s=s[:s.index('  t=T+[')]+'''  radius=h if site=='core' else 10.
  wave=incident(T,radius,576,12000)
  if i>2:wave-=incident(T,radius,576,13695)
  t=T+[0,.02,-.02,.02,-.02][i]*wave
  over=float(max(0.,(x[-1]-P[-1]).max(),(P[0]-x[0]).max()))
'''+s[s.index('  valid=row'):]
s=s.replace('traces.append((Y,f,t,ok))','traces.append((Y,f,t,ok,over,valid))')
i=s.index('  data=features')
j=s.index(' return hashlib.sha256(a)')
s=s[:i]+'''  for matched in [False,True]:
'''+''.join(' '+l for l in s[i:j].splitlines(True)).replace('site,h,5)','site,h,5,matched)').replace('y,f,t,ok','y,f,t,ok,over,physical').replace('dict(site=site','dict(matched=matched,over=over,physical=physical,site=site')+s[j:]
Path('remote.py').write_text(s)
