from pathlib import Path
root=Path('../../round1703/average')
s=(root/'remote.py').read_text()
i=s.index(' tau=T+')
j=s.index(' ok=row',i)
Path('remote.py').write_text(s[:i]+''' radius=h if site=='core' else 10.
 wave=incident(T,radius,576,12000)-incident(T,radius,576,13695 if i<=2 else 14260)
 tau=T+[0,.02,-.02,.02,-.02][i]*wave
 assert abs(wave[27392:]).max()==0.
'''+s[j:].replace('22792','27392'))
s=(root/'score.py').read_text()
Path('score.py').write_text(s[:s.index('  if f.name')]+s[s.index('  print(f.stem'):])
