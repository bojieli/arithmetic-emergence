from pair import *
dirs.update({1135:'confirm',1136:'convergence'})
a=traces(1114,1);b=np.array([phase(1124,n,2) for n in ['coarserest','coarse']])
A=traces(1123,1);B=traces(1124,2)
print('forecast')
pred=compare((5*A-a)/4,(5*B-b)/4)
for i in [1135,1136]:
 if not (Path('../../round'+str(i))/dirs[i]/'compact/axial-modes.npz').exists():print('pending',i);quit()
U=np.array([phase(1135,n,1) for n in ['static','axial']]);V=traces(1136,2)
print('observed')
obs=compare(U,V)
print('prediction error');score(obs-pred)
print('extrapolation');y=compare((4*U-A)/3,(4*V-B)/3)
print('extrapolation change');score(y-(age(*((4*B-b)/3))-age(*((4*A-a)/3))))
