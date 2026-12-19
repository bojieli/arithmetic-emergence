from analyze import *
def response(step,k,nmu=512,reduced=True):
 x=read('s'+step)
 t=x[0]
 i=freq.index(k)
 u,d,_,j=x[2+4*i:6+4*i]
 score=scorer(t,u,d)
 if reduced:
  T,y,f=read(f'v{step}-{k}-{nmu}')
 else:
  T,y,_,_,f,*_=read(f'f{step}-{k}')
 idx=[round(t0/T[1]) for t0 in t]
 assert max(abs(a-y[l]) for a,l in zip(u,idx))<1.e-10
 z=score([g2*f[l] for l in idx])
 total=score([g2*(f[l]+q) for l,q in zip(idx,j)])
 return dict(feedback=z,combined=total)
def compare():
 r={}
 for k in freq[:5]:
  row={}
  for h in ('.2','.1','.05','.025'):
   if h=='.025' and not Path(f'v{h}-{k}-512.dat').exists():continue
   if h=='.05' and not Path(f'f{h}-{k}.dat').exists():continue
   try:row[h]=response(h,k,reduced=h=='.025')
   except (IndexError,AssertionError,ValueError):continue
  row['center']=response('.1',k)
  if k in (0,4):row['double']=response('.1',k,1024)
  print(k,[(h,round(v['feedback']['delay']*1e6,10),round(v['combined']['delay']*1e6,10)) for h,v in row.items()])
  r[k]=row
 checks={}
 for a,b in [('.1','center'),('center','double'),('.2','.1'),('.1','.05'),('.05','.025')]:
  if b not in r[0]:continue
  vals={k:abs((v[a]['feedback']['delay']-v[b]['feedback']['delay'])/r[0][b]['feedback']['delay']) for k,v in r.items() if a in v and b in v}
  checks[f'{a} to {b}']=vals
  print(a,b,max(vals.values()))
 if all('.025' in row and '.05' in row for row in r.values()):
  Path('extra.json').write_text(json.dumps(dict(records=r,checks=checks),indent=1))
if __name__=='__main__':compare()
