import sys
sys.path.insert(0,'../../round942/front')
sys.path.insert(0,'../../round734/local')
from scan import *
import rotor
_,links,_,_=rotor.graph(4)
def score(a,x):
    z=1/det(T[a],x)
    return ((c-z)/x**2).min()
