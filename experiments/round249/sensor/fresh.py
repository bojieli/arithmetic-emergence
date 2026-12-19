from acquire import *
def fresh():
 rng=random.Random(24993312)
 rows=[]
 for m in range(1,13):
  for name in ('blend','full','interior','small','off','free'):
   q=rng.choice([v for v in range(m)if 12*v%m==0])
   lam={'blend':0,'full':1,'small':10**rng.uniform(-5,-3)}.get(name,rng.uniform(.02,.98))
   eta=rng.uniform(.5,1.5)if (name=='off'or (name!='free'and rng.randrange(2)))else 0.
   rows.append([name,[m,q,rng.randrange(2),rng.uniform(.17,.25),0 if name in ['off','free']else rng.uniform(.01,.06),lam,eta,rng.uniform(.80,1.20)]])
 rng.shuffle(rows)
 return rows
if __name__=='__main__':
 jobs=fresh()
 with tempfile.TemporaryDirectory()as t:
  exe=t+'/sim'
  code=source().replace('cout<<v.u[i]/unit<<" ";','''cout<<v.u[i]/unit<<" ";
     if(j==6){world.advance(v,1,gamma);cout<<v.u[i]/unit<<" ";for(auto x:v.u)peak=max(peak,abs(eps*r*x));}''')
  subprocess.run(['c++','-O3','-std=c++17','-I.','-x','c++','-','-o',exe],input=code,text=True,check=True)
  data=''.join(' '.join(map(str,j+H+[test]))+'\n'for name,j in jobs)
  rows=subprocess.check_output([exe],input=data,text=True).splitlines()
 obs=[];keys=[]
 for (name,j),row in zip(jobs,rows,strict=True):
  v=list(map(float,row.split()));assert len(v)==17
  obs.append(v[:12]+[v[13],v[15]]);keys.append([name,j,[v[12],v[14]],v[16]])
 Path('fresh.json').write_text(json.dumps(obs,separators=(',',':')))
 Path('freshkey.json').write_text(json.dumps(keys,separators=(',',':')))
