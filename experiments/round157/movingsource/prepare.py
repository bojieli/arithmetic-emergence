from pathlib import Path
s=Path('../../round152/equalenergy/model.cu').read_text()
s=s.replace('double a=2*M_PI*r*z/5;','double a=2*M_PI*r*z/5+PULSE*cent(w);')
s=s.replace('q,p,SR,amp,SW*REF','q,p,1,amp,12.*REF')
s=s.replace('  int mode,sign,upper;', '  int mode,sign,upper;')
assert 'PULSE*cent(w)' in s
Path('model.cu').write_text(s)
