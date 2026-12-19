from pathlib import Path
s=Path('../../round703/switch/run.cu').read_text().replace('L=100','L=148')
s=s.replace('int t=j/2,p=t-4;','int t=j/2,p=t-4;\n if(t>=100){mode=2;t-=96;p=t-4;}else mode=1;')
s=s.replace('sample<<<1,256>>>','sample<<<1,320>>>')
Path('run.cu').write_text(s)
s=Path('../../round703/switch/pair.sh').read_text().replace('r703','r707').replace('300000 "${f#??}"','500000 1')
assert s == Path('pair.sh').read_text()
