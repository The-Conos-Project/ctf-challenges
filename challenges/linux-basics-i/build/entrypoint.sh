#!/bin/bash
set -euo pipefail

# Per-lab flag salt from Hackploy (dynamic_flags). Readable only by root and
# the setgid checker/ask binaries; the student account cannot read it.
if [[ -n "${HACKPLOY_FLAG_SALT:-}" ]]; then
  umask 027
  printf '%s\n' "$HACKPLOY_FLAG_SALT" >/etc/hackploy-lab/salt
  chown root:hpflag /etc/hackploy-lab/salt
  chmod 0440 /etc/hackploy-lab/salt
  umask 022
fi

# Per-lab password from Hackploy (the platform also sets it via docker exec).
if [[ -n "${CTF_USER:-}" && -n "${CTF_PASSWORD:-}" ]]; then
  printf '%s:%s\n' "$CTF_USER" "$CTF_PASSWORD" | chpasswd
fi

# Keep secrets out of sshd's environment (/proc/1/environ).
unset HACKPLOY_FLAG_SALT CTF_PASSWORD SSH_PASSWORD

# Start helper used by the process-clue station (keyword in argv).
if ! pgrep -f 'lb-helper proc_clue_35' >/dev/null 2>&1; then
  nohup /usr/local/bin/lb-helper proc_clue_35 >/dev/null 2>&1 &
fi
exec /usr/sbin/sshd -D
