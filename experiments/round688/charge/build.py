from pathlib import Path
s=Path('../../round687/charge/charge.cu').read_text()
s=s.replace('val[19]+=','val[20]+=dt*dt*.125*(chi-R*w)*f*f;\n       val[19]+=')
for a,b in [('[20]','[21]'),('<20','<21'),('out,160','out,168'),('out,0,160','out,0,168')]:s=s.replace(a,b)
s=s.replace('val[21]+=','val[20]+=')
assert s.count('val[20]+=')==1 and s.count('168')==3
Path('charge.cu').write_text(s)
