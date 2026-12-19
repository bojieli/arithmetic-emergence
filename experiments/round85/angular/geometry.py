"""D4-symmetric rings. Interleaving order is angular counterclockwise."""
import math
base=[(5,0),(4,3),(3,4),(0,5),(-3,4),(-4,3),(-5,0),(-4,-3),(-3,-4),(0,-5),(3,-4),(4,-3)]
sites=[(0,0)]+[(j*x,j*y) for j in (1,2,3) for x,y in base]
assert len(set(sites))==37 and all(x*x+y*y==25 for x,y in base)
def cuda():
    return '__constant__ int ringX[37]={'+','.join(str(x) for x,y in sites)+'};\n__constant__ int ringY[37]={'+','.join(str(y) for x,y in sites)+'};\n'
