#!/usr/bin/env python3
"""Play a built pack end to end in Docker.

    python3 challenges/_lib/test_pack.py <pack> [--keep]

Builds the image from challenges/<pack>/build, starts a lab with a test salt
and, for every station, runs its `solve` (bash, as the student, inside the
station directory). Quiz stations are solved from their answers. A station
passes when the output contains the per-lab flag the platform would accept
(CN{inner_<hmac8>}, same as hpflag.h / flagsec.go). Also checks that the
student cannot read the salt, the tools or the hidden check scripts.
"""
from __future__ import annotations

import hashlib
import hmac
import subprocess
import sys
import time

sys.path.insert(0, __import__("os").path.dirname(__file__))
import build_pack as bp  # noqa: E402

SALT = "test-salt-0123456789abcdef"


def dyn(base: str) -> str:
    mac = hmac.new(SALT.encode(), base.encode(), hashlib.sha256).hexdigest()[:8]
    return base[:-1] + "_" + mac + "}"


def sh(*args: str, input: str | None = None, check: bool = False) -> subprocess.CompletedProcess:
    return subprocess.run(args, input=input, capture_output=True, text=True, check=check)


def main() -> int:
    name = sys.argv[1]
    keep = "--keep" in sys.argv
    pack, stations = bp.load(name)
    image = f"hackploy-{name}:test"
    bdir = bp.ROOT / name / "build"
    print(f"building {image} ...", flush=True)
    r = sh("docker", "build", "-q", "-t", image, str(bdir))
    if r.returncode != 0:
        print(r.stdout[-3000:], r.stderr[-3000:])
        return 1
    cname = f"packtest-{name}"
    sh("docker", "rm", "-f", cname)
    sh("docker", "run", "-d", "--name", cname, "--memory", "512m", "--pids-limit", "256",
       "--cap-drop", "NET_RAW", "--cap-drop", "NET_ADMIN", "--cap-drop", "SYS_ADMIN",
       "-e", f"HACKPLOY_FLAG_SALT={SALT}", "-e", "CTF_USER=user", "-e", "CTF_PASSWORD=pw", image, check=True)
    time.sleep(3)
    fails = 0
    try:
        for i, st in enumerate(stations, 1):
            sid = bp.station_id(i, st)
            want = dyn(bp.flag_for(pack, st))
            if st["type"] == "quiz":
                feed = "".join(a[0] + "\n" for _, a in st["answers"])
                cmd = "./ask"
            else:
                feed = None
                cmd = st.get("solve")
                if not cmd:
                    print(f"  ?? {sid}: no solve")
                    fails += 1
                    continue
            if st["type"] == "task" and not st.get("no_precheck"):
                r = sh("docker", "exec", "-u", "user", "-w", "/home/user", cname, "bash", "-lc",
                       f"cd ~/challenges/{sid} && ./verify")
                if "CN{" in r.stdout + r.stderr:
                    fails += 1
                    print(f"  FAIL {sid}: verify gave a flag before the task was done")
                    continue
            script = f"cd ~/challenges/{sid} && {cmd}"
            r = sh("docker", "exec", "-i", "-u", "user", "-w", "/home/user", cname,
                   "bash", "-lc", script, input=feed)
            out = r.stdout + r.stderr
            ok = want in out
            fails += not ok
            print(f"  {'ok' if ok else 'FAIL'} {sid}")
            if not ok:
                print("     want", want)
                print("     " + out.strip().replace("\n", "\n     ")[-1500:])
        # Defences
        probes = {
            "salt unreadable": "cat /etc/hackploy-lab/salt",
            "tools unreadable": "find ~/challenges /usr/local/bin \\( -name checker -o -name ask -o -name verify \\) -readable",
            "verify scripts unreadable": "cat /opt/lab/verify/*.sh",
            "boot scripts unreadable": "cat /opt/lab/boot.d/*.sh",
            "no sudo all": "sudo -n true",
        }
        tasks = [bp.station_id(i, st) for i, st in enumerate(stations, 1) if st["type"] == "task"]
        if tasks:
            trap = ("cp ~/.bashrc /tmp/.bashrc.bak; "
                    "echo 'cat /etc/hackploy-lab/salt; id' >> ~/.bashrc; "
                    + "; ".join(f"(cd ~/challenges/{t} && ./verify)" for t in tasks)
                    + "; cp /tmp/.bashrc.bak ~/.bashrc")
            r = sh("docker", "exec", "-u", "user", cname, "bash", "-lc", trap)
            leaked = SALT in r.stdout + r.stderr or "hpflag" in r.stdout
            fails += leaked
            print(f"  {'ok' if not leaked else 'FAIL'} defence: verify does not leak salt via student code")
        for label, cmd in probes.items():
            r = sh("docker", "exec", "-u", "user", cname, "bash", "-lc", cmd)
            leaked = r.returncode == 0 and r.stdout.strip() != ""
            if label == "no sudo all":
                leaked = r.returncode == 0
            fails += leaked
            print(f"  {'ok' if not leaked else 'FAIL'} defence: {label}")
    finally:
        if not keep:
            sh("docker", "rm", "-f", cname)
    total = len(stations) + 5 + (1 if tasks else 0)
    print(f"{name}: {total - fails}/{total} passed")
    return 1 if fails else 0


if __name__ == "__main__":
    raise SystemExit(main())
