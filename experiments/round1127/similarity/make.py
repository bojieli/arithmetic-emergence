from pathlib import Path
s=Path('../../round1121/plateau/plateau.cpp').read_text()
s=s.replace('((j+4)%5)','((j+3)%5)').replace('((j+1)%5)','((j+2)%5)').replace('restored((j+1)%5)','restored((j+2)%5)').replace('restored((j+4)%5)','restored((j+3)%5)')
s=s.replace('double F=(2*z[i]-l[i]-d[i])*.125;', 'double F=(2*z[i]-l[i]-d[i])*.125*((3-sqrt(5.))/2);')
s=s.replace('double energyV=.125','double energyV=((3-sqrt(5.))/2)*.125')
assert 'j+4' not in s and 'j+1' not in s
Path('rescale.cpp').write_text(s)
