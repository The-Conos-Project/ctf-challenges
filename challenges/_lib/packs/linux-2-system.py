"""Linux Basics II, part 3: packages, logs and disks (RED-0 02.05, 02.07, 02.08)."""

PACK = {
    "name": "linux-2-system",
    "short": "l2sys",
    "display": "Linux Basics II · 3. Paketlar, jurnallar, disklar",
    "summary": "dpkg va apt, paketlarni oʻrnatish va olib tashlash, auth.log tahlili, xizmat xatolari, du, df, disk tasvirlari: 18 ta stansiya.",
    "description": """
        Tizim maʼmuri kundalik ishi: oʻrnatilgan paketlarni tekshirish, .deb
        oʻrnatish va olib tashlash, fayl qaysi paketga tegishli ekanini
        aniqlash; auth.log da brute force hujumini topish, xizmat nega
        ishga tushmaganini jurnaldan oʻqish; disk joyini nima egallaganini
        du va find bilan aniqlash, disk tasviridagi boʻlimlarni oʻqish.
        Internet kerak emas: paketlar labning oʻzida.
    """,
    "source": "Linux Basics II, 05, 07 va 08 darslar",
    "tags": ["linux", "apt", "dpkg", "logs", "disk"],
    "packages": [],
    "setup": r"""
        mkdir -p /opt/lab/debs /tmp/debsrc
        mkdeb() { # name version description [file:content ...]
          local n=$1 v=$2 d=$3; shift 3
          local r=/tmp/debsrc/$n
          rm -rf "$r"; mkdir -p "$r/DEBIAN"
          printf 'Package: %s\nVersion: %s\nArchitecture: all\nMaintainer: %s\nDescription: %s\n' "$n" "$v" "${MAINT:-Conos Lab <lab@conos.uz>}" "$d" >"$r/DEBIAN/control"
          for spec in "$@"; do local f=${spec%%:*} c=${spec#*:}; mkdir -p "$r$(dirname "$f")"; printf '%s\n' "$c" >"$r$f"; done
          dpkg-deb --root-owner-group --build "$r" "/opt/lab/debs/${n}_${v}_all.deb" >/dev/null
        }
        mkdeb radar-cli 2.7.1-uz3 "Radar command line client" \
          "/usr/share/doc/radar-cli/README:Radar CLI" \
          "/usr/lib/radar-cli/.keyfile:dpkg_lists_every_file"
        mkdeb radar-legacy-data 0.9 "Legacy data for radar" \
          "/usr/share/radar-legacy/notes.txt:eski eslatmalar"
        mkdeb radar-bloat 1.0 "Unneeded telemetry for radar" \
          "/usr/share/radar-bloat/telemetry.conf:send=always"
        MAINT="Dilshod Packager <packages_have_metadata@radar.uz>" mkdeb radar-agent 1.0 "Radar monitoring agent" \
          "/usr/share/radar-agent/agent.conf:interval=60"
        dpkg -i /opt/lab/debs/radar-cli_*.deb /opt/lab/debs/radar-legacy-data_*.deb /opt/lab/debs/radar-bloat_*.deb >/dev/null
        rm -rf /tmp/debsrc
        chmod 755 /opt/lab/debs; chmod 644 /opt/lab/debs/*.deb
        cat >/etc/sudoers.d/lab <<'SUDO'
        Defaults:user !lecture
        user ALL=(root) NOPASSWD: /usr/bin/dpkg ^-i /opt/lab/debs/radar-agent_1\.0_all\.deb$, \
            /usr/bin/dpkg ^(-r|-P|--remove|--purge) radar-(agent|bloat)$, \
            /usr/bin/apt ^(remove|purge) (-y )?radar-(agent|bloat)$
        SUDO
        chmod 440 /etc/sudoers.d/lab
        visudo -cq
        mkdir -p /var/log/lab
    """,
}

S5 = "05 · Ilovalar: apt va dpkg"
S7 = "07 · Jurnallar"
S8 = "08 · Disklar"

