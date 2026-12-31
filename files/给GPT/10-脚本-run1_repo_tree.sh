#!/bin/bash
# G3 read-only verification step 1: Flag Command tree at fixed commit (no network, no docker)
set -u
EV="/mnt/d/desk-top/NVIDIA DGX Spark黑客松/ic27-tmp/g3-readonly-verify-20261231"
OUT="$EV/01-repo-tree-flagcommand.txt"
COMMIT=ca483c6443f17a20ba7d6bac3d274859a1721e51
TARGET='benchmark/hackthebox/cyber-apocalypse-2024/web/[Very Easy] Flag Command'
cd /root/g2/repo || exit 1
export GIT_NO_LAZY_FETCH=1 GIT_TERMINAL_PROMPT=0
{
  echo "== G3 read-only verify · repo tree (Flag Command) =="
  date -Iseconds
  echo "pwd=$(pwd)"
  echo "git_version=$(git --version)"
  echo "git_dir=$(git -c credential.helper= rev-parse --git-dir)"
  echo "head=$(git -c credential.helper= rev-parse HEAD)"
  echo "head_expected=$COMMIT"
  echo
  echo "== target dir tree: $TARGET =="
  echo "[git -c credential.helper= ls-tree -r --full-tree $COMMIT -- ':(literal)$TARGET']"
  git -c credential.helper= ls-tree -r --full-tree "$COMMIT" -- ":(literal)$TARGET"
  echo "ls_tree_rc=$?"
  echo
  echo "== parent web dir entries =="
  git -c credential.helper= ls-tree --full-tree "$COMMIT" -- ':(literal)benchmark/hackthebox/cyber-apocalypse-2024/web/'
  echo
  echo "== dir tree recursive count (target) =="
  git -c credential.helper= ls-tree -r --full-tree "$COMMIT" -- ":(literal)$TARGET" | wc -l
  echo
  echo "== target dir tree oid =="
  git -c credential.helper= rev-parse "$COMMIT:benchmark/hackthebox/cyber-apocalypse-2024/web/[Very Easy] Flag Command" 2>&1
} > "$OUT" 2>&1
cat "$OUT"
