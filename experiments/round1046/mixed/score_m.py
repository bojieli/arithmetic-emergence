import sys,numpy as np
sys.path.insert(0,'../../round1000/time')
from evaluate import run
for j,vol in [(1,False),(1,True),(0,False),(2,False)]:
 b=run('.','m','.04',j,vol)
 f=run('../../round985/finewalk','m','.02',j,vol)
 print('gap',b[0,4]-b[0,5],b[0,4]-b[0,5]>8)
 print('fine-coarse',f-b,'stable',abs((f-b)[0,4:])<2)
 if not vol:
  a=run('../../round969/walk','m','.04',j)
  print('B-A',b-a,'stable',abs((b-a)[0,4:])<2)
