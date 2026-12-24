"""Firewalls, network services and file transfers (RED-0 10, 18 Linux part)."""
import hashlib
import textwrap

TOOL = "".join(f"{i:04d} radar-tool data line\n" for i in range(300))
TOOL_SHA = hashlib.sha256(TOOL.encode()).hexdigest()

FWSIM = r'''#!/usr/bin/env python3
"""fwsim: iptables-save faylidagi filter/INPUT zanjirini paketga qoʻllab koʻradi.

Foydalanish:  fwsim FAYL INTERFEYS PROTOKOL MANBA_IP PORT [HOLAT]
Misol:        fwsim rules.v4 eth0 tcp 10.1.2.3 22 NEW
HOLAT: NEW (standart), ESTABLISHED, RELATED, INVALID.
Qoʻllab-quvvatlanadi: :INPUT <siyosat>, -A INPUT, -i, -p, -s, --dport,
-m multiport --dports, -m conntrack --ctstate, -m state --state, -j ACCEPT|DROP|REJECT.
"""
import ipaddress, shlex, sys

def parse(path):
    policy, rules, table = None, [], None
    for n, raw in enumerate(open(path, encoding="utf-8", errors="replace"), 1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("*"):
            table = line[1:]
            continue
        if line == "COMMIT" or table != "filter":
            continue
        if line.startswith(":"):
            parts = line[1:].split()
            if parts[0] == "INPUT":
                policy = parts[1]
            continue
        a = shlex.split(line)
        if a[:2] != ["-A", "INPUT"]:
            continue
        r = {"line": n, "text": line}
        i = 2
        while i < len(a):
            o = a[i]
            v = a[i + 1] if i + 1 < len(a) else None
            if o == "-i": r["iface"] = v; i += 2
            elif o == "-p": r["proto"] = v.lower(); i += 2
            elif o == "-s": r["src"] = ipaddress.ip_network(v, strict=False); i += 2
            elif o == "--dport": r["dports"] = {int(v)}; i += 2
            elif o == "--dports": r["dports"] = {int(x) for x in v.split(",")}; i += 2
            elif o in ("--ctstate", "--state"): r["states"] = set(v.upper().split(",")); i += 2
            elif o == "-m": i += 2
            elif o == "-j": r["target"] = v.upper(); i += 2
            else:
                raise SystemExit(f"{path}:{n}: qoʻllab-quvvatlanmaydigan variant {o}")
        if "target" not in r:
            raise SystemExit(f"{path}:{n}: -j yoʻq")
        rules.append(r)
    if policy is None:
        raise SystemExit(f"{path}: *filter ichida :INPUT siyosati topilmadi")
    return policy, rules

def decide(policy, rules, iface, proto, src, dport, state="NEW"):
    src = ipaddress.ip_address(src)
    for k, r in enumerate(rules, 1):
        if "iface" in r and r["iface"] != iface: continue
        if "proto" in r and r["proto"] != proto: continue
        if "src" in r and src not in r["src"]: continue
        if "dports" in r and dport not in r["dports"]: continue
        if "states" in r and state not in r["states"]: continue
        if r["target"] in ("ACCEPT", "DROP", "REJECT"):
            return r["target"], k
    return policy, 0

if __name__ == "__main__":
    if len(sys.argv) < 6:
        print(__doc__); sys.exit(2)
    pol, rules = parse(sys.argv[1])
    t, k = decide(pol, rules, sys.argv[2], sys.argv[3].lower(), sys.argv[4], int(sys.argv[5]), (sys.argv[6] if len(sys.argv) > 6 else "NEW").upper())
    print(t + (f"  ({k}-qoida: {rules[k - 1]['text']})" if k else "  (siyosat)"))
'''

