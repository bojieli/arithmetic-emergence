from statistics import median
r=[list(map(float,t.split()))for t in open('beat.txt')]
assert len(r)==640
print('min pass',min(t[4]for t in r))
for m in range(4):
 for n in (4,8,16,32,64):
  a=[t for t in r if t[1]==m and t[2]==n]
  v=[median(t[i]for t in a)for i in (5,6,7,8)]
  print(m,n,*v,'ratio',old/v[1]if n>4 else 0)
  old=v[1]
