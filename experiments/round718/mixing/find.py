def steps():
 def visit(r,x,y,z,used):
    if len(r)==25:
      if x==y==0 and z: return r,z
      return None
    for name,a,b in [('X',1,0),('Y',0,1),('x',-1,0),('y',0,-1)]:
      i,j=(x+a)%5,(y+b)%5
      if (i,j) not in used or (i==j==0 and len(r)==24):
        out=visit(r+name,i,j,(z+a*y)%5,used|{(i,j)})
        if out:return out
 return visit('',0,0,0,{(0,0)})
print(steps())
