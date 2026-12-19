ssh cloudml 'OPENBLAS_NUM_THREADS=1 python3 -' <check.py >results.txt
ssh cloudml 'OPENBLAS_NUM_THREADS=1 python3 -' <response.py >response.txt
