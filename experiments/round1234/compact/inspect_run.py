from launch import *
print('h r launch min_current t_current min_launch t_min total_at_min current_at_min total_drift')
for case in cases():
 if not name(case).exists():continue
 data=np.load(name(case))
 q=data['q'][:1025]
 ref=data['ref'][:1025]
 E=ref[:,18]/ref[0,18];J=q[:,33];R=J*E
 k=np.argmin(R)
 print(case[0], case[2], *[round(z,14) for z in [J[0],min(J),q[J.argmin(),0],R[k],q[k,0],E[k],J[k],max(abs(ref[:,1]/ref[0,1]-1))]])
print('h r interior_min_launch t_min total_at_min current_at_min final_launch')
for case in cases():
 if not name(case).exists():continue
 data=np.load(name(case))
 q=data['q'][:1025];ref=data['ref'][:1025]
 E=ref[:,18]/ref[0,18];J=q[:,33];R=J*E
 k=384+np.argmin(R[384:673])
 print(case[0],case[2],*[round(z,10) for z in [R[k],q[k,0],E[k],J[k],R[-1]]])
