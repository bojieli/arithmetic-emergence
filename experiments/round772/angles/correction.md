# R772 linear control header correction

Before the queued control began, inspection showed that the initializer wrote a zero linear flag for all jobs. The CPU pilot tested only the nonlinear source. Updated the fourth integer of the header to 1 only for the linear control and verified this on cloudml2 while the worker was waiting. The original initializer is retained there as init.py.before_header. The cloudml5 run uses only nonlinear controls, so its original header is correct. No scoring or prediction changed. See [test](header_test.py) and updated checksum (`corrected.sha256`).
