import csv
terms={}
for l in open('terms.txt'):
 h,s,c,i,K,J,U,k,g=map(float,l.split())
 terms[h,s,c,[0,.05,.15,.30,.50][int(i)]]=dict(K=K,J=J,U=U,k=k,g=g,G=J-g,total=K+J+U,E=K+J+U-k-g)
assert len(terms)==160
checks=[];rows=[]
for r in csv.DictReader(open('../../round1418/energy/summary.csv')):
 h,s,a=map(float,(r['h'],r['seed'],r['contrast']))
 x,y=[terms[h,s,c,a] for c in [0,1]]
 for c,t in enumerate([x,y]):
  for k in ['total','E']:checks.append(abs(t[k]-float(r[k+str(c)])))
 if float(r['dt'])==.0625:rows.append(dict(h=h,seed=s,a=a,**{k:y[k]-x[k] for k in x}))
print(len(checks),max(checks))
assert max(checks)<1e-8
with open('summary.csv','w') as f:
 w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
for h in [.5,1]:
 g=[r for r in rows if r['a']==.15 and r['h']==h]
 print(h,len(g),sum(r['J']<0<.5*r['E']<r['G'] for r in g),sum(r['g']<r['total']<0 for r in g))
 for k in ['J','G','g','U','total','E']:print(k,min(r[k] for r in g),max(r[k] for r in g))
