from trace import *
D=json.load(open('summary.json'));C=json.load(open('coherent_rank.json'))
def samples(file):return read(file+'.raw.gz')
def value(row,rho):return row[8]+row[9]+2*rho*row[10]
def stats(seq):return [min(seq),sum(seq)/len(seq),max(seq)]
out={}
for src,g in [('broad','std1'),('heavy','heavystd1')]:
 print(src)
 d=[];u=[]
 for p in ['0','.5','1','1.5']:
  start=D[g+'p0']['late']['incoherent'][1]
  end=C[g+'p'+p]['late']['coherent'][1]
  M=[start];errors=[]
  for a in ['.25','.50','.75']:
   rho=float(a);name='mix'+src+'_'+a+'_'+p
   rows=samples(name)
   assert len(rows)==1201
   o=summarize(rows)
   assert o['dM']<1e-8 and o['dE']<2e-5 and o['overlap']<1e-8
   z=stats([value(row,rho)for row in rows if row[0]>=20000])
   o['late']['physical']=z;out[name]=o
   M.append(z[1]);errors.append(z[1]-(1-rho)*start-rho*end)
   assert abs(o['E0']-D[g+'p0']['E0'])<1e-12
  M.append(end)
  sign=1 if end>=start else -1
  violation=max([0]+[(x-y)*sign for x,y in zip(M,M[1:])])
  print(p,' '.join('%.6f'%x for x in M),'max linear error %.6f'%max(map(abs,errors)),'monotonicity violation %.6f'%violation)
  d.append(M)
 print('spreads',[round(max(s)-min(s),6)for s in zip(*d)])
 a=samples('mix'+src+'_.50_.5');b=samples('direct'+src)
 diff=max(abs(value(x,.5)-value(y,0))for x,y in zip(a,b))
 print('direct representation max difference',diff)
 assert diff<1e-8
print('peak errors',*[max(x[k]for x in out.values())for k in ['dE','dM','overlap']])
Path('mix.json').write_text(json.dumps(out,indent=1))
