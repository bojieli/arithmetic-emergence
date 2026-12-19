from validate import *
for q in tags:print(q,'weights',coeff(q))
for folder,n,i in cases:
 for tag in ['return' if folder.startswith('875') else 'pair','inverse']:
  for q in tags:
   try:a=score_one(q,folder+'/'+tag,n,0,[(i,n-8)])
   except FileNotFoundError:continue
   print(folder,tag,q,'before after',a[0])
