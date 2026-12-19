from pair import *
dirs[1132]='speed'
a=phase(1126,'axial5',1)
for n,k in [('scaled',1124),('wide',1128)]:
 print(n)
 compare([phase(1123,'rest',1),a],[phase(k,'rest',2),phase(1132,n,2)],.5)
