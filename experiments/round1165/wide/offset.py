from witness import read
import numpy as np,sys
sys.path.insert(0,'../../round1146/common')
import origins
def dataset(key):
 tag=key.split(':')[1]
 return read(tag),np.arange(8001)*(1. if tag=='rest' else np.sqrt(.75))
origins.dataset=dataset
origins.cover('mid13',1,500)
