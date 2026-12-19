set -eu
sed 's/(r-90\.)/(r-50.)/g' reunite.cu >narrow.cu
sed -e "s|'./reunite'|'./narrow'|g" -e 's/50 if style=="cal" else 90/50/g' -e "s/style==\"local\"/style==\"loc50\"/g" -e "s/(1,.05,900),(1,.025,900),(.75,.025,900)/(1,.05,900)/" -e "s/\[(0,0,'rest')\]+//" -e "s/\[.02,.04,-.02\]/[.02]/" -e "s/'local','lab'/'loc50','lab50'/" run.py >narrow.py
tar -cf - narrow.cu narrow.py |mier-connect ssh cloudml 'set -e; cd /public-tools/r508; tar -xf -; export TMPDIR=$PWD; /usr/local/cuda/bin/nvcc -O3 -arch=native narrow.cu -o narrow; for gpu in 2 3; do w=0.407; if [ "$gpu" = 2 ];then w=0.394591845;fi; nohup env TMPDIR=$PWD CUDA_VISIBLE_DEVICES=$gpu OPENBLAS_NUM_THREADS=1 python3 narrow.py $w >rn$gpu.log 2>&1 </dev/null & echo $!;done'