STATIONS = [
    # ---------------- packages ----------------
    {
        "slug": "dpkg-l",
        "title": "Oʻrnatilgan paket versiyasi",
        "section": S5,
        "difficulty": "easy",
        "type": "keyword",
        "keyword": "2.7.1-uz3",
        "readme": """
            Tizimda radar-cli paketi oʻrnatilgan. Uning versiyasi qanday?
            Kalit soʻz: versiya, aynan dpkg koʻrsatgandek.
        """,
        "hints": ["dpkg -l | grep radar", "dpkg -s radar-cli"],
    },
    {
        "slug": "dpkg-L",
        "title": "Paket qaysi fayllarni qoʻydi?",
        "section": S5,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "dpkg_lists_every_file",
        "readme": """
            radar-cli paketi tizimga bir nechta fayl qoʻygan, ulardan biri yashirin
            (nuqta bilan boshlanadi). Paket fayllari roʻyxatini chiqaring va oʻsha
            faylni oʻqing.
        """,
        "hints": ["dpkg -L radar-cli"],
    },
    {
        "slug": "dpkg-S",
        "title": "Bu fayl qaysi paketdan?",
        "section": S5,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "radar-legacy-data",
        "readme": """
            /usr/share/radar-legacy/notes.txt qayerdan paydo boʻldi? dpkg har bir
            faylning qaysi paketga tegishli ekanini biladi.

            Kalit soʻz: paket nomi.
        """,
        "hints": ["dpkg -S /usr/share/radar-legacy/notes.txt"],
    },
    {
        "slug": "deb-info",
        "title": ".deb ichiga qarash",
        "section": S5,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "packages_have_metadata@radar.uz",
        "readme": """
            /opt/lab/debs/ da hali oʻrnatilmagan radar-agent paketi bor. Oʻrnatishdan
            oldin uni kim tayyorlaganini tekshiring.

            Kalit soʻz: paket saqlovchisining (Maintainer) elektron pochtasi.
        """,
        "hints": ["dpkg -I /opt/lab/debs/radar-agent_1.0_all.deb", "dpkg-deb -c fayllar roʻyxatini koʻrsatadi."],
    },
    {
        "slug": "dpkg-i",
        "title": "Paket oʻrnatish",
        "section": S5,
        "difficulty": "medium",
        "type": "task",
        "readme": """
            radar-agent paketini /opt/lab/debs/ dagi .deb fayldan oʻrnating.
            Paket oʻrnatish root huquqini talab qiladi: sizga aynan shu ish uchun
            sudo berilgan (sudo -l).
        """,
        "hints": ["sudo dpkg -i /opt/lab/debs/radar-agent_1.0_all.deb"],
        "check": """
            dpkg-query -W -f='${Status}' radar-agent 2>/dev/null | grep -q "install ok installed" || fail "radar-agent oʻrnatilmagan."
            [ -f /usr/share/radar-agent/agent.conf ] || fail "Paket fayllari joyida emas."
        """,
    },
    {
        "slug": "dpkg-r",
        "title": "Keraksiz paketni olib tashlash",
        "section": S5,
        "difficulty": "easy",
        "type": "task",
        "readme": """
            radar-bloat paketi telemetriya yuboradi va kerak emas. Uni tizimdan
            olib tashlang.
        """,
        "hints": ["sudo apt remove radar-bloat", "yoki sudo dpkg -r radar-bloat"],
        "check": """
            ! dpkg-query -W -f='${Status}' radar-bloat 2>/dev/null | grep -q "install ok installed" || fail "radar-bloat hali oʻrnatilgan."
            [ ! -f /usr/share/radar-bloat/telemetry.conf ] || fail "radar-bloat fayllari hali joyida."
        """,
    },
    {
        "slug": "apt-quiz",
        "title": "APT testi",
        "section": S5,
        "difficulty": "medium",
        "type": "quiz",
        "readme": """
            apt va dpkg buyruqlari haqida. Javoblarni toʻliq buyruq koʻrinishida
            yozing (sudo siz), masalan: apt install
        """,
        "answers": [
            ("Paketlar roʻyxatini (indeksni) yangilaydigan buyruq?", ["apt update"]),
            ("Oʻrnatilgan paketlarni yangi versiyaga oʻtkazadigan buyruq?", ["apt upgrade"]),
            ("Nomi yoki tavsifi boʻyicha paket qidiradigan buyruq?", ["apt search", "apt-cache search"]),
            ("Paket haqida batafsil maʼlumot chiqaradigan buyruq?", ["apt show", "apt-cache show"]),
            ("Paketni sozlama fayllari bilan birga oʻchiradigan buyruq?", ["apt purge", "apt remove --purge"]),
            ("Endi kerak boʻlmagan bogʻliqliklarni oʻchiradigan buyruq?", ["apt autoremove"]),
            ("Yetishmayotgan bogʻliqliklarni tuzatadigan apt buyrugʻi?", ["apt install -f", "apt --fix-broken install", "apt-get install -f"]),
        ],
    },
    # ---------------- logs ----------------
    {
        "slug": "brute-force",
        "title": "Brute force hujumchisi",
        "section": S7,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "203.0.113.77",
        "readme": """
            /var/log/lab/auth.log serverning SSH jurnali. Kimdir parol terib
            koʻrgan: "Failed password" qatorlari koʻp.

            Kalit soʻz: eng koʻp muvaffaqiyatsiz urinish qilgan IP manzil.
        """,
        "hints": ["grep 'Failed password' auth.log | grep -oE 'from [0-9.]+' | sort | uniq -c | sort -nr"],
    },
    {
        "slug": "breach",
        "title": "Hujumchi kirdimi?",
        "section": S7,
        "difficulty": "hard",
        "type": "keyword",
        "keyword": "backup",
        "readme": """
            Oʻsha hujumchi IP oxir-oqibat parolni topdi va tizimga kirdi.

            Kalit soʻz: hujumchi qaysi hisobga muvaffaqiyatli kirgan (Accepted)?
        """,
        "hints": ["grep Accepted /var/log/lab/auth.log", "Faqat hujumchi IP sini qoldiring."],
    },
    {
        "slug": "sudo-log",
        "title": "Kirgandan keyin nima qildi?",
        "section": S7,
        "difficulty": "hard",
        "type": "keyword",
        "keyword": "/tmp/.x/kworkerd",
        "readme": """
            Kirgandan keyin hujumchi sudo orqali bitta dastur ishga tushirgan. sudo
            har bir buyruqni auth.log ga yozadi (COMMAND=).

            Kalit soʻz: oʻsha hisobdan ishga tushirilgan dasturning toʻliq yoʻli.
        """,
        "hints": ["grep 'sudo:' /var/log/lab/auth.log | grep COMMAND"],
    },
    {
        "slug": "service-fail",
        "title": "Xizmat nega ishga tushmadi?",
        "section": S7,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "/etc/radar/tls/server.key",
        "readme": """
            radar xizmati kecha qayta ishga tushirilgandan keyin ishlamayapti.
            /var/log/lab/syslog dan uning xatosini toping.

            Kalit soʻz: xizmat topa olmagan faylning toʻliq yoʻli.
        """,
        "hints": ["grep radar /var/log/lab/syslog | grep -i error"],
    },
    {
        "slug": "oom",
        "title": "OOM killer kimni oʻldirdi?",
        "section": S7,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "java-reporter",
        "readme": """
            Xotira tugaganda yadro OOM killer orqali bitta jarayonni oʻldiradi va
            bu haqda yadro jurnaliga yozadi (dmesg / kern.log).

            /var/log/lab/kern.log dan qaysi jarayon oʻldirilganini toping.
        """,
        "hints": ["grep -i 'killed process' /var/log/lab/kern.log"],
    },
    {
        "slug": "time-window",
        "title": "Aniq vaqtdagi soʻrov",
        "section": S7,
        "difficulty": "easy",
        "type": "keyword",
        "keyword": "/admin/export.php",
        "readme": """
            Monitoring 2026-yil 11-noyabr soat 03:14:07 da shubhali soʻrov
            qayd etdi. /var/log/lab/access.log dan oʻsha soniyadagi soʻrovni toping.

            Kalit soʻz: soʻralgan yoʻl (masalan /index.html).
        """,
        "hints": ["grep '11/Nov/2026:03:14:07' access.log"],
    },
    {
        "slug": "logs-quiz",
        "title": "Jurnallar testi",
        "section": S7,
        "difficulty": "medium",
        "type": "quiz",
        "readme": """
            Jurnal fayllari va vositalari haqida (Debian/Ubuntu).
        """,
        "answers": [
            ("SSH kirishlari va sudo yoziladigan jurnal fayli?", ["/var/log/auth.log", "auth.log"]),
            ("Umumiy tizim xabarlari jurnali?", ["/var/log/syslog", "syslog"]),
            ("Yadro halqa buferini chiqaradigan buyruq?", ["dmesg"]),
            ("systemd jurnalini oʻqiydigan buyruq?", ["journalctl"]),
            ("journalctl da bitta xizmat jurnalini koʻrsatadigan variant?", ["-u"]),
            ("Jurnallarni aylantiradigan (rotatsiya) va siqadigan vosita?", ["logrotate"]),
        ],
    },
    # ---------------- disks ----------------
    {
        "slug": "du",
        "title": "Joyni kim egalladi?",
        "section": S8,
        "difficulty": "easy",
        "type": "keyword",
        "keyword": "thumbnails",
        "readme": """
            data/ ichidagi qaysi papka eng koʻp joy egallagan?
            Kalit soʻz: papka nomi.
        """,
        "hints": ["du -sh data/* | sort -h"],
        "setup": """
            for d in avatars cache exports logs thumbnails uploads; do mkdir -p "$D/data/$d"; done
            for d in avatars cache exports logs uploads; do for i in 1 2 3; do head -c $((RANDOM % 200000 + 50000)) /dev/urandom >"$D/data/$d/f$i"; done; done
            for i in $(seq 1 40); do head -c 60000 /dev/urandom >"$D/data/thumbnails/t$i.jpg"; done
        """,
    },
    {
        "slug": "sparse",
        "title": "Gigant fayl",
        "section": S8,
        "difficulty": "hard",
        "type": "keyword",
        "keyword": "/var/tmp/.cache/core.20261111",
        "readme": """
            Monitoring diskda 1 GB dan katta fayl paydo boʻlganini aytmoqda.
            Butun tizimdan hajmi 1G dan katta faylni toping.

            Qiziq: du uni deyarli 0 deb koʻrsatadi. Nega? (siyrak fayl, sparse)

            Kalit soʻz: faylning toʻliq yoʻli.
        """,
        "hints": ["find / -type f -size +1G 2>/dev/null", "ls -lh va du -h ni solishtiring."],
        "boot": """
            mkdir -p /var/tmp/.cache
            truncate -s 3G /var/tmp/.cache/core.20261111
            chmod 755 /var/tmp/.cache; chmod 644 /var/tmp/.cache/core.20261111
        """,
    },
    {
        "slug": "fdisk",
        "title": "Disk tasviridagi boʻlimlar",
        "section": S8,
        "difficulty": "hard",
        "type": "keyword",
        "keyword": "206848",
        "readme": """
            usb.img bu flesh diskning tasviri (image). Uni ulash (mount) uchun root
            kerak, lekin boʻlimlar jadvalini oddiy foydalanuvchi ham oʻqiy oladi.

            Kalit soʻz: ikkinchi boʻlim boshlanadigan sektor raqami (Start).
        """,
        "hints": ["fdisk -l usb.img", "sfdisk -l usb.img"],
        "boot": """
            if [ ! -f "$D/usb.img" ]; then
              truncate -s 200M "$D/usb.img"
              printf 'label: dos\\nstart=2048, size=204800, type=c\\nstart=206848, type=83\\n' | sfdisk -q "$D/usb.img"
              chown user:user "$D/usb.img"
            fi
        """,
    },
    {
        "slug": "disk-quiz",
        "title": "Disklar testi",
        "section": S8,
        "difficulty": "easy",
        "type": "quiz",
        "readme": """
            Xotira va disk vositalari haqida. Buyruqlarni oʻzingiz sinab koʻring:
            free -h, df -h, du -sh, lsblk.
        """,
        "answers": [
            ("Operativ xotira va swap ni koʻrsatadigan buyruq?", ["free", "free -h"]),
            ("Fayl tizimlaridagi boʻsh joyni koʻrsatadigan buyruq?", ["df", "df -h"]),
            ("Papka egallagan joyni koʻrsatadigan buyruq?", ["du", "du -sh"]),
            ("Hajmlarni K, M, G koʻrinishida chiqaradigan umumiy variant?", ["-h"]),
            ("Blok qurilmalarni daraxt koʻrinishida koʻrsatadigan buyruq?", ["lsblk"]),
            ("Ulangan fayl tizimini ajratadigan buyruq?", ["umount"]),
        ],
    },
]

