from pathlib import Path
x=Path('original.cu').read_text()
x=x[:x.index('template<bool sample>')]+x[x.index('__global__ void collapse'):x.index('int main()')]
Path('packet.cu').write_text(x+Path('coupling.inc').read_text()+Path('driver.inc').read_text())
