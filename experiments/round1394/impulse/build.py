from pathlib import Path
def edit(f,*pairs):
 p=Path(f);s=(Path('../../round1344/pulse')/f).read_text()
 for a,b in pairs:
  assert a in s,a
  s=s.replace(a,b)
 p.write_text(s)
for f in ['launch.py','fetch.py']:edit(f,('ae1344','ae1349'))
edit('jobs.py',('ae1343','ae1347'),('for s in [1.75]:yield rank,(s,h,d,1,1','for w in [96,576]:yield rank,(1.75,h,d,w,1'))
edit('monitor.py',('>=24','>=48'),('range(600)','range(1200)'))
edit('coupling.cu',('double u=(r/sqrt(B)-2000.)/384.', 'double duration=atof(argv[4]),u=(r/sqrt(B)-2000.)/duration'),('P=384*','P=duration*'))
ref=Path('../../round1348/reference/remote.py').read_text()
incident=ref[ref.index('def incident'):ref.index('def process')].replace('incident(t,r)','incident(t,r,width)').replace('384','width')
incident+="""
def correct(age,shift):
 out={}
 for width in [32,120,1200]:
  n=2*width
  denom=width+shift[n:]-shift[:-n]
  e=(age[n:]-age[:-n])/denom[:,None]-1
  out[width]=[peak(e),peak(e[:,0]-e[:,1])]
 return out
"""
edit('analyze.py',('def run(name):',incident+'def run(name):'),(' for i in range(5):',''' width=int(code)
 first=incident(np.arange(1200.,4800.5,.5),h,width)
 detector=incident(np.arange(1204.,4796.5,.5),10.,width)
 for i in range(5):'''),('   if result is not None:', '''   x.update(width=width,first=correct((p[2400:,i]-p[2400,i])/rates[i],first*x['pulse']),detector=None)
   if result is not None:'''),('    age,ok=readout(reading)','''    age,ok=readout(reading)
    x['detector']=correct(age,detector*x['pulse'])'''))
edit('score.py',('==24','==48'),('of 24','of 48'),("ref=Path('../../round1340/compact')/f","ref=Path('../../round1340/compact')/f.with_name(f.name.replace('_'+str(profile)+'_1_', '_1_1_'))"),('  assert (x[', '''  assert x['width']==profile
  for w in ['32','120','1200']:
   y=x['first'][w]
   z=x['detector'][w] if x['detector'] else [None,None]
   x['first'+w]=max(y)
   x['obs'+w]=max(z) if z[0] is not None else None
   x['pass'+w]=bool(x['readout'] and x['identified'] and x['core'] and x['retention']>=.5 and x['charge']<.001 and x['energy']<=1e-5 and max(y+z)<=.0005)
  assert (x['''),("  assert all(math.isfinite(v) for v in x.values() if v is not None)","  assert all(math.isfinite(v) for v in x.values() if v is not None and not isinstance(v,dict))"),("  x['latepass']=",'''  x['shiftpair']=x['shift0']-x['shift1'] if x['shift0'] is not None else None
  x['offsetok']=x['shiftpair'] is not None and max(abs(x[k]) for k in ('shiftpair','shift0','shift1'))<=.05
  x['latepass']='''),("groups[x['scale']","groups[x['width']"),('both latepass','both latepass pass32 pass120 pass1200 offsetok'))