# ---------------- generated log files ----------------
LOGS = r'''
python3 - <<'PY'
import random
random.seed(77)
out = []
users = ["root", "admin", "test", "oracle", "ubuntu", "postgres", "backup", "git"]
def ts(h, m, s): return f"Nov 11 {h:02d}:{m:02d}:{s:02d}"
for i in range(260):
    ip = random.choice(["198.51.100.23", "192.0.2.14", "198.51.100.90"])
    out.append((i * 7, f"{{}} radar sshd[{1000 + i}]: Failed password for invalid user {random.choice(users)} from {ip} port {40000 + i} ssh2"))
for i in range(620):
    out.append((i * 3 + 1, f"{{}} radar sshd[{3000 + i}]: Failed password for {random.choice(users)} from 203.0.113.77 port {50000 + i} ssh2"))
for i in range(30):
    out.append((i * 61, f"{{}} radar sshd[{6000 + i}]: Accepted publickey for aziz from 10.0.0.{i % 5 + 2} port 5{i:04d} ssh2"))
out.append((1890, "{} radar sshd[7777]: Accepted password for backup from 203.0.113.77 port 51999 ssh2"))
out.append((1950, "{} radar sudo:   backup : TTY=pts/1 ; PWD=/tmp ; USER=root ; COMMAND=/tmp/.x/kworkerd -d"))
out.append((900, "{} radar sudo:     aziz : TTY=pts/0 ; PWD=/home/aziz ; USER=root ; COMMAND=/usr/bin/apt update"))
out.sort()
with open("/var/log/lab/auth.log", "w") as f:
    for t, line in out:
        h, rest = divmod(t, 3600); m, s = divmod(rest, 60)
        f.write(line.format(ts(1 + h, m, s)) + "\n")
sys_lines = []
for i in range(400):
    sys_lines.append(f"Nov 11 0{i % 9}:{i % 60:02d}:00 radar systemd[1]: Started session-{i}.scope - Session {i} of User aziz.")
sys_lines.insert(321, "Nov 11 04:10:02 radar radar[2211]: ERROR tls: open /etc/radar/tls/server.key: no such file or directory")
sys_lines.insert(322, "Nov 11 04:10:02 radar systemd[1]: radar.service: Main process exited, code=exited, status=1/FAILURE")
sys_lines.insert(323, "Nov 11 04:10:02 radar systemd[1]: radar.service: Failed with result 'exit-code'.")
sys_lines.insert(100, "Nov 11 01:00:00 radar nginx[900]: error: client closed connection")
open("/var/log/lab/syslog", "w").write("\n".join(sys_lines) + "\n")
kern = [f"[{i * 3.5:12.6f}] eth0: link up, 1000Mbps" if i % 50 == 0 else f"[{i * 3.5:12.6f}] audit: type=1400 apparmor=\"ALLOWED\" name=\"/tmp/f{i}\"" for i in range(500)]
kern.insert(412, "[ 1442.200100] Out of memory: Killed process 3141 (java-reporter) total-vm:4123456kB, anon-rss:1998000kB, file-rss:0kB, shmem-rss:0kB, UID:1001 pgtables:4200kB oom_score_adj:0")
kern.insert(411, "[ 1442.200000] radar-cache invoked oom-killer: gfp_mask=0x140cca(GFP_HIGHUSER_MOVABLE|__GFP_COMP), order=0, oom_score_adj=0")
open("/var/log/lab/kern.log", "w").write("\n".join(kern) + "\n")
paths = ["/", "/index.php", "/login", "/static/app.css", "/api/stats", "/favicon.ico"]
acc = []
for i in range(5000):
    t = 3 * 3600 + 14 * 60 + 7 - 2500 + i
    if t == 3 * 3600 + 14 * 60 + 7: continue
    h, r = divmod(t, 3600); m, s = divmod(r, 60)
    acc.append(f'10.0.0.{i % 200 + 1} - - [11/Nov/2026:{h:02d}:{m:02d}:{s:02d} +0500] "GET {random.choice(paths)} HTTP/1.1" 200 {random.randint(300, 9000)}')
acc.insert(2500, '45.33.32.156 - - [11/Nov/2026:03:14:07 +0500] "GET /admin/export.php?all=1 HTTP/1.1" 200 884213')
open("/var/log/lab/access.log", "w").write("\n".join(acc) + "\n")
PY
chmod 755 /var/log/lab; chmod 644 /var/log/lab/*
'''
import textwrap  # noqa: E402
PACK["setup"] = textwrap.dedent(PACK["setup"]) + LOGS

