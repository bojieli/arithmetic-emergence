from itertools import product
def path(x,y,z,directions):
 sites=[(x,y,z,0)]
 for dx,dy in directions:
  z=(z+x*dy)%5
  x+=dx;y+=dy
  sites.append((x,y,z,0))
 return sites
def edges(points):return list(zip(points,points[1:]))
def choices(z):
 m=4 if z in (1,4) else 6
 out=[]
 for moves in product(((1,0),(-1,0),(0,1),(0,-1)),repeat=m):
  p=path(0,0,z,moves)
  if p[-1]!=(0,0,0,0) or len(set(p))!=m+1:continue
  routes=[path(x,y,z,moves) for x in range(-4,5,2) for y in range(-20,21,10)]
  E=[e for r in routes for e in edges(r)]
  if all(r[-1][2]==0 for r in routes) and len(set(E))==len(E):out.append((moves,set(E)))
 return out
def find():
 C={z:choices(z) for z in (1,4,2,3)}
 def seek(sol,seen):
  if len(sol)==4:return sol
  z=(1,4,2,3)[len(sol)]
  for p,E in C[z]:
   if E.isdisjoint(seen):
    q=seek({**sol,z:p},seen|E)
    if q:return q
 return seek({},set())
if __name__=='__main__':print(find())