PACK = {
    "name": "net-4-services",
    "short": "net4",
    "display": "Fayervol, xizmatlar va fayl uzatish",
    "summary": "Netfilter va iptables qoidalari (fwsim bilan sinab), UFW, systemd unit fayllari, SSH ni mustahkamlash, Python veb server, curl siz yuklab olish, TFTP, base64 orqali uzatish: 18 ta stansiya.",
    "description": """
        Fayervol qoidalarini oʻqing va yozing: labda fwsim vositasi bor, u
        iptables-save faylingizni paketlarga qoʻllab, natijani koʻrsatadi.
        systemd xizmat faylini yozing, sshd sozlamasini mustahkamlang,
        Python bilan veb server koʻtaring, curl va wget boʻlmaganda fayl
        yuklab oling, TFTP va base64 bilan fayl uzating.
    """,
    "source": "Linux Networking and Services II va File Transfers modullari",
    "category": "networking",
    "tags": ["networking", "iptables", "firewall", "systemd", "file-transfer", "tftp"],
    "packages": ["tftpd-hpa", "tftp-hpa"],
    "setup": textwrap.dedent(r"""
        id svc-net >/dev/null 2>&1 || useradd -M -s /usr/sbin/nologin svc-net
        cat >/usr/local/bin/fwsim <<'PY'
        FWSIM_SRC
        PY
        chmod 755 /usr/local/bin/fwsim
        mkdir -p /opt/lab/files /srv/tftp/uploads
        printf 'TOOL_TXT' >/opt/lab/files/radar-tool.txt
        printf '#!/bin/sh\necho "Kalit soʻz: no_curl_no_problem"\n' >/opt/lab/files/agent.sh
        chmod -R a+rX /opt/lab/files
        echo "Kalit soʻz: tftp_has_no_login" >/srv/tftp/boot-config.txt
        chown -R tftp:tftp /srv/tftp 2>/dev/null || chown -R nobody:nogroup /srv/tftp
        chmod 755 /srv/tftp; chmod 777 /srv/tftp/uploads; chmod 644 /srv/tftp/boot-config.txt
    """).replace("FWSIM_SRC", FWSIM).replace("TOOL_TXT", TOOL.replace("\n", "\\n")),
}

PACK["boot"] = """
    in.tftpd --listen --user tftp --address 127.0.0.1:69 --secure --create /srv/tftp 2>/dev/null || true
    setpriv --reuid=svc-net --regid=svc-net --init-groups -- python3 -m http.server 8081 --bind 127.0.0.1 --directory /opt/lab/files </dev/null >/dev/null 2>&1 &
"""

S1 = "01 · ACL va Netfilter"
S2 = "02-03 · iptables qoidalari"
S4 = "04 · UFW"
S5 = "05-06 · Xizmatlar: systemd va SSH"
S7 = "07 · HTTP xizmati"
S8 = "18 · Fayl uzatish"

# Packets used by the firewall tasks: (iface, proto, src, port, state, expected)
FW_CASES = [
    ("lo", "tcp", "127.0.0.1", 5432, "NEW", "ACCEPT"),
    ("eth0", "tcp", "10.1.2.3", 22, "NEW", "ACCEPT"),
    ("eth0", "tcp", "203.0.113.9", 22, "NEW", "DROP"),
    ("eth0", "tcp", "203.0.113.9", 80, "NEW", "ACCEPT"),
    ("eth0", "tcp", "198.51.100.7", 443, "NEW", "ACCEPT"),
    ("eth0", "tcp", "198.51.100.7", 3306, "NEW", "DROP"),
    ("eth0", "udp", "198.51.100.7", 53, "NEW", "DROP"),
    ("eth0", "tcp", "198.51.100.7", 51515, "ESTABLISHED", "ACCEPT"),
    ("eth0", "tcp", "10.1.2.3", 22, "INVALID", "DROP"),
]


def fw_check(fname: str) -> str:
    lines = [f'[ -f {fname} ] || fail "{fname} topilmadi."',
             f'fwsim {fname} lo tcp 127.0.0.1 1 >/dev/null 2>&1 || fail "$(fwsim {fname} lo tcp 127.0.0.1 1 2>&1 | head -2)"']
    for iface, proto, src, port, state, want in FW_CASES:
        lines.append(
            f'got=$(fwsim {fname} {iface} {proto} {src} {port} {state} 2>&1 | cut -d" " -f1); '
            f'[ "$got" = {want} ] || fail "{iface} {proto} {src}:{port} {state} paketi {want} boʻlishi kerak, sizda: $got"')
    return "\n".join(lines)


