from pair import *
dirs.update({1135:'confirm',1136:'convergence',1139:'fast',1140:'wide',1132:'speed'})
for v in (.3,.5):
 A=np.array([phase(1135,'static',1),phase(1135,'axial',1) if v==.3 else phase(1139,'axial5',1)])
 a=np.array([phase(1123,'rest',1),phase(1123,'axial',1) if v==.3 else phase(1126,'axial5',1)])
 for i,k,m in [(1136,1124,'fast'),(1140,1128,'wide')]:
  b=np.array([phase(k,'rest',2),phase(k,'axial',2) if v==.3 else phase(1132,'scaled' if k==1124 else 'wide',2)])
  B=np.array([phase(i,'rest',2),phase(i,'axial' if v==.3 else m,2)])
  print(v,k,'fine')
  x=compare(A,B,v)
  print('change')
  score(x-(age(*b)-age(*a)),v)
  print('temporal extrapolation')
  compare((4*A-a)/3,(4*B-b)/3,v)
