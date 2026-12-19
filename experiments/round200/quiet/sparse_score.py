from contextlib import redirect_stdout
from io import StringIO
with redirect_stdout(StringIO()):
 from score import *
h,f=Path('sparsecommit.sha256').read_text().split()
assert hashlib.sha256(Path(f).read_bytes()).hexdigest()==h
sp=array('d',Path('sparse.bin').read_bytes())
pos=0;out={}
for (mask,c),rows in rr.items():
 stats=[[0,0,0,0,0]for _ in range(3)];g=[0,0]
 for i,row in rows.items():
  a,s,m,b,u,v=sp[pos:pos+6];pos+=6
  group,delay,shift,k=info[i]
  if group==15:
   g[0]+=abs(s-shift)<.005
   j=keys[i][1];r1=j[3];r2=(3*j[5])%5
   g[1]+=u==min(r1,5-r1) and v==min(r2,5-r2)
  for pred,stat in zip([a,label(m),b],stats):
   if group==15:
    stat[0]+=pred==k;stat[1]+=pred!=5 and pred!=k;stat[2]+=pred==5
   else:stat[3 if group else 4]+=pred!=5
 print(mask,c,*g,*[','.join(map(str,v))for v in stats])
 out[str(mask)+'-'+str(c)]=[g,stats]
assert pos==len(sp)
Path('sparse.json').write_text(json.dumps(out,separators=(',',':')))
