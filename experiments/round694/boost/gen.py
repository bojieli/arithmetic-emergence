from pathlib import Path
s=Path('../../round686/charge/radial.cpp').read_text()
s=s[:s.index(' int every=')] + ''' int k=lround(212/h)+1;
 vector<double> output(k*C);
''' + s[s.index(' for(int it='):]
s=s[:s.index('    bool read=')]+'''    double t=it*dt;
    for(double center:{100.,500.,1500.,3000.,30000.,40000.})if(abs(t-center)<=10.){
        for(int c=0;c<C;c++)copy_n(a.data()+c*n,k,output.data()+c*k);
        if(fwrite(output.data(),8,output.size(),stdout)!=output.size())return 2;
    }
''' + s[s.index('    for(int c=0;c<C;c++){\n       const double'):]
s=s[:s.index('          if(read&&')]+s[s.index('          y[i]=it?'):]
s=s[:s.index('    if(read){')]+s[s.index('    a.swap(b);'):]
Path('core.cpp').write_text(s)
