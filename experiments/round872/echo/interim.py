import score as s
read=s.read
def prefix(p,tag,q,n=720):
 if q=='p' and tag=='isolated':
  a=s.np.loadtxt('prefix_p200.txt').reshape(725,2,3,10)[:,0,:,6]
  return a
 return read(p,tag,q,n)
s.read=prefix
exec(open('score.py').read().split('def age')[1].split('def slope')[0].join(['def age','']).replace('1080','724'),vars(s))
s.main()
