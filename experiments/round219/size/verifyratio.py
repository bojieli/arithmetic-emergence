from simulate import *
from series import decide,rat
from collections import defaultdict
from hashlib import sha256
coef=json.load(open('coeff.json'))
r=random.Random(219523419)
fresh=[]
for L,m,q in original+[(12,i,i//math.gcd(i,12))for i in range(1,17)]:
 for gamma in (r.uniform(.015,.055),0):
  fresh.append([L,m,q,.01,gamma,0])
r.shuffle(fresh)
obs=[None]*len(fresh)
with tempfile.TemporaryDirectory()as t:
 for L in (12,14,18):
  exe=t+'/trial'
  subprocess.run(['c++','-std=c++17','-I.','-O3','-x','c++','-','-o',exe],input=code(L),text=True,check=True)
  ids=[i for i,j in enumerate(fresh)if j[0]==L]
  rows=subprocess.check_output([exe],input=''.join(' '.join(map(str,fresh[i][1:]))+'\n'for i in ids),text=True).splitlines()
  for i,line in zip(ids,rows,strict=True):
   obs[i]=[L,.01,*map(float,line.split()[:2])]
data=json.load(open('records.json'))
p=[decide(coef[str(x[0])],*x[1:4])for x in obs+data]
Path('ratios.json').write_text(json.dumps([obs,p]))
Path('ratio.sha256').write_text(sha256(Path('ratios.json').read_bytes()).hexdigest()+'  ratios.json\n')
tags=[('fresh'if g else 'off',L,m,q,h,g,0,None)for L,m,q,h,g,s in fresh]+json.load(open('keys.json'))
groups=defaultdict(list)
for (tag,L,m,q,h,g,_,_),v in zip(tags,p,strict=True):
 if tag in ('random','fixed','extra','zero'):tag='active'if g else 'zero'
 if tag in ('none','linear','matched'):continue
 groups[tag,h].append([v[0]==m,v[0]!=m and v[0]!=0,v[0]==0,v[1]==m,abs(rat(coef[str(L)],m)-v[2])])
for k,rows in sorted(groups.items()):
 print(k,len(rows),*[sum(v[i]for v in rows)for i in range(4)],max(v[-1]for v in rows))
