from pathlib import Path
s=Path('template.cu').read_text().replace('16777216.','SCALE')
s=s.replace('fold(100+', 'fold(CENTER+').replace('for(int center:{100})','for(int center:{CENTER})')
s=s.replace('int main(',Path('observe.inc').read_text()+'\nint main(')
s=s.replace('double norm=0,shell=0;', '''double norm=0,shell=0;
 Stamp *capturebuf,*mat1,*mat2;int *times;double* sensor;
 OK(cudaMalloc(&capturebuf,34*LP*sizeof(Stamp)));
 for(auto d:{&mat1,&mat2})OK(cudaMalloc(d,CHANNELS*LP*sizeof(Stamp)));
 OK(cudaMalloc(&times,8));OK(cudaMalloc(&sensor,NC*8));vector<double>record(NC);''')
for i in ['j','(8+phase)']:
 p='history<<<4,128>>>(Q,out+502*'+i+');'
 s=s.replace(p,p+'capture<<<(LP+255)/256,256>>>(Q,capturebuf+LP*'+i+',true);')
s=s.replace('observe<<<4,128>>>(q,out+502*(t+8+phase));','observe<<<4,128>>>(q,out+502*(t+8+phase));capture<<<(LP+255)/256,256>>>(q,capturebuf+LP*(t+8+phase),false);')
j=s.index('     OK(cudaMemcpy(data.data()')
k=s.index('    fflush(stdout)',j)
s=s[:j]+'''     trigger<<<1,1>>>(out,sensor,times);
     start<<<(LP+255)/256,256>>>(capturebuf,mat1,times);
     for(int k=0;k<HORIZON;k++){
        moments<<<1,32>>>(mat1,sensor,k);
        if(k+1<HORIZON){power<<<(LP*CHANNELS+255)/256,256>>>(mat1,mat2);swap(mat1,mat2);}
     }
     OK(cudaMemcpy(record.data(),sensor,NC*8,cudaMemcpyDeviceToHost));
     int flag;OK(cudaMemcpy(&flag,bad,4,cudaMemcpyDeviceToHost));
     if(flag){fprintf(stderr,"guard %d phase %d a %d b %d\\n",mode,phase,ia,ib);exit(9);}
     fwrite(record.data(),8,NC,stdout);
    }
'''+s[k:]
Path('test.cu').write_text(s)
