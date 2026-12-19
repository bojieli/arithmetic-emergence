from run import *
def emit(out,*v):print(*('%.11g'%x for x in v),file=out)
def shifted(rows,j,a):return sum(cos(tau*m*a/5)*row[j]for m,row in zip(M,rows))
with open('limits.txt','w')as out:
 print('r b U F1sq F2sq smooth corrected_rest corrected_boost bare_rest bare_boost relative_boost_change copy1 copy2 incoherent',file=out)
 for r in (1,2):
  for b in range(5):
   for U in (0,.25):
    rows=cont(r,b,.4,0,U);beta=cont(r,b,.4,.8,U)
    x=(0.,)*4
    vals=[abs(ff(r,b,x,x,m))**2 for m in [1,2]]
    emit(out,r,b,U,*vals,rows[2][1],total(rows,1),total(beta,1),total(rows,0),total(beta,0),total(beta,1)/total(rows,1)-1,
    shifted(rows,1,1),shifted(rows,1,2),sum(shifted(rows,1,a)for a in range(5))/5)
with open('frames.txt','w')as out:
 print("n max_bare_limit_error max_corrected_limit_error max_filtered_limit_error max_shifted_after_filter max_smooth_error normalized_by_smooth")
 print('n r b U beta bare smooth corrected filtered shifted_filtered_only eps2_raw_hxx_m1 eps2_corrected_hxx_m1',file=out)
 for n in [8,32,128,512]:
  errors=[0.]*5
  for r in (1,2):
   for b in range(5):
    for U in [0,.25]:
     for v in [0,.6,.8]:
      rows=folded(r,b,1/n,.4,v,U);t=cont(r,b,.4,v,U)
      shifted_filter=sum(row[2]for m,row in zip(M,rows)if m)
      emit(out,n,r,b,U,v,total(rows,0),rows[2][1],total(rows,1),total(rows,2),shifted_filter,rows[3][3]/n**2,rows[3][4]/n**2)
      scale=t[2][1]
      vals=[abs(total(rows,j)-total(t,j))/scale for j in range(3)]+[abs(shifted_filter)/scale,abs(rows[2][1]/scale-1)]
      errors=list(map(max,errors,vals))
  print(n,*['%.8g'%x for x in errors])
with open('dilute.txt','w')as out:
 print('r b Q n relative_shifted_limit relative_shifted_n relative_filtered_alias_n relative_limit_over_Q2',file=out)
 for r in (1,2):
  for b in range(5):
   for Q in [.4,.1,.025,.00625]:
    t=cont(r,b,Q,0,0)
    R=total(t,1)/t[2][1]-1
    for n in [8,128]:
     rows=folded(r,b,1/n,Q,0,0)
     emit(out,r,b,Q,n,R,total(rows,1)/rows[2][1]-1,sum(row[2]for m,row in zip(M,rows)if m)/rows[2][2],R/Q**2)
