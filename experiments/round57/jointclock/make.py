from pathlib import Path
s=Path('source.cu').read_text()
s=s[:s.index('struct Reading')]+Path('extra.inc').read_text()+'\n'+s[s.index('int main('):]
s=s[:s.index(' for(int t=-300;t<=T;t++){')]+Path('body.inc').read_text()
s=s.replace('extended=atoi(argv[2])','extended=1').replace('frames=T/60+1','frames=(T+300)/2+1').replace('v=.35','v=atof(argv[2])').replace('Reading*out;','').replace('CHECK(cudaMalloc(&out,sizeof(Reading)*frames));','')
Path('clock.cu').write_text(s)
