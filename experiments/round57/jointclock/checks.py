from analyze_dense import *
def checks():
 b=[read(j) for j in range(3)]
 out=dict(overlap=compare(b,'contiguous.txt'),original=compare(b,'reference.txt'))
 q=[]
 for d in [-1,0,1,2]:
  data=load_dense(d)
  for r,a in data.items():
   pilot=angles(signal(a[1][300:],6))
   for idx in [2,3]:
    w=angles(signal(a[idx],6));z=signal(a[idx],6)
    turns=(w[-1]-w[0]-pilot[-1]+pilot[0])/math.tau
    q.append(dict(axis=d,radius=r,source=idx,relative_turns=turns,max_step=max(abs(x-y) for x,y in zip(w,w[1:])),min_abs=min(map(abs,z))))
 out['turns']=q
 Path('checks.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':checks()
