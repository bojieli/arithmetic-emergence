from pathlib import Path
import sys
a=Path('../echo/run.cpp').read_text()
b=Path('../echo/check.hpp').read_text()
a=a.replace('int main()',b+'\nint main()').replace('int o=0,t=id(1,1);','int o=0,t=id(1,1);')
a=a.split(' // R at tick')[0]+''' if(m<=9 && (q==1||q==m))full(edges,m,n,q,N,truth,t,den,g);
 }
 }
}'''
a=a.replace('for(int b:{1,2,3})','for(int b:a)').replace('x[0]=.1;x[b]=-.1;', '''for(int i:a){x[m*N+i]=.1*((i==0)-1./m);x[m+i]=-.1*((i==b)-1./m);}''').replace('time<2','time<1')
Path(sys.argv[1]).write_text(a)