STATIONS = [
    {
        "slug": "netfilter-quiz",
        "title": "Netfilter asoslari",
        "section": S1,
        "difficulty": "medium",
        "type": "quiz",
        "readme": """
            ACL, Netfilter jadvallari va zanjirlari haqida.
        """,
        "answers": [
            ("Paket filtrlash qoidalari turadigan standart jadval?", ["filter"]),
            ("Kompyuterning oʻziga kirayotgan paketlar zanjiri?", ["input"]),
            ("Kompyuterdan chiqayotgan paketlar zanjiri?", ["output"]),
            ("Kompyuter orqali boshqa tarmoqqa oʻtayotgan paketlar zanjiri?", ["forward"]),
            ("Hech bir qoida mos kelmasa nima qoʻllanadi? (inglizcha, bitta soʻz)", ["policy", "siyosat"]),
            ("Ulanish holatini eslab qoladigan fayervol qanday ataladi? (inglizcha)", ["stateful"]),
            ("Paketni javobsiz tashlab yuboradigan amal?", ["drop"]),
            ("Paketni rad etib, joʻnatuvchiga xabar beradigan amal?", ["reject"]),
        ],
    },
    {
        "slug": "read-rules",
        "title": "Qoidalarni oʻqish",
        "section": S2,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "5432",
        "readme": """
            server.rules bu iptables-save chiqishi. Qaysi TCP portga faqat
            10.20.0.0/16 tarmogʻidan ulanish mumkin?

            Kalit soʻz: port raqami. Natijani fwsim bilan ham tekshirishingiz mumkin:
              fwsim server.rules eth0 tcp 10.20.3.4 <port>
        """,
        "hints": ["grep -- '-s 10.20.0.0/16' server.rules"],
        "setup": """
            cat >"$D/server.rules" <<'R'
            *filter
            :INPUT DROP [0:0]
            :FORWARD DROP [0:0]
            :OUTPUT ACCEPT [0:0]
            -A INPUT -i lo -j ACCEPT
            -A INPUT -m conntrack --ctstate ESTABLISHED,RELATED -j ACCEPT
            -A INPUT -p tcp --dport 22 -s 10.0.0.0/8 -j ACCEPT
            -A INPUT -p tcp -m multiport --dports 80,443 -j ACCEPT
            -A INPUT -p tcp --dport 5432 -s 10.20.0.0/16 -j ACCEPT
            -A INPUT -p udp --dport 161 -s 10.99.0.5 -j ACCEPT
            COMMIT
            R
        """,
    },
    {
        "slug": "rule-order",
        "title": "Qoidalar tartibi",
        "section": S2,
        "difficulty": "hard",
        "type": "quiz",
        "readme": """
            iptables qoidalarni yuqoridan pastga tekshiradi va birinchi mos kelgan
            qoida hal qiladi. order.rules ni oʻqing va har bir paket bilan nima
            boʻlishini ayting: accept, drop yoki reject.

            Javobni fwsim bilan tekshirib koʻrishingiz mumkin.
        """,
        "setup": """
            cat >"$D/order.rules" <<'R'
            *filter
            :INPUT ACCEPT [0:0]
            -A INPUT -p tcp --dport 22 -s 192.168.1.0/24 -j ACCEPT
            -A INPUT -p tcp --dport 22 -j DROP
            -A INPUT -p tcp --dport 23 -j REJECT
            -A INPUT -s 203.0.113.0/24 -j DROP
            -A INPUT -p tcp --dport 80 -j ACCEPT
            COMMIT
            R
        """,
        "answers": [
            ("192.168.1.50 dan tcp/22 ga?", ["accept"]),
            ("10.0.0.5 dan tcp/22 ga?", ["drop"]),
            ("10.0.0.5 dan tcp/23 ga?", ["reject"]),
            ("203.0.113.10 dan tcp/80 ga?", ["drop"]),
            ("10.0.0.5 dan udp/53 ga? (hech qaysi qoida mos kelmaydi)", ["accept"]),
        ],
    },
    {
        "slug": "write-rules",
        "title": "Fayervol yozish",
        "section": S2,
        "difficulty": "hard",
        "type": "task",
        "readme": """
            Veb server uchun rules.v4 faylini iptables-save formatida yozing:

              - INPUT siyosati DROP
              - loopback (lo) dan hammasi ruxsat
              - INVALID holatdagi paketlar tashlab yuboriladi
              - ESTABLISHED va RELATED javoblar ruxsat
              - SSH (tcp/22) faqat 10.0.0.0/8 dan
              - HTTP va HTTPS (tcp/80, tcp/443) hammadan
              - boshqa hamma narsa yopiq

            Namuna sifatida ../02-read-rules/server.rules ga qarang. Oʻz faylingizni
            fwsim bilan sinang:  fwsim rules.v4 eth0 tcp 1.2.3.4 22
            ./verify toʻqqizta turli paket bilan tekshiradi.
        """,
        "hints": ["Boshlanishi: *filter, :INPUT DROP [0:0], oxiri COMMIT", "-A INPUT -m conntrack --ctstate INVALID -j DROP", "INVALID qoidasi ESTABLISHED qoidasidan oldin tursin."],
        "check": fw_check("rules.v4"),
    },
    {
        "slug": "fix-order",
        "title": "Buzuq tartibni tuzatish",
        "section": S2,
        "difficulty": "medium",
        "type": "task",
        "readme": """
            Admin broken.v4 ni yozdi, lekin SSH ishlamay qoldi, MySQL esa hammaga
            ochilib ketdi. Qoidalar toʻgʻri, faqat tartibi notoʻgʻri.

            Faylni shunday tuzatingki, oldingi stansiyadagi talablar bajarilsin.
            (Qoidalarni qoʻshish shart emas, faqat qator tartibini oʻzgartiring.)
        """,
        "hints": ["Umumiy DROP qoidasi aniq ACCEPT qoidalaridan keyin turishi kerak.", "fwsim broken.v4 eth0 tcp 10.1.2.3 22"],
        "setup": """
            cat >"$D/broken.v4" <<'R'
            *filter
            :INPUT DROP [0:0]
            -A INPUT -p tcp -j ACCEPT
            -A INPUT -m conntrack --ctstate ESTABLISHED,RELATED -j ACCEPT
            -A INPUT -p tcp --dport 22 -j DROP
            -A INPUT -p tcp --dport 22 -s 10.0.0.0/8 -j ACCEPT
            -A INPUT -i lo -j ACCEPT
            -A INPUT -m conntrack --ctstate INVALID -j DROP
            -A INPUT -p tcp -m multiport --dports 80,443 -j ACCEPT
            COMMIT
            R
        """,
        "check": fw_check("broken.v4") + """
            n=$(grep -c -- '^-A INPUT' broken.v4)
            [ "$n" -le 7 ] || fail "Qoidalar soni koʻpayib ketgan: faqat tartibni oʻzgartiring (yoki keraksizini olib tashlang)."
        """,
    },
    {
        "slug": "iptables-quiz",
        "title": "iptables buyruqlari",
        "section": S2,
        "difficulty": "medium",
        "type": "quiz",
        "readme": """
            Haqiqiy serverda qoidalarni iptables buyruqlari bilan boshqarasiz.
        """,
        "answers": [
            ("Zanjir oxiriga qoida qoʻshadigan variant?", ["-a"]),
            ("Zanjir boshiga (yoki berilgan joyga) qoida qoʻyadigan variant?", ["-i"]),
            ("Qoidani oʻchiradigan variant?", ["-d"]),
            ("Zanjir siyosatini oʻzgartiradigan variant?", ["-p"]),
            ("Qoidalarni raqamlar va hisoblagichlar bilan koʻrsatadigan buyruq? (iptables ...)", ["iptables -l -n -v", "iptables -nvl", "iptables -l -nv", "iptables -vnl", "iptables -lnv"]),
            ("Qoidalarni faylga saqlash uchun buyruq?", ["iptables-save"]),
            ("Fayldan qoidalarni tiklash uchun buyruq?", ["iptables-restore"]),
        ],
    },
    {
        "slug": "ufw-quiz",
        "title": "UFW",
        "section": S4,
        "difficulty": "easy",
        "type": "quiz",
        "readme": """
            UFW iptables ustidagi soddalashtirilgan qobiq. Buyruqlarni sudo siz yozing.
        """,
        "answers": [
            ("UFW ni yoqish buyrugʻi?", ["ufw enable"]),
            ("Batafsil holatni koʻrsatish buyrugʻi?", ["ufw status verbose"]),
            ("SSH (22/tcp) ga ruxsat berish buyrugʻi?", ["ufw allow 22/tcp", "ufw allow ssh", "ufw allow 22"]),
            ("203.0.113.5 dan hamma narsani taqiqlash buyrugʻi?", ["ufw deny from 203.0.113.5"]),
            ("UFW bilgan ilova profillarini koʻrsatish buyrugʻi?", ["ufw app list"]),
            ("Raqamlangan qoidalar roʻyxati buyrugʻi?", ["ufw status numbered"]),
        ],
    },
    # ---------------- services ----------------
    {
        "slug": "systemd-quiz",
        "title": "systemctl va target lar",
        "section": S5,
        "difficulty": "medium",
        "type": "quiz",
        "readme": """
            Xizmatlarni boshqarish. Buyruqlarni sudo siz, xizmat nomi sifatida
            ssh dan foydalanib yozing.
        """,
        "answers": [
            ("ssh xizmatini ishga tushirish?", ["systemctl start ssh"]),
            ("ssh ning holatini koʻrish?", ["systemctl status ssh"]),
            ("ssh yuklanishda avtomatik ishga tushsin?", ["systemctl enable ssh"]),
            ("ssh yuklanishda ishga tushmasin?", ["systemctl disable ssh"]),
            ("Unit faylini oʻzgartirgandan keyin systemd ni qayta oʻqitish?", ["systemctl daemon-reload"]),
            ("SysV runlevel 3 ga mos keladigan systemd target?", ["multi-user.target", "multi-user"]),
            ("Grafik muhitli runlevel 5 ga mos target?", ["graphical.target", "graphical"]),
        ],
    },
    {
        "slug": "unit-read",
        "title": "Unit faylini oʻqish",
        "section": S5,
        "difficulty": "easy",
        "type": "keyword",
        "keyword": "svc-collector",
        "readme": """
            collector.service ni oʻqing. Xizmat qaysi foydalanuvchi nomidan
            ishlaydi? Kalit soʻz: foydalanuvchi nomi.
        """,
        "hints": ["grep User= collector.service"],
        "setup": """
            cat >"$D/collector.service" <<'U'
            [Unit]
            Description=Radar metrics collector
            After=network-online.target
            Wants=network-online.target

            [Service]
            Type=simple
            User=svc-collector
            Group=radar
            ExecStart=/opt/radar/bin/collector --config /etc/radar/collector.yml
            Restart=on-failure
            RestartSec=5

            [Install]
            WantedBy=multi-user.target
            U
        """,
    },
    {
        "slug": "unit-write",
        "title": "Unit faylini yozish",
        "section": S5,
        "difficulty": "hard",
        "type": "task",
        "readme": """
            Python veb server uchun webapp.service yozing:

              [Unit]    Description boʻlsin, network.target dan keyin ishga tushsin (After)
              [Service] ExecStart=/usr/bin/python3 -m http.server 8000
                        User=www-data
                        WorkingDirectory=/srv/www
                        Restart=on-failure
              [Install] multi-user.target bilan yoqilsin (WantedBy)

            Namuna: ../09-unit-read/collector.service
        """,
        "hints": ["Uchta boʻlim: [Unit], [Service], [Install]", "Har bir sozlama Kalit=Qiymat koʻrinishida."],
        "check": """
            [ -f webapp.service ] || fail "webapp.service topilmadi."
            python3 - webapp.service <<'PY' || exit 1
            import sys
            sec, d = None, {}
            for line in open(sys.argv[1], encoding="utf-8", errors="replace"):
                s = line.strip()
                if not s or s[0] in "#;":
                    continue
                if s.startswith("[") and s.endswith("]"):
                    sec = s[1:-1]; continue
                if "=" not in s:
                    print(f"Tushunarsiz qator: {s[:60]}"); sys.exit(1)
                k, v = s.split("=", 1)
                d[(sec, k.strip())] = v.strip()
            need = {
                ("Unit", "After"): lambda v: "network.target" in v.split(),
                ("Service", "ExecStart"): lambda v: v.split() == "/usr/bin/python3 -m http.server 8000".split(),
                ("Service", "User"): lambda v: v == "www-data",
                ("Service", "WorkingDirectory"): lambda v: v.rstrip("/") == "/srv/www",
                ("Service", "Restart"): lambda v: v == "on-failure",
                ("Install", "WantedBy"): lambda v: "multi-user.target" in v.split(),
            }
            if not d.get(("Unit", "Description")):
                print("[Unit] da Description yoʻq."); sys.exit(1)
            for (s, k), ok in need.items():
                if (s, k) not in d:
                    print(f"[{s}] boʻlimida {k}= topilmadi."); sys.exit(1)
                if not ok(d[(s, k)]):
                    print(f"[{s}] {k}= qiymati talabga mos emas."); sys.exit(1)
            PY
        """,
    },
    {
        "slug": "sshd-harden",
        "title": "SSH ni mustahkamlash",
        "section": S5,
        "difficulty": "medium",
        "type": "task",
        "readme": """
            sshd_config.lab bu server sozlamasining nusxasi. Uni mustahkamlang:

              Port 2222
              PermitRootLogin no
              PasswordAuthentication no   (faqat kalit bilan)
              PubkeyAuthentication yes
              MaxAuthTries 3

            Har bir sozlama bir marta, izohsiz (# siz) yozilgan boʻlsin.
        """,
        "hints": ["nano sshd_config.lab", "sed -i 's/^#\\\\?PermitRootLogin.*/PermitRootLogin no/' sshd_config.lab"],
        "setup": """
            cat >"$D/sshd_config.lab" <<'C'
            # Radar SSH server
            #Port 22
            #AddressFamily any
            PermitRootLogin yes
            #PubkeyAuthentication yes
            PasswordAuthentication yes
            #MaxAuthTries 6
            KbdInteractiveAuthentication no
            UsePAM yes
            X11Forwarding yes
            Subsystem sftp /usr/lib/openssh/sftp-server
            C
        """,
        "check": """
            [ -f sshd_config.lab ] || fail "sshd_config.lab topilmadi."
            v() { grep -iE "^[[:space:]]*$1[[:space:]]+" sshd_config.lab | awk '{print tolower($2)}'; }
            for kv in "Port 2222" "PermitRootLogin no" "PasswordAuthentication no" "PubkeyAuthentication yes" "MaxAuthTries 3"; do
              k=${kv% *}; want=${kv#* }
              got=$(v "$k")
              [ "$(echo "$got" | grep -c .)" -eq 1 ] || fail "$k bir marta va izohsiz yozilishi kerak."
              [ "$got" = "$want" ] || fail "$k qiymati $want emas."
            done
        """,
    },
    # ---------------- HTTP service ----------------
    {
        "slug": "http-server",
        "title": "Python veb server",
        "section": S7,
        "difficulty": "medium",
        "type": "task",
        "readme": """
            share/ papkasidagi fayllarni tarmoqqa chiqaring: Python ning oʻrnatilgan
            veb serverini 127.0.0.1:8000 da share/ papkasidan ishga tushiring
            (fonda, & bilan), keyin ./verify ni ishga tushiring.

            Server ishlab turganini oʻzingiz ham tekshiring:
              python3 -c "import urllib.request; print(urllib.request.urlopen('http://127.0.0.1:8000/hello.txt').read())"
        """,
        "hints": ["python3 -m http.server 8000 --bind 127.0.0.1 --directory share &", "Toʻxtatish: kill %1 yoki pkill -f http.server"],
        "setup": """
            mkdir -p "$D/share"; echo "salom, men share/ dan keldim" >"$D/share/hello.txt"
        """,
        "check": """
            out=$(python3 -c "import urllib.request; print(urllib.request.urlopen('http://127.0.0.1:8000/hello.txt', timeout=3).read().decode())" 2>/dev/null)
            [ "$out" = "salom, men share/ dan keldim" ] || fail "http://127.0.0.1:8000/hello.txt share/hello.txt ni qaytarmayapti."
        """,
    },
    # ---------------- transfers ----------------
    {
        "slug": "no-curl",
        "title": "curl va wget siz yuklab olish",
        "section": S8,
        "difficulty": "hard",
        "type": "keyword",
        "keyword": "no_curl_no_problem",
        "readme": """
            Bu labda curl ham, wget ham yoʻq (which curl). Lekin
            http://127.0.0.1:8081/agent.sh ni yuklab olib ishga tushirish kerak.

            Yoʻllar: python3 ning urllib moduli yoki bash ning /dev/tcp
            imkoniyati. agent.sh ni yuklab oling va bash bilan ishga tushiring.
        """,
        "hints": ["python3 -c \"import urllib.request as u; open('agent.sh','wb').write(u.urlopen('http://127.0.0.1:8081/agent.sh').read())\"", "exec 3<>/dev/tcp/127.0.0.1/8081; printf 'GET /agent.sh HTTP/1.0\\\\r\\\\n\\\\r\\\\n' >&3; cat <&3"],
    },
    {
        "slug": "verify-transfer",
        "title": "Uzatishni tekshirish",
        "section": S8,
        "difficulty": "medium",
        "type": "task",
        "readme": """
            http://127.0.0.1:8081/radar-tool.txt ni shu papkaga yuklab oling (python
            urllib bilan). Uzatish buzilmaganini isbotlash uchun uning SHA-256 xeshini
            radar-tool.sha256 ga sha256sum formatida yozing:

              <xesh>  radar-tool.txt
        """,
        "hints": ["sha256sum radar-tool.txt > radar-tool.sha256", "sha256sum -c radar-tool.sha256"],
        "check": f"""
            [ -f radar-tool.txt ] || fail "radar-tool.txt topilmadi."
            [ "$(sha256sum <radar-tool.txt | cut -d' ' -f1)" = "{TOOL_SHA}" ] || fail "radar-tool.txt serverdagi fayl bilan bir xil emas."
            [ -f radar-tool.sha256 ] || fail "radar-tool.sha256 topilmadi."
            sha256sum -c radar-tool.sha256 >/dev/null 2>&1 || fail "radar-tool.sha256 sha256sum -c tekshiruvidan oʻtmadi."
        """,
    },
    {
        "slug": "tftp-get",
        "title": "TFTP: yuklab olish",
        "section": S8,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "tftp_has_no_login",
        "readme": """
            TFTP juda oddiy protokol: login yoʻq, papka koʻrish yoʻq, UDP/69 orqali
            ishlaydi. Tarmoq qurilmalari sozlamani shunday yuklaydi.

            127.0.0.1 dagi TFTP serverdan boot-config.txt ni yuklab oling.
        """,
        "hints": ["tftp 127.0.0.1 -c get boot-config.txt"],
    },
    {
        "slug": "tftp-put",
        "title": "TFTP: yuklash",
        "section": S8,
        "difficulty": "medium",
        "type": "task",
        "readme": """
            Shu papkadagi router-backup.cfg ni TFTP server ga uploads/ papkasiga
            yuklang (masofaviy nom: uploads/router-backup.cfg).
        """,
        "hints": ["tftp 127.0.0.1 -c put router-backup.cfg uploads/router-backup.cfg"],
        "setup": """
            printf 'hostname edge-01\\ninterface ge-0/0/1\\n  description uplink\\n' >"$D/router-backup.cfg"
        """,
        "check": """
            f=/srv/tftp/uploads/router-backup.cfg
            [ -f "$f" ] || fail "Serverda uploads/router-backup.cfg topilmadi."
            cmp -s "$f" router-backup.cfg || fail "Yuklangan fayl router-backup.cfg bilan bir xil emas."
        """,
    },
    {
        "slug": "base64-transfer",
        "title": "Faqat matn orqali uzatish",
        "section": S8,
        "difficulty": "hard",
        "type": "task",
        "readme": """
            Baʼzan faqat terminal oynasi bor: fayl uzatish vositasi yoʻq, faqat
            matnni nusxalab qoʻyish mumkin. Bunda ikkilik fayl base64 ga aylantirilib,
            matn sifatida koʻchiriladi va qayta tiklanadi.

            tool.b64 shunday koʻchirilgan ikkilik fayl. Undan tool.bin ni tiklang va
            ishga tushiriladigan qiling. Asl faylning xeshi tool.sha256 da.
        """,
        "hints": ["base64 -d tool.b64 > tool.bin", "sha256sum -c tool.sha256", "chmod +x tool.bin"],
        "setup": """
            cp /bin/true "$D/tool.bin"
            (cd "$D" && sha256sum tool.bin >tool.sha256 && base64 tool.bin >tool.b64 && rm tool.bin)
        """,
        "check": """
            [ -f tool.bin ] || fail "tool.bin topilmadi."
            sha256sum -c tool.sha256 >/dev/null 2>&1 || fail "tool.bin asl fayl bilan bir xil emas."
            [ -x tool.bin ] || fail "tool.bin bajariladigan emas."
        """,
    },
    {
        "slug": "transfer-quiz",
        "title": "Fayl uzatish testi",
        "section": S8,
        "difficulty": "medium",
        "type": "quiz",
        "readme": """
            Fayl uzatish usullari va xavfsizlik.
        """,
        "answers": [
            ("Joriy papkani 8000-portda HTTP orqali tarqatadigan Python buyrugʻi? (python3 -m ...)", ["python3 -m http.server", "python3 -m http.server 8000"]),
            ("TFTP qaysi transport protokoli ustida ishlaydi?", ["udp"]),
            ("TFTP standart porti?", ["69"]),
            ("SSH ustida shifrlangan nusxalash buyrugʻi?", ["scp"]),
            ("Fayl buzilmay yetganini qaysi vosita bilan tekshirasiz? (masalan, sha256 uchun)", ["sha256sum"]),
            ("HTTP, FTP va TFTP maʼlumotni shifrlaydimi? (ha/yoʻq)", ["yoʻq", "yo'q", "yoq", "no"]),
        ],
    },
]

