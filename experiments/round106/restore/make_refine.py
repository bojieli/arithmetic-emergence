from pathlib import Path
s=Path('test.cu').read_text()
s=s.replace(' if(late!=delay)return;', ''' if(mode>=22)delay=unit(x,y,plate,phase+100)<eps;
 if(late!=delay)return;''')
s=s.replace(' if(mode==21)delta=eps;', ''' if(mode==21)delta=eps;
 if(mode>=22)delta=mode==24?.01*sqrt(3.)*(2*u-1):(u<.5?-.01:.01);''')
s=s.replace('if(max(0,max(-5-x', 'if(tick<25&&max(0,max(-5-x').replace('left=25-phase-t','left=t<=4?25:25-phase-t')
s=s.replace('NC=6*34+CHANNELS*HORIZON*3','NC=6*34+CHANNELS*HORIZON*6')
s=s[:s.index('__global__ void start')]+Path('refine.inc').read_text()+s[s.index('__global__ void power'):]
s=s.replace(' *capturebuf,*mat1,*mat2;',' *capturebuf,*mat1,*mat2,*mat3,*mat4;Datum *info;')
s=s.replace('for(auto d:{&mat1,&mat2})','OK(cudaMalloc(&info,LP*CHANNELS*sizeof(Datum)));\n for(auto d:{&mat1,&mat2,&mat3,&mat4})')
a=s.index('     start<<<')
b=s.index('     OK(cudaMemcpy(record',a)
s=s[:a]+'''     int blocks=(LP*CHANNELS+255)/256;
     setup<<<blocks,256>>>(capturebuf,mat1,info,times,sensor);
     for(int iter=0;iter<18;iter++){
       separate<<<blocks,256>>>(mat1,mat2,info);
       power<<<blocks,256>>>(mat2,mat3);
       combine<<<blocks,256>>>(mat1,mat3,mat2,info);
       power<<<blocks,256>>>(mat2,mat4);
       iterate<<<blocks,256>>>(mat1,mat4,info);
     }
     finish<<<blocks,256>>>(mat1,mat2,mat3,info);
     for(int k=0;k<HORIZON;k++){
        moments<<<1,32>>>(mat1,sensor,k);
        moments<<<1,32>>>(mat2,sensor+3*CHANNELS*HORIZON,k);
        if(k+1<HORIZON){
          power<<<blocks,256>>>(mat1,mat3);swap(mat1,mat3);
          power<<<blocks,256>>>(mat2,mat4);swap(mat2,mat4);
        }
     }
'''+s[b:]
Path('refined.cu').write_text(s)
s=Path('gpu.py').read_text().replace('from plan import *','from rplan import *').replace("prefix=f'{n}_","prefix=f'r{n}_").replace('keys[n]','seeds[center]').replace("'test.cu'","'refined.cu'").replace('settings[i]','modes[i]').replace('36*438*8','36*672*8').replace('protocol.sha256','refine.sha256').replace('for (n,c,p),ids in trials.items():','for (n,c),ids in config.items():').replace('run(n,c,p,ids)','run(n,c,24,ids)')
Path('rgpu.py').write_text(s)
