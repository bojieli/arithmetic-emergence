from pathlib import Path
a=Path('../../round1680/observer/remote.py').read_text()
b=Path('../../round1685/pulse/remote.py').read_text()
c=b[b.index('def clock'):b.index('def sample')].replace('   return age,bool(valid and forward)','''   s=np.vstack((np.zeros(2),np.cumsum(age,axis=0)))
   j=np.arange(2400,len(age)-24)
   avg=(s[j+13]-s[j-12])/25
   return avg-avg[0],bool(valid and forward)''')
r=a[:a.index('maps=')]+b[:b.index('from pathlib')]+c+a[a.index('def standing'):]
r=r.replace("x['maximum']<=500","x['short']<=500").replace('worst(obs[22792:],T[22792:])','worst(obs[22792:],T[22792:],1200)')
Path('remote.py').write_text(r)
s=Path('../../round1680/observer/score.py').read_text().replace('1677/elapsed','1685/pulse')
s=s[:s.index('   clean=')]+'''   clean=next(t for t in json.loads(ref.read_text()) if t[:4]==['sensor',r['arm'],12,1200])
   assert abs(r['clean']-max(clean[5]))<1e-5
'''+s[s.index('  rows.append'):]
Path('score.py').write_text(s)
