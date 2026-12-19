set -eu
ssh cloudml3 'mkdir -p /public-tools/r482'
tar -cf - hill.py refine.py -C ../../round466/native fine_0.394591845_4.npz fine_0.407_4.npz fine_0.4089_4.npz fine_0.412_4.npz fine_0.414_4.npz strong_0.3882_4.npz | ssh cloudml3 'cd /public-tools/r482; tar -xf -; nohup env OPENBLAS_NUM_THREADS=1 python3 refine.py >refine.txt 2>&1 </dev/null & echo $!'
