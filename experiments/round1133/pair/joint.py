from space import *
dirs.update({1135:'confirm',1140:'wide',1155:'joint',1150:'wide',1152:'axial'})
r=traces(1123,1);s=traces(1128,2)
a=traces(1137,1);b=traces(1138,2)
u=np.array([phase(1135,n,1) for n in ['static','axial']])
v=traces(1140,2)
def contrast(x,y):return age(*y)-age(*x)
X=a+u-r;Y=b+v-s
print('phase forecast')
P=compare(X,Y)
Q=contrast(a,b)+contrast(u,v)-contrast(r,s)
print('age forecast');score(Q)
print('spread');score(P-Q)
if __name__=='__main__':
 np.savez('forecast_joint.npz',P=P,Q=Q,X=X,Y=Y)
