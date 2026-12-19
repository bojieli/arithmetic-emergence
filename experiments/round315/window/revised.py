import os,sys
sys.path.insert(0,'../../round316/stencil')
import stencil
from cone import *
m,l=map(int,sys.argv[1:])
for n in [4,8,16,32,64,128]:
 for width in (n,1):sweep(n,width,m,l)
