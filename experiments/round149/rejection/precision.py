from pathlib import Path
exec(Path('adaptive.py').read_text().split('for fname')[0])
original=intensity
for bits in [52,48,44,42,40,38,36,32,24]:
 def intensity(u):return [round(x*2**bits)/2**bits for x in original(u)]
 total=[0]*6
 for name in ['local','held']:
  for line in Path(name+'.jsonl').read_text().splitlines():
   (a,b,g,k,p),r=json.loads(line)
   w=a*b%5 if a>=0 and b>=0 and g else 5
   val,q=reject(r)
   z=classify(val,1.,1e-12*(1024 if g==.032 else 1))
   total[(0 if w==5 else 2 if g==.001 else 4)+int(z!=w)]+=1
 print(bits,total)
