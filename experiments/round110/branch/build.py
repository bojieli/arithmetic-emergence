from pathlib import Path
root=Path('../../round109/localized')
s=(root/'model.cu').read_text().replace('__constant__ double cell[5];','__constant__ double cell[5];\n__device__ int bad;')
s=s.replace(' for(unsigned z=0;z<5;z++){\n  double a=2*M_PI*r*z/5;', ''' if(r<0){
  r=-r;if((x+y+w)&1)env=-env;
 }
 for(unsigned z=0;z<5;z++){
  double a=2*M_PI*r*z/5;''')
s=s.replace('  p[i]=next;', '''  if(!isfinite(next)||fabs(next)>2.||fabs(a)>2.||fabs(b)>2.){atomicExch(&bad,1);next=0.;}
   p[i]=next;''')
s=s.replace(' for(int mode=0;mode<3;mode++){',' int guard=0;OK(cudaMemcpyToSymbol(bad,&guard,4));\n for(int mode=0;mode<(T==8?1:3);mode++){')
s=s.replace('   if(k%40==0)','''   if((k+1)%8==0){
    OK(cudaMemcpyFromSymbol(&guard,bad,4));
    if(guard){fprintf(stderr,"excursion %d by step %d\\n",mode,k+1);return 7;}
   }
   if(k%40==0)''')
Path('model.cu').write_text(s)
s=(root/'launch.sh').read_text()
s=s.replace('reference|blank|near600|near700|wide700|wide800|second700|half700','lowpilot|highpilot|lower|equalE|equalL|equalE800')
Path('launch.sh').write_text(s)
s=(root/'analyze.py').read_text()
s=s[:s.index('def verify()')]+s[s.index('def radial'):]
s=s[:s.index('def contrasts()')]
s=s.replace('if t in times:', 'if t in times or t in (360,400):').replace('   primary.extend(measured)','   if t in times:primary.extend(measured)')
s=s.replace("out=dict(name=key", """for idx,m in enumerate(data):
  m0=metrics(m,8)
  m0['spatial']=.008/10*fmean(row[1] for row in m[:8])
  snapshots[8][['tangent','uncoupled','full'][idx]]=m0
 out=dict(name=key""")
s+="""
def summary():
 out=pair('equalE','equalE800')
 d={}
 for key in ('lower','equalE','equalL','equalE800'):
  raw=json.loads(Path(key+'.json').read_text())
  a=raw['snapshots']
  s=a['320']['full']
  m=a['8']['tangent']
  b=curvature(key!='lower')
  score=dict(initial=m,growth=s['r_last']/s['r0'],prediction=sqrt(1+(b*63.8/7.5**2)**2),
     gamma0_growth=a['320']['uncoupled']['r_last']/a['320']['uncoupled']['r0'],
     primary_containment=s['min_inside'],primary_growth=s['max_growth'],
     source_320=s['source'],energy_320=s['energy'],J_E=s['source_over_energy'],
     errors={t:[a[t]['scores'][f]['point'] for f in ('potential','inward')] for t in ('240','280','320','360','400')})
  d[key]=score
  print(key,score,flush=True)
 for key in ('equalE','equalL','equalE800'):
  for measure in ('source','energy','spatial'):
   d[key][measure+'_ratio']=d[key]['initial'][measure]/d['lower']['initial'][measure]
 Path('pairs.json').write_text(json.dumps(dict(box=out,comparison=d),indent=1))
if __name__=='__main__':
 for k in sys.argv[1:] or ['lower','equalE','equalL','equalE800','pairs']:
  if k=='pairs':summary()
  else:study(k)
"""
Path('analyze.py').write_text(s)