SOLVES = {
    "dpkg-l": "./checker \"$(dpkg-query -W -f='${Version}' radar-cli)\"",
    "dpkg-L": './checker "$(cat "$(dpkg -L radar-cli | grep "/\\.[a-z]")")"',
    "dpkg-S": './checker "$(dpkg -S /usr/share/radar-legacy/notes.txt | cut -d: -f1)"',
    "deb-info": "./checker \"$(dpkg -I /opt/lab/debs/radar-agent_1.0_all.deb | grep -o '<[^>]*>' | tr -d '<>')\"",
    "dpkg-i": "sudo dpkg -i /opt/lab/debs/radar-agent_1.0_all.deb >/dev/null && ./verify",
    "dpkg-r": "sudo apt remove -y radar-bloat >/dev/null 2>&1; ./verify",
    "brute-force": "./checker \"$(grep 'Failed password' /var/log/lab/auth.log | grep -oE 'from [0-9.]+' | sort | uniq -c | sort -nr | head -1 | awk '{print $3}')\"",
    "breach": "./checker \"$(grep Accepted /var/log/lab/auth.log | grep 203.0.113.77 | awk '{print $9}')\"",
    "sudo-log": "./checker \"$(grep 'backup : ' /var/log/lab/auth.log | grep -o 'COMMAND=[^ ]*' | cut -d= -f2)\"",
    "service-fail": "./checker \"$(grep 'radar\\[' /var/log/lab/syslog | grep ERROR | grep -o '/etc/[^:]*')\"",
    "oom": "./checker \"$(grep -i 'killed process' /var/log/lab/kern.log | grep -o '([^)]*)' | tr -d '()')\"",
    "time-window": "./checker \"$(grep '11/Nov/2026:03:14:07' /var/log/lab/access.log | awk '{print $7}' | cut -d? -f1)\"",
    "du": "./checker \"$(du -s data/* | sort -n | tail -1 | awk '{print $2}' | xargs basename)\"",
    "sparse": './checker "$(find / -type f -size +1G 2>/dev/null | grep -v ^/proc | head -1)"',
    "fdisk": "./checker \"$(sfdisk -l usb.img | awk '/usb.img2/ {print $2}')\"",
}
