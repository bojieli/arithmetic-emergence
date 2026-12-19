for host in cloudml cloudml2 cloudml3 cloudml4 cloudml5; do
 (mier-connect ssh "$host" -- 'hostname; nvidia-smi --query-gpu=index,utilization.gpu,memory.used --format=csv,noheader; for p in $(nvidia-smi --query-compute-apps=pid --format=csv,noheader |sort -un); do echo "$p $(readlink /proc/$p/cwd) $(tr "\0" " " </proc/$p/environ |grep -o "CUDA_VISIBLE_DEVICES=[^ ]*") $(ps -p $p -o etime=,args=|cut -c1-170)"; done' > /tmp/audit-$host) &
done;wait
for host in cloudml cloudml2 cloudml3 cloudml4 cloudml5;do echo $host;cat /tmp/audit-$host;done
