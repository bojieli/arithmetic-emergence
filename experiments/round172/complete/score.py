from run import *
import cmath
D=math.tau/5
def read(r,slot,ch):
 j=9+slot*9
 I,V,A,B=[complex(*r[t:t+2])for t in range(j,j+8,2)]
 z=V if ch else I
 phase=2*cmath.phase(z*A*B.conjugate())/D
 amp=abs(V)if ch else abs(I)/r[j+8]
 good=amp>(1e-12 if ch else 1.024e-9)and min(abs(A),abs(B))>1e-6 and(ch or r[j+8]>1e-6)
 return [int(3*round(phase)%5)if good else 5,amp,abs(A),abs(B),phase]
def record(job,r):
 a,b,u,v,m,g,h=job[:7]
 want=[a*b%5 if m&3==3 and g else 5,u*v%5 if m&9==9 and g else 5]
 y=[r[34],r[114]]
 assert all(abs(row[0]-t)<1e-9 for row,t in zip(y,[29.4,37.4]))
 return dict(job=job,want=want,enclosure=[row[5:9]for row in y],calls=[[read(row,s,ch)for s,row in enumerate(y)]for ch in range(2)])
def stats(rows):
 for ch in [0,1]:
  for slot in [0,1]:
   act=[q for q in rows if q['want'][slot]!=5]
   omit=[q for q in rows if q['want'][slot]==5]
   label=lambda q:q['calls'][ch][slot][0]
   print(ch,slot,'correct',sum(label(q)==q['want'][slot]for q in act),'of',len(act),'abstain',sum(label(q)==5 for q in act),'false',sum(label(q)!=5 for q in omit),'of',len(omit))
def later(r,q):
 for ch in range(2):
  q['calls'][ch].extend(read(r[t-260],1,ch) for t in [384,385,386])
def assess(rows):
 for ch in [0,1]:
  for slot in [0,1,3,'triple']:
   def pair(q):
    labels=[c[0]for c in q['calls'][ch]]
    label=labels[slot]if slot!='triple' else (labels[3]if len(set(labels[2:]))==1 else 5)
    want=q['want'][0 if slot==0 else 1]
    return want,label
   z=[pair(q)for q in rows]
   print(ch,slot,'correct',sum(u==v!=5 for u,v in z),'active',sum(u!=5 for u,v in z),'blank',sum(u!=5 and v==5 for u,v in z),'false',sum(u==5!=v for u,v in z),'invalid',sum(u==5 for u,v in z))
   if slot in (1,3):
    print('errors',[(i,u,v)for i,(u,v)in enumerate(z)if u!=v])
if __name__=='__main__':
 out=[]
 for i,line in enumerate(gzip.open('data.gz')):
  j,r=json.loads(line);assert tuple(j)==J[i]
  q=record(j,r);later(r,q);q["late"]=r[125][5:9];out.append(q)
 assert len(out)==len(J)
 for title,rows in [('primary',out[:100]),('controls',out[100:])]:
  print(title);assess(rows)
  print('mins',*[round(min(z['enclosure'][1][j]for z in rows),7)for j in range(4)])
 Path('results.json').write_text(json.dumps(out))
