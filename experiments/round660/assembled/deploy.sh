sh send.sh cloudml 3 gaussian .05 1e-05 &
sh send.sh cloudml3 0 random .05 1e-05 4 gaussian .05 0.001 &
sh send.sh cloudml4 0 higher .05 1e-05 &
sh send.sh cloudml5 1 gaussian .05 0 &
wait
