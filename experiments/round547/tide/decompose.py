import numpy as np
def score(name):
    return np.array([np.load(f'{name}_{i}.npz')['net'] for i in range(5)])
p=score('../../round540/tide/wide_140')
m=score('../../round544/tide/amp_-1.0_140')
z=score('../../round544/tide/amp_0.0_140')
opp=score('opposite')
for key,y in [('opposite',opp),('quadratic even',(p+m)*.5-z),('quadratic odd',opp-z),('coherent cross',(p+m)*.25-opp*.5),('independent power',(p+m)*.25+opp*.5-z)]:
    print(key,'mean',y.mean(0),'sd',y.std(0),'R88',y[:,1])
