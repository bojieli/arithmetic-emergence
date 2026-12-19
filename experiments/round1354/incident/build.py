from pathlib import Path
base=Path('../../round1351/oriented')
pulse=Path('../../round1349/durations')
def segment(s,a,b):return s[s.index(a):s.index(b,s.index(a))]
for f in ['jobs.py','monitor.py','launch.py','fetch.py']:
 s=(base/f).read_text().replace('ae1351','ae1354').replace('ae1349','ae1353').replace('>=29','>=27')
 if f=='jobs.py':
  s=s.replace('3,1,153+rank//3','3,3,153+rank//3')
  s=s.replace(segment(s,'  if rank in','if __name__'),'''  if rank<3:yield rank,(1.25,h,d,3,0,153)
''')
 Path(f).write_text(s)
s=(base/'equilibrium.cu').read_text().replace('T=lround(4800*s*s)','T=4800')
src=(pulse/'coupling.cu').read_text()
body=segment(src,'   double duration=','\n  }\n }\n double *a').replace('duration=atof(argv[4])','duration=384.').replace('.006*G','(full?.006:0.)*G')
s=s.replace(segment(s,'   for(int c=0;c<4;c++){\n    double eps','\n  }\n }\n double *a'),body)
Path('equilibrium.cu').write_text(s)
s=(pulse/'analyze.py').read_text()
known=(base/'analyze.py').read_text()
s=known[:known.index('def run(name):')]+s[s.index('def incident('):]
s=s.replace('np.sqrt(.95)/1.75','np.sqrt(.95)').replace('9601,5,388','9601,5,389').replace('truthB=.95/scale**2','truthB=.95').replace('e=[0,.01,.003][int(probe)]','probe=int(probe)').replace('a[:,:,9:13:2]','a[:,:,384:388:2]').replace('a[:,:,10:13:2]','a[:,:,385:388:2]').replace('width=int(code)','width=384').replace('lam=1.;e=.006','e=.006 if probe else 0').replace('[1340,seed,3,','[1298,seed,probe,').replace('a[:,i,13:]','a[:,i,9:384]')
s=s.replace(segment(s,'   estimate,B=','   x=dict('),'   result=observe(observed,h)\n')
s=s.replace('a[:,i,3].min()', 'a[:,i,388].min()').replace('estimate=estimate,B=B,identified=identified,lam=lam,','').replace('joint=timing and physical and identified','joint=timing and physical')
Path('analyze.py').write_text(s)
s=(pulse/'score.py').read_text().replace('==48','==27').replace('of 48','of 27')
s=s.replace(segment(s,' ref=Path',' for i,x in enumerate'),''' refs=list(Path('../../round1351/oriented/results').glob('*/'+f'{s}_{h}_{d}_3_1_{seed}.out'))
 if refs:
  controls=[r for r in json.loads(refs[0].read_text())['rows'] if r['stop']==4800 and r['eps']==(.006 if probe else 0)]
  for x,y in zip(data['rows'][:2],controls,strict=True):
   for k in ['accepted','inferred','exact','readout']:assert x[k]==y[k]
   for k in ['error','individual','pair','retention','scaled']:
    if y[k] is None:assert x[k] is None
    else:checks.append(abs(x[k]-y[k]))
   checks.extend([abs(x['charge']-y['drift']),abs(max(x['ordinary'],x['central'],x['firstpair'])-y['selfpeak'])])
''')
s=s.replace("x['width']==profile","x['width']==384").replace(" and x['identified']","").replace(",x['lam']","").replace("seed,.006,[1e-6,1e-5][i%2],1.","seed,.006 if probe else 0,[1e-6,1e-5][i%2]").replace("x['identified'] and ","")
s=s.replace(segment(s,"  for key in ['estimate','B']","  for k in [0,1]"),"")
s=s.replace(segment(s,"  x['bias']=","  assert x['scale']"),"  x['primary']=x['offsetok'] and x['pass1200']\n")
s=s.replace('==.95/s**2','==.95').replace("groups[x['width']","groups[x['eps']").replace("keys='identified","keys='primary").replace(segment(s,"'worst error',","','.join(keys)"),"")
s=s[:s.index("print('training fit differences'")]
Path('score.py').write_text(s)
