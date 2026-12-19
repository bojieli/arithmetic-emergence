s=open('certify.py').read().split(' good=')[0]
exec(s+'''
 def reject(f):
  for a in range(r*n):
   d=[ds[b][a]+2 for b in f]
   if any(path(d[:l])<0 for l in range(1,n)) or cycle(f,a,2)<0:return a
  raise AssertionError(f)
 f=[0,1,2,3,6,7,4,5,8,9,10,13,14,11,12]
 assert sorted(f)==list(range(n))
 passed(f)
 print('strictly above',g,f)
 for i in range(n):
  a=reject([(i*b)%n for b in range(n)])
  print('strictly below, slope k j',i,r-a//n,a%n)
run(15,F('0.404151'))
''')
