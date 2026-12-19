import sys
sys.path.insert(0,'../../round678/rotation')
from paired import *
data=evaluate(Path('.'),'orbit',range(1,5))
if data is not None:
    summary('R681',data)
    prior=evaluate(Path('../../round678/rotation'),'pair',[5,6])
    if prior is not None:summary('Supplementary R681 + R678 pairs 5 and 6',np.concatenate([data,prior]))
