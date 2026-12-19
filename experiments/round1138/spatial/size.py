n=9601*24001
trace=8001*961*10
print('n',n,'largest offset',5*n-1,'blocks',(n+255)//256)
print('allocation',8*(11*n+trace),'host',8*n,'file',8*(1+81*321*1441+trace))
assert 5*n<2**31 and 8*(11*n+trace)<23000000000
