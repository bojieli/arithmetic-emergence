from pathlib import Path
def edit(f,*pairs):
 p=Path(f);s=(Path('../../round1311/lifetime')/f).read_text()
 for a,b in pairs:
  assert a in s,a
  s=s.replace(a,b)
 p.write_text(s)
edit('fetch.py',('ae1311','ae1351'))
edit('launch.py',('ae1311','ae1351'),("'profile.txt'","'profile.txt','carriers.txt'"))
edit('monitor.py',('>=144','>=29'),('range(288)','range(1200)'))
edit('jobs.py',('ae1309','ae1349'),('''  for h,d in [(1,.125),(1,.0625),(.5,.0625)]:
   for s in [1.5,1.25]:yield rank,(s,h,d,0,1,rank+65)''','''  h,d=[(1,.125),(1,.0625),(.5,.0625)][rank%3]
  yield rank,(1.25,h,d,3,1,153+rank//3)
  if rank in [9,10,11]:yield rank,(1.25,h,d,3,1,84)
  if rank in [2,5]:yield rank,(1.25,.25,.03125,3,1,84 if rank==2 else 153)'''))
src=Path('../../round1316/interference/equilibrium.cu').read_text()
edit('equilibrium.cu',(' double u0,u1,tail;',src[src.index(' double modes'):src.index(' double u0')]+ ' double u0,u1,tail;'),*[(v+'[j%25]',f'modes[ell][{i}][j]') for i,v in enumerate(['r0','i0','r1','i1'])],('whole=t==0||','whole=t==0||t==lround(4800/dt)||'))
edit('analyze.py',("proj=np.stack([vec('r0')+1j*vec('i0'),vec('r1')+1j*vec('i1')],axis=1)/125","a0,b0,a1,b1=np.loadtxt('carriers.txt').reshape(8,4,125)[3]\nproj=np.stack([a0+1j*b0,a1+1j*b1],axis=1)/125"),('a[-1,i,0]','a[n-1,i,0]'),("    common=core", """    def rates(base):
     e=(phase[4800:n,i]-phase[2400:n-2400,i])/phase[2400,base]-1
     return float(abs(e[:,0]).max()),float(abs(e[:,1]).max()),float(abs(e[:,0]-e[:,1]).max())
    r=rates(0)
    x.update(rate0=r[0],rate1=r[1],firstpair=r[2],selfpeak=max(rates(i)),firstpass=max(r)<=.0005)
    common=core"""),('    rows.append(x)',"""    x['combined']=x['joint'] and x['firstpass'] and x['energy']<=1e-5
    rows.append(x)"""))
edit('score.py',(" base=Path('../../round1308/transfer/results/1301')/f.parent.name/f.name\n ref=json.loads(base.read_text()) if base.exists() else None",""" refs=list(Path('../../round1318/readout/results/1316').glob('*/'+f.name))
 ref=json.loads(refs[0].read_text()) if refs else None
 prior=list(Path('../../round1316/interference/results').glob('*/'+f.name))
 old=json.loads(prior[0].read_text())['rows'] if prior else None"""),('  rows.append(x)',"""  if j%2==0 and old:
   b=[y for y in old if y['eps']==x['eps'] and y['noise']==x['noise']]
   assert len(b)==4
   for k,l,op in [('rate0','rate0',max),('rate1','rate1',max),('firstpair','pair',max),('retention','retention',min),('drift','drift',max),('extra','extra',max)]:
    checks.append(abs(x[k]-op(y[l] for y in b)))
  x['control']=seed==84
  rows.append(x)"""),('144 batches, accepted','29 batches,'),("['scale','h'","['control','h'"),('fixed joint,scaled joint','fixed joint,scaled joint,firstpass,combined'),("'joint','scaled_joint'","'joint','scaled_joint','firstpass','combined'"),('<1e-6','<1e-7'))
