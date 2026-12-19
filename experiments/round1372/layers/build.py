from pathlib import Path
def edit(f,*pairs):
 p=Path(f);s=(Path('../../round1347/layers')/f).read_text()
 for a,b in pairs:
  assert a in s,a
  s=s.replace(a,b)
 p.write_text(s)
edit('jobs.py',('ae1346','ae1354'),('for s in [1.75]:yield rank,(s,h,d,1,1,145','for s in [1.25]:yield rank,(s,h,d,3,1,153'))
edit('fetch.py',('ae1347','ae1356'))
edit('launch.py',('ae1347','ae1356'),("'profile.txt',","'profile.txt','carriers.txt',"))
src=Path('../../round1351/oriented/equilibrium.cu').read_text()
edit('coupling.cu',('B=.95/(s*s),scale=sqrt(B/.95),radius=24*scale','B=.95,scale=1,radius=24*s'),(' double u0,u1,tail;',src[src.index(' double modes'):src.index(' double u0')]+ ' double u0,u1,tail;'),*[(v+'[j%25]',f'modes[ell][{i}][j]') for i,v in enumerate(['r0','i0','r1','i1'])])
edit('analyze.py',("proj=np.stack([vec('r0')+1j*vec('i0'),vec('r1')+1j*vec('i1')],axis=1)/125","a0,b0,a1,b1=np.loadtxt('carriers.txt').reshape(8,4,125)[3]\nproj=np.stack([a0+1j*b0,a1+1j*b1],axis=1)/125"),('truthB=.95/scale**2','truthB=.95'),('[1340,seed,3,','[1298,seed,3,'))
p=Path('score.py');s=(Path('../../round1347/layers')/p).read_text()
s=s[:s.index(' ref=Path')]+''' ref=Path('../../round1351/oriented')/f
 if ref.exists():
  y,=[z for z in json.loads(ref.read_text())['rows'] if z['stop']==4800 and z['eps']==.006 and z['noise']==1e-6]
  x=data['rows'][0]
  checks.extend([abs(x['charge']-y['drift']),abs(max(x['ordinary'],x['central'],x['firstpair'])-y['selfpeak'])])
  for k in ['retention','scaled']:checks.append(abs(x[k]-y[k]))
'''+s[s.index(' for i,x in enumerate'):]
p.write_text(s.replace('==.95/s**2','==.95'))
