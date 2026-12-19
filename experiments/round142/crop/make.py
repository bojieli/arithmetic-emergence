from pathlib import Path
s=Path('../../round141/modal/modes.cpp').read_text().replace('int main(){','int main(int argc,char**argv){')
s=s.replace('  for(int n=0;n<=250*d;n++){','''  int rad=atoi(argv[1]),passes=atoi(argv[2]),half=atoi(argv[3]);
  if(rad>=0){
   FILE *f=fopen(argv[4],"rb");if(!f)return 6;
   R mask(W),t(W);
   for(int w=0;w<W;w++)mask[w]=abs(w-W/2-45)<=rad*40-passes*half?1:0;
   for(int pass=0;pass<passes;pass++){
    for(int w=0;w<W;w++){
     double z=0;
     for(int l=-half;l<=half;l++)z+=mask[(w+l+W)%W];
     t[w]=z/(1+2*half);
    }
    mask.swap(t);
   }
   for(auto p:{&u,&past})for(int i=0;i<V;i++){
    Z z;
    if(fread(&z,sizeof(Z),1,f)!=1)return 5;
    (*p)[i]={0,0,mask[i/25]*z};
   }
   fclose(f);
  }
  for(int n=rad<0?0:170*d;n<=250*d;n++){
   if(rad<0&&n==170*d){
    FILE *f=fopen(argv[4],"wb");if(!f)return 4;
    for(auto p:{&u,&past})for(auto &z:*p)if(fwrite(&z.r,sizeof(Z),1,f)!=1)return 7;
    fclose(f);
    return 0;
   }''').replace('if(n%(d/2)==0)','if(rad>=0&&n%(d/2)==0)')
assert 'fread' in s
Path('crop.cpp').write_text(s)
