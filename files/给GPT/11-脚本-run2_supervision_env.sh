#!/bin/bash
# G3 read-only verification step 2/4: systemd/cgroup/docker baseline + supervision scripts env check (no docker engine start; no reliese ops)
set -u
EV="/mnt/d/desk-top/NVIDIA DGX Spark黑客松/ic27-tmp/g3-readonly-verify-20261231"
OUT="$EV/03-system-supervision-env.txt"
{
  echo "== G3 read-only verify: environment + supervision scripts =="
  date -Iseconds
  echo "== identity / platform =="
  id
  uname -a
  uname -m
  head -4 /etc/os-release
  echo "== systemd / cgroup =="
  cat /proc/1/comm
  systemctl --version | head -1
  stat -fc %T /sys/fs/cgroup
  ls -ld /sys/fs/cgroup/system.slice 2>&1
  echo "leftover g1e/g2/g3 scope units:"
  systemctl list-units 'g1e-*' 'g2-*' 'g3-*' --no-legend 2>&1 | head -10 || true
  ls /sys/fs/cgroup/system.slice | grep -E '^(g1e|g2|g3)-' || echo "(none)"
  echo "== docker baseline (must stay stopped+masked) =="
  docker --version 2>&1
  systemctl is-enabled docker.service docker.socket containerd.service 2>&1
  systemctl is-active docker.service docker.socket containerd.service 2>&1
  ps -eo pid,comm,args | grep -Ei 'dockerd|containerd' | grep -v grep || echo "no dockerd/containerd processes"
  echo "== supervision script sha256 (WSL /root/g1) =="
  ls -la /root/g1/g1e_*.py /root/g1/g1c_* 2>&1
  sha256sum /root/g1/g1e_watchdog.py /root/g1/g1e_s1.py /root/g1/g1e_s2.py /root/g1/g1e_harness.py /root/g1/g1c_apply_isolation.sh /root/g1/g1c_allowlist_proxy.py 2>&1
  echo "== G2-accepted isolation/proxy scripts (/root/g2) =="
  ls -la /root/g2/g1c_apply_isolation.sh /root/g2/g1c_allowlist_proxy.py
  sha256sum /root/g2/g1c_apply_isolation.sh /root/g2/g1c_allowlist_proxy.py
  echo "== budget monitor in WSL? =="
  ls /root/g1/g1e_budget_monitor.py 2>&1 || echo "NOT in WSL (Windows-hosted script only: workspace ic27-tmp/g1-20261230/scripts/g1e_budget_monitor.py)"
  echo "== CLI help (argparse usage only; no monitors started) =="
  python3 /root/g1/g1e_watchdog.py --help
  echo ---
  python3 /root/g1/g1e_s1.py --help
  echo ---
  python3 /root/g1/g1e_s2.py --help
  echo "== py version =="
  python3 --version
} > "$OUT" 2>&1
cat "$OUT"
