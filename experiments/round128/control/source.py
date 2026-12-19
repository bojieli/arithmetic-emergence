from math import sqrt
with open('source.txt','w') as out:
 print('N width beta Gamma scalar_at_equal_rest_coordinate full_at_equal_rest_coordinate full_total_ratio analytic_dilute_limit',file=out)
 with open('../../round126/dynamic/profiles.txt') as f:
  for _ in range(2):
   N,n,mu,K,E=map(float,next(f).split());n=int(n)
   for j in range(n):next(f)
   for L in (1,4,16,64):
    grad=K/(L*L);omega=1+mu/(2*L*L)
    for beta in (0,.5,.68,.9):
     G=1/sqrt(1-beta*beta)
     ratio=1+(G*G-1)*(grad/3+omega*omega)/(1+grad)
     print(N,L,beta,G,1.,ratio,ratio/G,G,file=out)
