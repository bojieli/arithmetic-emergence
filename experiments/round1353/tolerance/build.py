from pathlib import Path
for f in ['jobs.py','launch.py','fetch.py','monitor.py','analyze.py','score.py']:
 p=Path(f);s=(Path('../../round1351/oriented')/f).read_text().replace('ae1351','ae1353').replace('ae1349','ae1351').replace('>=29','>=24')
 if f=='jobs.py':s=s[:s.index('  yield rank')]+'''  yield rank,(1.25,h,d,rank//3,1,84)
'''+s[s.index('if __name__'):]
 if f=='analyze.py':
  s=s[:s.index('a0,b0,a1,b1=')]+s[s.index('truth=np.zeros'):]
  s=s.replace(" scale,h,d,_,_,seed=Path(name).stem.split('_')",""" scale,h,d,idx,_,seed=Path(name).stem.split('_')
 a0,b0,a1,b1=np.loadtxt('carriers.txt').reshape(8,4,125)[int(idx)]
 proj=np.stack([a0+1j*b0,a1+1j*b1],axis=1)/125""")
 if f=='score.py':
  s=s[:s.index(' refs=list')]+s[s.index(' for j,x in enumerate'):]
  s=s[:s.index('  if j%2==0')]+"""  x['angle']=[-.025,.025,-.1,.1,-.2,.2,-.4,.4][expected[f.name][3]]
"""+s[s.index('  rows.append(x)'):]
  s=s.replace("'of 29 batches, prefix checks',len(checks),max(checks,default=None)","'of 24 batches'").replace("['control','h'","['angle','h'").replace(' assert max(checks,default=0)<1e-7','')
 p.write_text(s)
