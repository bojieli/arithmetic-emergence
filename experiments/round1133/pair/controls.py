from pair import *
dirs.update({1134:'native',1131:'matched',1130:'mixture'})
r=phase(1123,'rest',1)
for i,n in [(1134,'native5'),(1131,'matched5'),(1126,'axial5')]:
 print(n)
 score(age(r,phase(i,n,1))-np.arange(8001)*np.sqrt(.75),.5)
a=traces(1123,1);b=traces(1130,1)
print('mixture vs Gaussian')
compare(a,b)
