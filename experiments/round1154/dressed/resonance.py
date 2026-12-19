from run import *
for eta in [.61803398875,.55,.52,.51,.505,.501,.5001,.5]:
 u=((3+np.sqrt(5))/2-eta**2)/np.sqrt(5)
 print('ratio',eta,'weight',u)
 for sign in [1,-1]:
  print(*run((u,70,8,1,sign,.05)))
