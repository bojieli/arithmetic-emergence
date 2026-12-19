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
 a,b,u,v,m,g,h=job
 want=[a*b%5 if m&3==3 and g else 5,u*v%5 if m&12==12 and g else 5]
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
if __name__=='__main__':
 out=[]
 with gzip.open('data.gz')as f:
  for i,line in enumerate(f):
   j,r=json.loads(line);assert tuple(j)==J[i]
   if i==17:
    old=json.loads(gzip.decompress(Path('../../round166/train/train2.gz').read_bytes()))[1]
    assert all(a[:18]==b[:18] for a,b in zip(old,r,strict=True))
   out.append(record(j,r))
 assert len(out)==len(J)
 for title,rows in [('primary',out[:5]),('control',out[17:22]),('new assignments',[out[0]]+out[34:]),('omissions',out[5:17]),('old omissions',out[22:34])]:
  print(title);stats(rows)
  print('mins',*[round(min(z['enclosure'][1][j]for z in rows),7)for j in range(4)])
 Path('results.json').write_text(json.dumps(out))
