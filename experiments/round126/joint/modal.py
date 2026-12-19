from run import *
def inspect():
 raw=array('d',Path('modal.bin').read_bytes())
 if sys.byteorder!='little':raw.byteswap()
 rows=[r for r in analyze() if r['probe']]
 ix=0
 for base in range(0,len(rows),6):
  for tag in ['exact','forecast','none']:
   for j in range(6):
    r=rows[base+j]
    v=raw[ix:ix+15];ix+=15
    z=[complex(a,b) for a,b in zip(v[5:10],v[10:15])]
    c=sum(z)/5
    diff=[(v-c)/(1+c) for v in z]
    r[tag]=dict(neutral=harmonic(v[:5]),phase=cmath.phase(1+c),angle=harmonic([cmath.phase(1+x) for x in diff]),intensity=harmonic([2*x.real+abs(x)**2 for x in diff]),residual=c)
 assert ix==len(raw)
 def key(r,a,b):return r['q'],r['tag'],a,b,r['d'],r['g'],r['j']
 index={key(r,r['a'],r['b']):r for r in rows}
 assert len(index)==len(rows)
 for r in rows:
  for tag in ['exact','forecast','none']:
   def p(a,b):return index[key(r,a,b)][tag]['phase']
   a,b=r['a'],r['b']
   r[tag]['delta']=p(a,b)-p(-1,-1)
   r[tag]['both']=p(a,b)-p(a,-1)-p(-1,b)+p(-1,-1)
 return rows
def summary(rows):
 main=[r for r in rows if r['tag']=='main']
 for j in [2,4,5]:
  active=[r for r in main if r['target']!=None and r['j']==j]
  omit=[r for r in main if r['target']==None and r['j']==j]
  for k in ['neutral','angle','intensity','delta','both']:
   print(j,k,'minmax',min(abs(r['exact'][k]) for r in active),max(abs(r['exact'][k]) for r in active),
    'scalar err',max(abs(r['exact'][k]-r[k]) for r in active),'forecast err',max(abs(r['forecast'][k]-r['exact'][k]) for r in active))
   if k not in ['both','delta']:
    print('answers',Counter(None if read(r['exact'][k])==None else (read(r['exact'][k])-r['target'])%5 for r in active),
       'null',max(abs(r['exact'][k]) for r in omit),'disagree',sum(read(r['exact'][k])!=read(r[k]) for r in active+omit))
 for r in rows:
  if r['a']==2 and r['q']==1 and r['j']==4 and (r['tag']=='main' and r['g'] or r['b']==2 and r['d']==8):
   print(r['tag'],r['d'],r['b'],r['g'],*[f"{r['exact'][k]:.8g}" for k in ['phase','delta','both']],abs(r['exact']['angle']),abs(r['exact']['intensity']))
if __name__=='__main__':
 r=inspect()
 summary(r)
 Path('modal.json').write_text(json.dumps(r,default=lambda z:[z.real,z.imag],allow_nan=False,separators=(',',':'))+'\n')
