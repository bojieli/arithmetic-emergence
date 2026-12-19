from design import *
def cases():
 out=[]
 for r,bg,a in [(1,1,.15),(2,1,.15),(1,-1,.15),(1,1,.015),(1,1,1.5)]:
  for j in ([0,1,-1,10,-10] if a==.15 else [0,10,-10]):
   for sx in ([1,-1] if j else [1]):
    out.append(dict(i=len(out),m=500,steps=320,ramp=1000,hold=160,bg=bg,j=j,bx=sx*60,bw=120,amp=a,width=9.5,**design(r,.16)))
 return out
if __name__=='__main__':Path('cases.json').write_text(json.dumps(cases(),indent=2)+'\n')
