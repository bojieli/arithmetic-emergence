from pathlib import Path
s=Path('../../round1641/noisy/remote.py').read_text()
m=Path('../../round1675/sine/remote.py').read_text()
s=s[:s.index('maps=')]+m[:m.index('from pathlib')]+'''def clock(z):
  site='sensor'
  out=[];valid=True
  p=np.unwrap(np.angle(z),axis=0)
'''+m[m.index('  t=4+'):m.index(' return hashlib')].replace('in (1,3,5)','in (5,)')+'''  return age[2400:]-age[2400],out
'''+s[s.index('def sample'):]
s=s.replace('19201','38401').replace('a[:,4]','a[:,2]').replace("['rows'][4]","['rows'][2]").replace('  if not good:continue','  x.update(gap=float(gap),legible=bool(ok),exact=exact)\n  if not (valid and ok):continue').replace("x['passed']=x['forward']","x['passed']=good and x['forward']")
Path('remote.py').write_text(s)
