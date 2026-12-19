"""Decoder inputs never include positions, counter labels, m, s or q."""
from math import isqrt
from collections import deque, Counter

def exact_cube(n):
 t=round(n**(1/3))
 if t<1 or t**3!=n:raise ValueError('invalid cubic size')
 return t

def recover(neighbors,root):
 """One connected component. A graph oracle returns only distinct vertex ids."""
 degree=len(neighbors(root))
 b,rem=divmod(degree-2,4)
 if b<1 or rem:raise ValueError('invalid degree')
 def local(node):
  links=neighbors(node)
  if len(links)!=degree or node in links or len(set(links))!=degree:raise ValueError('invalid neighbors')
  return links
 def axes(node):
  links=local(node)
  near={i:set(local(i)) for i in links}
  if any(node not in neigh for neigh in near.values()):raise ValueError('asymmetric')
  squares={x:sum(len(near[x]&near[y])-1 for y in links if x!=y) for x in links}
  census=Counter(squares.values())
  if b==1 and census=={4:6}:return []
  if census!={4*b:2,2+(b-1)*(7*b-1):4*b}:raise ValueError('incompatible squares')
  return [x for x in links if squares[x]==4*b]
 pair=axes(root)
 if pair:
  ring={root};prev,curr=root,pair[0]
  while curr!=root:
   if curr in ring:raise ValueError('bad cycle')
   ring.add(curr)
   other=axes(curr)
   if len(other)!=2 or prev not in other:raise ValueError('inconsistent commuting axis')
   prev,curr=curr,other[1] if other[0]==prev else other[0]
  s=len(ring)
 seen={root}
 queue=deque([root])
 while queue:
  for i in local(queue.popleft()):
   if i not in seen:
    seen.add(i)
    queue.append(i)
 N=len(seen)
 if not pair:s=exact_cube(N)
 d,rem=divmod(N,s**3*b)
 if rem or s<3 or s%2==0 or d==0 or s%d or d%b or bool(pair)!=(d>1):raise ValueError('incompatible component')
 return dict(s=s,b=b,d=d,N=N)

def contract(count,strong,weak):
 """Connected components of the large-magnitude impulses. Directions are discarded."""
 parent=[-1]*count
 def find(i):
  while parent[i]>=0:
   j=parent[i]
   if parent[j]>=0:parent[i]=parent[j]
   i=j
  return i
 for a,t in strong:
  i,j=find(a),find(t)
  if i==j:continue
  if parent[i]>parent[j]:i,j=j,i
  parent[i]+=parent[j]
  parent[j]=i
 nodes={i:set() for i,n in enumerate(parent) if n<0}
 for a,t in weak:
  i,j=find(a),find(t)
  if i!=j:
   nodes[i].add(j)
   nodes[j].add(i)
 return nodes,find(0)
