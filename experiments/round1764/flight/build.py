from pathlib import Path
b=Path('../../round1762/walk')
s=(b/'coupling.cu').read_text().replace('1.01*T+43*s','1.01*T+320')
s=s.replace('5*L)','10*L)').replace('128,5)','128,10)').replace('5*blocks','10*blocks').replace('blocks,5)','blocks,10)').replace('n-1,5)','n-1,10)')
s=s.replace('for(int c=0;c<5;c++){','''double u=(r-192.)/96.,w=max(0.,1.-u*u);
   for(int c=0;c<10;c++){
    double sign=c<5?1.:-1.;''').replace('=base;','=base+sign*.02*pow(w,6);').replace('=speed;','=speed+sign*.02*sqrt(B)*12*u*pow(w,5)/96.;')
s=s.replace('coeff[b*L+i*125+j]=b?', 'coeff[(b+5)*L+i*125+j]=coeff[b*L+i*125+j]=b?')
s=s.replace('for(int b=0;b<5;b++){\n    int offset','for(int b=0;b<10;b++){\n    int offset')
s=s.replace('row[388]','row[763]').replace('if(fwrite(row,sizeof(double),388,stdout)!=388)', '''for(int radius:{512,1024,1536}){
     CK(cudaMemcpy(row+m,a+offset+125*lround(radius/h),125*sizeof(double),cudaMemcpyDeviceToHost));
     m+=125;
    }
    if(m!=763 || fwrite(row,sizeof(double),763,stdout)!=763)''')
Path('coupling.cu').write_text(s)
s=(b/'analyze.py').read_text().replace('(9601,5,388)','(9601,10,763)').replace('enumerate([0,1,2,3,4])','enumerate(range(10))').replace('  u=a[:,i]','  u=a[:,i,:388]')
s=s.replace(' return dict(sha256=',''' probes=a[:,:,388:].reshape(len(a),10,3,125)
 diff=(probes[:,:5]-probes[:,5:])*.5
 flight=[measure(diff[:,i]) for i in range(5)]
 return dict(flight=flight,sha256=''')
s=s.replace('def run(name):',Path('flight.py').read_text()+'\ndef run(name):')
Path('analyze.py').write_text(s)
