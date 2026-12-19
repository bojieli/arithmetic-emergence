from pathlib import Path
exec(Path('score.py').read_text().split('scores={}')[0])
for label,t,u in [('original',206,262),('followup',217,277)]:
 print(label,t,u)
 for m in [0,1]:
  A={}
  for k,r in R.items():
   b,mask,reuse,g=J[k];y=pair(r,reuse,m,t,u)
   a,z=y['first'],y['second']
   tags=[a['label'],z['label'],y['difference']]
   A[k]=tags
   print(k,m,*tags,'ratios %.4g %.4g refs2 %.4g %.4g ungated %d %d'%(a['ratio'],z['ratio'],z['refA'],z['refB'],a['ungated'],z['ungated']))
  if len(R)<len(J):continue
  for lo,hi in [(0,0),(1,1),(0,1)]:
   for prefix in ('train','separate'):
    x=[]
    for b in range(7):
     obs=A['train'+str(b)][:2]if prefix=='train'else[A['first'+str(b)][0],A['second'+str(b)][1]]
     if all(obs[j]==(-1)**j*2*b%7 for j in range(lo,hi+1)):x.append(b)
    print('successful',m,prefix,lo,hi,x)
  print('two-slot unreferenced correct',m,[b for b in range(7)if A['train'+str(b)][2]==2*b%7])
  print('false readings',m,[(k,j)for k,v in A.items()for j in (0,1)if v[j]!=7 and (J[k][1]>>(2*j)&3!=3 or not J[k][3])])
  for b in range(7):
   idx=u-182
   key=str(b)
   def z(pre):
    x=R[pre][idx]
    return binval(x,4,m)*(x[6]if m==0 else 1.)
   c=z('empty');f=z('first'+key);s=z('second'+key);a=z('train'+key)
   print('late interference',m,b,'first residual %.4g mixed %.4g phase %.4g'%(abs(f-c)/abs(s),abs(a-f-s+c)/abs(s),math.remainder(phase(a)-phase(s),7)))
  for tt in [t,u]:
   rows=[R['train'+str(i)][tt-182]for i in range(7)]
   print('position and shares',tt,[(min(x[j]for x in rows),max(x[j]for x in rows))for j in range(3,6)])
 if Path('precise.gz').exists():
  p=json.loads(gzip.decompress(Path('precise.gz').read_bytes()))
  f=R['train2']
  for m in (0,1):
   print('precision',m,[(pair(y,0,m,t,u)['first']['label'],pair(y,0,m,t,u)['second']['label'])for y in (f,p)],max(abs(binval(x,n,m)-binval(y,n,m))for x,y in zip(p,f)for n in (1,4)))
if len(R)==len(J):
 print('maximum Q drift',max(abs(x[2]/r[0][2]-1)for r in R.values()for x in r))
 for m in (0,1):
  for slot,lo,hi in [(0,192,225),(1,248,281)]:
   outcome=Counter()
   for t in range(lo,hi):
    y=[call(R['train'+str(b)][t-182],slot,m,0)['label']for b in range(7)]
    expected=[(-1)**slot*2*b%7 for b in range(7)]
    outcome.update('blank' if p==7 else 'correct' if p==w else 'wrong'for p,w in zip(y,expected))
   print('time sensitivity',m,slot,outcome)
