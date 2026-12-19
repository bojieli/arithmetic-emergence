from pathlib import Path
import base64,csv,json,statistics
import numpy as np
def predict(a):
 odd=a[:,1]-a[:,0]
 even=2*(a[:,1]+a[:,0])
 return np.stack([even+odd,even-odd],axis=1)
def peak(y):return float(np.max(abs(y)))
