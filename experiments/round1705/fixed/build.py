from pathlib import Path
root=Path('../../round1699/refine')
s=(root/'remote.py').read_text()
s=s.replace('(s[j+13]-s[j-12])/25','(s[j+25]-s[j-24])/49')
assert '(s[j+25]-s[j-24])/49' in s
Path('remote.py').write_text(s)
s=(root/'score.py').read_text()
Path('score.py').write_text(s[:s.index('  if f.name')]+s[s.index('  print(f.stem'):])
