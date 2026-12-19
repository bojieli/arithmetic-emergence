from pathlib import Path
s=Path('bond.cu').read_text()
s=s[:s.index('__global__ void decompose')]+Path('spatial.inc').read_text()+s[s.index('__device__ double maximum'):]
s=s.replace('row.f[2]=E[i/5].x','row.f[2]=.2*M').replace('c.r!=-1','abs(c.r)!=1')
Path('spatial.cu').write_text(s)
s=Path('template.py').read_text().split('def jobs(')[0].replace('bond.cu','spatial.cu').replace('bond115','spatial113').replace("c['radius']","c['filter']")
Path('gpu.py').write_text(s+Path('cases.inc').read_text())
