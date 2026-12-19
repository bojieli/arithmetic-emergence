from pathlib import Path
old=Path('../../round1123/timestep/transfer.cu').read_text()
assert old.replace('L=6000,U=6000','L=7000,U=7000').replace('7600000000L','26000000000L')==Path('transfer.cu').read_text()
nr=9601;nz=28001;n=nr*nz;trace=8001*961*10
assert max(5*n,trace,n+255,320000)<2**31
assert 14000-720>=2 and 14000+4800+720<nz-2
assert 320<nr-2 and 10/.5==20
assert 321*1441<n and 8*(11*n+trace)<26000000000
print('n',n,'max field index',5*n-1,'trace floats',trace,'bytes',8*(11*n+trace),'file bytes',8*(1+81*321*1441+trace))
