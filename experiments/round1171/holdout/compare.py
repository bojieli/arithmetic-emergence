import sys,numpy as np
sys.path.insert(0,'../../round1136/convergence')
from orders import obs,stats,calc
def pair(tag,r):
 return obs(calc('../../round'+r+'/compact/rest',70.),calc('compact/'+tag,70.),.4)
x=pair('half','1147/wide')
y=pair('medium','1148/space')
stats(x,y,.4)
