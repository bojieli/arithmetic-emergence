from pathlib import Path
s=Path('pulse.cpp').read_text()
s=s.replace('for(int k=0;k<C;k++){double z=x[b*C+k]-1;Y[l]+=z/C;','for(int k=0;k<5;k++){double z=x[b*C+k]-1;Y[l]+=z/5;')
assert 'Y[l]+=z/5;' in s
Path('drive.cpp').write_text(s)
