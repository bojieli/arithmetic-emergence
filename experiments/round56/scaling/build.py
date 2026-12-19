from pathlib import Path
src=Path('base.cu').read_text().split('int main(')[0]
src=src.replace('void observe(',Path('kernels.frag').read_text()+'\nvoid observe(').replace('    if((600<t','''    if(t==400 || t==600 || t==800 || t==1000 || t==1200)printf("ENERGY %d %.17g\\n",t/5,m.E());
    if(t==600||t==1000)sensors.begin();
    if((600<=t&&t<800)||(1000<=t&&t<1200)){
       sensors.sample(m.u);flux<<<dim3(161,8),B>>>(m.u,m.p,m.meas+(t%200)*8*162);
    }
    if(t==800||t==1200)sensors.output(t/5,m.meas);
    if((600<t''').replace(' int n=0;\n for(int t=0;t<=1200;', ' Batch sensors;int n=0;\n for(int t=0;t<=1200;')
src=src.replace('auto e=[&](double a){return run(freq,ph,a,0.,-1,0.,target);};','auto e=[&](double a){double energy=run(freq,ph,a,0.,-1,0.,target);printf("CAL %.17g %.17g\\n",a,energy);return energy;};')
print(src+'''
int main(){
 int count;CK(cudaGetDeviceCount(&count));if(count!=1)return 2;
 profile();
 for(double width:{.8,.45,1.2}){
  Model cal(80,width),mainbox(200,width);
  for(double target:{.0001,.001,.01,.1}){
    printf("START %.9g %.9g 200\\n",width,target);
    double a=cal.calibrate(28,0,target);
    observe(mainbox,28,a,0.);
    if(width==.8&&(target==.0001||target==.1)){
       Model large(280,width);printf("START %.9g %.9g 280\\n",width,target);observe(large,28,a,0.);
    }
  }
 }
}
''')
