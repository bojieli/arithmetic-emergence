from pathlib import Path
src=Path('drive.cu').read_text().split('int main(')[0]
src=src.replace('double *work){','double *work,unsigned long long *peak){').replace(' double w=0;',' double w=0,mx=0;').replace('p[j]=y;','p[j]=y;mx=fabs(y);').replace(' if(work && blockIdx.x<2){',''' for(int l=16;l>0;l/=2)mx=fmax(mx,__shfl_down_sync(0xffffffff,mx,l));
 if(!(threadIdx.x%32)&&mx>0.03)atomicMax(peak,(unsigned long long)__double_as_longlong(mx));
 if(work && blockIdx.x<2){''')
src=src.replace('701','1201').replace('1400','2400').replace('700','1200')
src=src.replace('   double e0=', '''   unsigned long long *peak;CK(cudaMalloc(&peak,8));CK(cudaMemset(peak,0,8));
   double e0=''')
src=src.replace('        if(t==0)e0=E();if(t==200)e1=E();if(t==400)e2=E();if(t==500)e3=E();if(t==1200)e4=E();','''        if(!(t%200)){
             double e=E(),mx;CK(cudaMemcpy(&mx,peak,8,cudaMemcpyDeviceToHost));
             printf("ENERGY %d %d %d %.17g %.17g\\n",side,freq,t,e,fmax(.03,mx));if(t==400)e2=e;
        }''').replace('t>=400?0.:','').replace('work+2*t:nullptr);','work+2*t:nullptr,peak);').replace('   if(!store)return E();','   CK(cudaFree(peak));if(!store)return E();')
vals=[line.split() for line in Path('base.txt').read_text().splitlines() if line.startswith('CASE 0 ')]
src+='int main(){int n;CK(cudaGetDeviceCount(&n));if(n!=1)return 1;\n'
for size in (200,280):
    src+='{Model model('+str(size)+',.8);\n'
    for x in vals:
        if size==200 or x[3] in ('22','28'):src+=' model.run('+x[3]+',0,'+x[5]+',0.,8,.8,.01);\n'
    src+='}\n'
print(src+'}')
