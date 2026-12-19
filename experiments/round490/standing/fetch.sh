set -eu
tar cf - score.py analysis.py channel.py frequency.py compact.py |ssh cloudml3 'cd /public-tools/r490; tar xf -; export OPENBLAS_NUM_THREADS=1; python3 score.py >scores.txt; python3 score.py quick >summary.txt; python3 analysis.py >analysis.txt; python3 channel.py >channel.txt; python3 frequency.py >frequency.txt; python3 compact.py'
ssh cloudml3 'cd /public-tools/r490; tar czf - data/*.npz *.log scores.txt summary.txt channel.txt frequency.txt analysis.txt' |tar xzf -
