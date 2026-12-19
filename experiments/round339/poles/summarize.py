from statistics import median
rows=[l.split()for l in open('generic.txt')][1:]
print('variant n divergence amplitude_error skew')
for variant in ('boost','notboost','notscale','matchF','full'):
 for n in (8,16,32,64):
  y=[[float(v)for v in r[3:]]for r in rows if r[1]==str(n)and r[2]==variant]
  assert len(y)==12
  print(variant,n,*['%.8g'%median(x)for x in list(zip(*y))[2:]])
