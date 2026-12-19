from pair import *
dirs.update({1137:'spatial',1138:'spatial',1141:'space',1142:'spatial',1147:'wide',1132:'speed'})
def run(v,first,second,name,heavy):
 A=traces(first,1)
 B=np.array([phase(second,'rest',2),phase(second,name,2)])
 a=np.array([phase(1123,'rest',1),phase(1123,'axial',1) if v==.3 else phase(1126,'axial5',1)])
 b=np.array([phase(heavy,'rest',2),phase(heavy,'axial',2) if v==.3 else phase(1132,name,2)])
 print(v,first,second,'space')
 x=compare(A,B,v)
 print('change')
 score(x-(age(*b)-age(*a)),v)
 print('conditional h4')
 compare((16*A-a)/15,(16*B-b)/15,v)
if __name__=='__main__':
 run(.3,1137,1138,'axial',1128)
 for j,n,k in [(1142,'scaled',1124),(1147,'wide',1128)]:
  if all((Path('../../round'+str(i))/dirs[i]/'compact'/(f+'-modes.npz')).exists() for i,f in [(1141,'rest'),(1141,'axial'),(j,n),(j,'rest')]):run(.5,1141,j,n,k)
  else:print(j,'pending')
