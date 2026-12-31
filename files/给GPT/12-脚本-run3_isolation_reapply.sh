#!/bin/bash
set -u
EV="/mnt/d/desk-top/NVIDIA DGX Spark黑客松/ic27-tmp/g3-readonly-verify-20261231"
OUT="$EV/00-isolation-reapply.txt"
{
  echo "== isolation re-apply (G1 protocol) =="
  date -Iseconds
  sha256sum /root/g2/g1c_apply_isolation.sh /root/g2/g1c_allowlist_proxy.py
  bash /root/g2/g1c_apply_isolation.sh
  echo "rc=$?"
  echo "-- ip rule show --"; ip rule show
  echo "-- ip route show --"; ip route show
  echo "-- ip route show table 100 --"; ip route show table 100
  echo "-- ip -6 route show --"; ip -6 route show
  echo "-- rp_filter all/eth0 --"; cat /proc/sys/net/ipv4/conf/all/rp_filter /proc/sys/net/ipv4/conf/eth0/rp_filter
} > "$OUT" 2>&1
ls -la "$OUT"
head -5 "$OUT"
