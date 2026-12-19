from pathlib import Path
s=Path('parent.cu').read_text()
s=s.replace('constexpr size_t dataLen=3ull*plane*(readlen+1);','constexpr size_t dataLen=3ull*plane*6,hostLen=3ull*plane*(readlen+1);')
s=s.replace('size_t(48ULL*V)','size_t(48ULL*V+8ULL*hostLen)')
s=s.replace('if(!host)return 8;','double *storage=(double*)malloc(8ULL*hostLen);if(!host||!storage)return 8;')
s=s.replace('double*now=history+3ull*t*plane;', '''double*now=history+3ull*(t%3)*plane;
   double*saved=storage+3ull*t*plane;
   if(sign<0)OK(cudaMemcpy(now,saved,24ULL*plane,cudaMemcpyHostToDevice));''')
s=s.replace('double ep=t%4','''if(sign>0)OK(cudaMemcpy(saved,now,24ULL*plane,cudaMemcpyDeviceToHost));
   else OK(cudaMemcpy(now+9ull*plane,now,24ULL*plane,cudaMemcpyDeviceToDevice));
   double ep=t%4''')
s=s.replace('now-2*plane','history+3ull*((t-2)%3)*plane+4ull*plane')
s=s.replace('free(host);','free(storage);free(host);')
Path('model.cu').write_text(s)
