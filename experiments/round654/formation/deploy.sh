sh send.sh cloudml 1 gaussian .05 1e-05 &
sh send.sh cloudml3 1 higher .05 1e-05 4 random .05 1e-05 6 random16 .05 1e-05 &
sh send.sh cloudml4 0 uniform .05 1e-05 2 rest .05 1e-05 &
wait
