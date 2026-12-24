#!/bin/bash
set -euo pipefail
# Per-lab flag salt from Hackploy: readable by root and the setgid tools only.
if [[ -n "${HACKPLOY_FLAG_SALT:-}" ]]; then
  umask 027
  printf '%s\n' "$HACKPLOY_FLAG_SALT" >/etc/hackploy-lab/salt
  chown root:hpflag /etc/hackploy-lab/salt
  chmod 0440 /etc/hackploy-lab/salt
  umask 022
fi
if [[ -n "${CTF_USER:-}" && -n "${CTF_PASSWORD:-}" ]]; then
  printf '%s:%s\n' "$CTF_USER" "$CTF_PASSWORD" | chpasswd
fi
unset HACKPLOY_FLAG_SALT CTF_PASSWORD SSH_PASSWORD
# Station services and helpers (processes, cron, live logs).
for f in /opt/lab/boot.d/*.sh; do
  [[ -f "$f" ]] && bash "$f" >/dev/null 2>&1 || true
done
exec /usr/sbin/sshd -D
