from pathlib import Path
import sys
r=sys.argv[1]
s=Path('sym'+r+'.cu').read_text()
def edit(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b)
edit('int first,int bc){','int first,int bc,T coupling){')
edit('dt,k==0,bc)','dt,k==0,bc,coupling)')
edit('int limit=argc','T coupling=atof(argv[15]);int limit=argc')
edit(' T shift=1;',''' T S=0;
 #pragma unroll
 for(int j=0;j<5;j++)S+=q[i+(j-z)*N]*T(.2);
 T S2=S*S;
 T correction=coupling*S2*S2*S;
 f+=correction;
 T shift=1;''')
edit('pavg*pavg+g*lambda+G.b);','pavg*pavg+g*lambda+G.b)+correction*S/T(6);')
Path('power.cu').write_text(s)
