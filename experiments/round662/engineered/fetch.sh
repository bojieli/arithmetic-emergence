set -e
for host in cloudml2 cloudml3 cloudml4;do scp -O "$host:/public-tools/r662/*_.0*.txt" .;done