RULES = r"""*filter
:INPUT DROP [0:0]
-A INPUT -i lo -j ACCEPT
-A INPUT -m conntrack --ctstate INVALID -j DROP
-A INPUT -m conntrack --ctstate ESTABLISHED,RELATED -j ACCEPT
-A INPUT -p tcp --dport 22 -s 10.0.0.0/8 -j ACCEPT
-A INPUT -p tcp -m multiport --dports 80,443 -j ACCEPT
COMMIT"""

SOLVES = {
    "read-rules": "./checker \"$(grep -- '-s 10.20.0.0/16' server.rules | grep -o 'dport [0-9]*' | awk '{print $2}')\"",
    "write-rules": f"cat > rules.v4 <<'EOF'\n{RULES}\nEOF\n./verify",
    "fix-order": f"cat > broken.v4 <<'EOF'\n{RULES}\nEOF\n./verify",
    "unit-read": "./checker \"$(grep User= collector.service | cut -d= -f2)\"",
    "unit-write": """cat > webapp.service <<'EOF'
[Unit]
Description=Python web app
After=network.target

[Service]
ExecStart=/usr/bin/python3 -m http.server 8000
User=www-data
WorkingDirectory=/srv/www
Restart=on-failure

[Install]
WantedBy=multi-user.target
EOF
./verify""",
    "sshd-harden": "sed -i 's/^#\\?Port .*/Port 2222/; s/^#\\?PermitRootLogin .*/PermitRootLogin no/; s/^#\\?PasswordAuthentication .*/PasswordAuthentication no/; s/^#\\?PubkeyAuthentication .*/PubkeyAuthentication yes/; s/^#\\?MaxAuthTries .*/MaxAuthTries 3/' sshd_config.lab && ./verify",
    "http-server": "(python3 -m http.server 8000 --bind 127.0.0.1 --directory share >/dev/null 2>&1 &); sleep 1.5; ./verify",
    "no-curl": "python3 -c \"import urllib.request as u; open('agent.sh','wb').write(u.urlopen('http://127.0.0.1:8081/agent.sh').read())\" && ./checker \"$(bash agent.sh | sed 's/.*: //')\"",
    "verify-transfer": "python3 -c \"import urllib.request as u; open('radar-tool.txt','wb').write(u.urlopen('http://127.0.0.1:8081/radar-tool.txt').read())\" && sha256sum radar-tool.txt > radar-tool.sha256 && ./verify",
    "tftp-get": "tftp 127.0.0.1 -c get boot-config.txt && ./checker \"$(sed 's/.*: //' boot-config.txt)\"",
    "tftp-put": "tftp 127.0.0.1 -c put router-backup.cfg uploads/router-backup.cfg; ./verify",
    "base64-transfer": "base64 -d tool.b64 > tool.bin && chmod +x tool.bin && ./verify",
}
