from score import *
groups={'baseline':[0],'singles':[1,2,4,8],'first':[3],'second':[12],'same':[5,10],'mixed':[6,9],'higher':[7,11,13,14,15]}
def components(rows,slot,ch,idx=114):
 j=9+9*slot+2*ch
 y=[complex(*rows[m][idx][j:j+2]) for m in range(16)]
 z=y[:]
 for bit in (1,2,4,8):
  for m in range(16):
   if m&bit:z[m]-=z[m^bit]
 assert abs(sum(z)-y[15])<1e-10*max(map(abs,y))
 return {key:sum(z[i] for i in group)for key,group in groups.items()}
if __name__=='__main__':
 rows={}
 for path in ['data.gz','extra.gz']:
  for line in gzip.open(path):
   (a,b,u,v,m,g,h),r=json.loads(line)
   if (a,b,u,v,g,h)==(2,2,3,2,.032,1):rows[m]=r
 assert len(rows)==16
 for ch in [0,1]:
  data=components(rows,1,ch)
  print('channel',ch,'abs',abs(data['second']))
  print(*[(n,round(abs(z/data['second']),6))for n,z in data.items()])
