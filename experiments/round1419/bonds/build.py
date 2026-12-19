from pathlib import Path
s=Path('../../round1360/corrector/coupling.cu').read_text()
a=s[:s.index('#define CK')].replace('#include <cuda_runtime.h>','#define __device__\n#define __constant__')
a+=s[s.index('__host__'):s.index('__global__ void kick')].replace('__host__','')
a+=s[s.index('int main'):s.index(' double *a,*v;')].replace('for(int c=1;c<5;c++)','if(atoi(argv[7]))for(int c=1;c<5;c++)')
a+='for(int b=0;b<5;b++){int offset=b*L,end=n;double kin=0,grad=0,graph=0,meanK=0,meanG=0;\n'
a+=s[s.index('    double E=0,Q=0'):s.index('     double w=clamp((24-r)')]
a+=r'''
 kin+=K;grad+=J;graph+=U;meanK+=K+U-H;meanG+=J-G;
 }
 printf("%s %s %s %d",argv[2],argv[6],argv[7],b);
 for(double d:{kin,grad,graph,meanK,meanG})printf(" %.17g",d*h/125);
 puts("");
 }
}
'''
Path('terms.cpp').write_text(a)
