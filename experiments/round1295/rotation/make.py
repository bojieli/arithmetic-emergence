from pathlib import Path
s=Path('../../round1294/shape/shape.cu').read_text().replace('1200','4800').replace('double row[8]','double row[12]')
s=s.replace('   for(int j=0;j<25;j++){\n    double g=x[w+j]', '''   CK(cudaMemcpy(p.data(),z,2*w*sizeof(double),cudaMemcpyDeviceToHost));
   for(int j=0;j<25;j++){
    double rate=p[w+j]/(25*h);
    row[8]+=rate*r0[j];row[9]+=rate*i0[j];row[10]+=rate*r1[j];row[11]+=rate*i1[j];
    double g=x[w+j]''').replace('sizeof(double),8,stdout)!=8','sizeof(double),12,stdout)!=12')
assert 'row[11]' in s and '12,stdout' in s
Path('rotation.cu').write_text(s)
