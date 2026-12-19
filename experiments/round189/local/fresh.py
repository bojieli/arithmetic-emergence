from acquire import *
def extended(h):
 rng=random.Random(749221 if h==.1 else 699599)
 rows=design()
 for row in rows:
  row[7]=3197 if h==.1 else 1597
  row[9:11]=[rng.uniform(-math.pi,math.pi)for i in range(2)]
  row[14]=h
 rng.shuffle(rows)
 return rows
if __name__=='__main__':
 with tempfile.TemporaryDirectory()as t:
  exe=compile(t)
  for h,name in [(.1,'extended'),(.05,'weak')]:
   jobs=extended(h)
   size=jobs[0][7]//8+1
   with open(name+'.bin','wb')as f:
    for i in range(0,len(jobs),25):
     args=''.join(' '.join(map(str,b))+'\n'for b in jobs[i:i+25])
     raw=array.array('d',subprocess.check_output([exe],input=args.encode()))
     assert len(raw)==25*(10*size+1)
     for j in range(25):
      base=j*(10*size+1)
      v=raw[base:base+10*size+1]
      for k in range(0,10*size,10):f.write(v[k:k+2].tobytes())
      f.write(v[-1:].tobytes())
     print(name,i+25,flush=True)
