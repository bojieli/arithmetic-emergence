from pathlib import Path
print(Path('probe.cu').read_text().split('int main(int argc,char**argv){')[0])
print(Path('validate.frag').read_text())
