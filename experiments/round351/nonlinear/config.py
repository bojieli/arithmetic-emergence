from pathlib import Path
import sys,json
tags=['01234','01214','01414','04121','04221','01324','01004','03003','01241','02213']
carriers=[8,16,32]
times=[4,8,12,16,24,28,30,32]
settings=[(0,.01),(1,.01),(1,-.01),(1,.1),(1,-.1)]
def plan():
 for k in carriers:
  for tag in tags:
   for nl,a in settings:yield tag,a,nl,k
if __name__=='__main__':
 d=int(sys.argv[1]);print(600*d,d)
 for row in plan():print(*row)
