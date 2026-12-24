"""Linux networking tools: ip, hosts, ss, netcat, socat, SSH and SCP (RED-0 09.01-09.07)."""
import hashlib
import textwrap

Q3 = "oy,daromad,xarajat\niyul,1200,800\navgust,1350,820\nsentabr,1500,900\n"
Q3_SHA = hashlib.sha256(Q3.encode()).hexdigest()
SEND = "Radar hisobot: ushbu fayl nc orqali yuborildi.\n" * 20
SEND_SHA = hashlib.sha256(SEND.encode()).hexdigest()

PACK = {
    "name": "net-2-tools",
    "short": "net2",
    "display": "Linux tarmoq vositalari",
    "summary": "ip, /etc/hosts, ss, netcat (TCP, UDP, fayl uzatish, tinglash), socat, SSH paroli va kaliti, sshpass, scp: 18 ta stansiya.",
    "description": """
        Labning ichida haqiqiy tarmoq xizmatlari ishlab turadi. Ularni ss
        bilan toping, netcat bilan ulaning, UDP orqali soʻrov yuboring, fayl
        qabul qiling va yuboring, kelayotgan ulanishni tinglang, socat bilan
        Unix soketga ulaning, SSH ga parol va kalit bilan kiring, scp bilan
        fayl koʻchiring.
    """,
    "source": "Linux Networking and Services I, 01-07 darslar",
    "category": "networking",
    "tags": ["networking", "ss", "netcat", "socat", "ssh", "scp"],
    "packages": ["iproute2", "netcat-openbsd", "socat", "sshpass"],
    "setup": textwrap.dedent(r"""
        id svc-net >/dev/null 2>&1 || useradd -M -s /usr/sbin/nologin svc-net
        mkdir -p /opt/lab/net /var/lib/lab/net
        chown svc-net:svc-net /var/lib/lab/net; chmod 755 /var/lib/lab/net
        # payload served on 9100
        mkdir -p /tmp/pl/delivery; echo "Kalit soʻz: nc_moves_files" >/tmp/pl/delivery/key.txt
        tar -czf /opt/lab/net/payload.tgz -C /tmp/pl delivery; rm -rf /tmp/pl
        chmod 644 /opt/lab/net/payload.tgz
        cat >/opt/lab/net/svc.py <<'PY'
        import os, socket, socketserver, threading, time

        class T(socketserver.ThreadingMixIn, socketserver.TCPServer):
            allow_reuse_address = True
            daemon_threads = True

        def tcp(port, handler, host="127.0.0.1"):
            class H(socketserver.BaseRequestHandler):
                def handle(self):
                    try:
                        handler(self.request)
                    except OSError:
                        pass
            s = T((host, port), H)
            threading.Thread(target=s.serve_forever, daemon=True).start()

        tcp(2323, lambda c: c.sendall("Radar xizmat porti v2.3\nKalit soʻz: banners_talk_first\n".encode()))
        tcp(47213, lambda c: c.sendall("Yashirin xizmat. Kalit soʻz: ss_lists_listeners\n".encode()))

        def send_file(c):
            with open("/opt/lab/net/payload.tgz", "rb") as f:
                c.sendall(f.read())
        tcp(9100, send_file)

        def receive(c):
            c.settimeout(10)
            data = b""
            while len(data) < 1 << 20:
                try:
                    chunk = c.recv(65536)
                except OSError:
                    break
                if not chunk:
                    break
                data += chunk
            tmp = "/var/lib/lab/net/received.tmp"
            with open(tmp, "wb") as f:
                f.write(data)
            os.chmod(tmp, 0o644)
            os.replace(tmp, "/var/lib/lab/net/received")
        tcp(9200, receive)

        def udp():
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.bind(("127.0.0.1", 5005))
            while True:
                data, addr = s.recvfrom(2048)
                if data.strip().lower() == b"ping":
                    s.sendto("pong. Kalit soʻz: udp_has_no_handshake\n".encode(), addr)
                else:
                    s.sendto(b"ping yuboring\n", addr)
        threading.Thread(target=udp, daemon=True).start()

        def unix():
            path = "/run/lab/radar.sock"
            os.makedirs("/run/lab", exist_ok=True)
            if os.path.exists(path):
                os.remove(path)
            class U(socketserver.ThreadingMixIn, socketserver.UnixStreamServer):
                daemon_threads = True
            class H(socketserver.BaseRequestHandler):
                def handle(self):
                    self.request.sendall("Radar boshqaruv soketi. Kalit soʻz: socat_speaks_unix\n".encode())
            s = U(path, H)
            os.chmod(path, 0o666)
            s.serve_forever()
        threading.Thread(target=unix, daemon=True).start()

        def callback():
            while True:
                try:
                    with socket.create_connection(("127.0.0.1", 4444), timeout=2) as c:
                        c.sendall("Salom, men qaytib ulandim. Kalit soʻz: listeners_wait_for_calls\n".encode())
                        time.sleep(1)
                except OSError:
                    pass
                time.sleep(3)
        threading.Thread(target=callback, daemon=True).start()

        while True:
            time.sleep(3600)
        PY
        chmod 644 /opt/lab/net/svc.py
        # SSH accounts
        id analyst >/dev/null 2>&1 || useradd -m -s /bin/bash analyst
        echo 'analyst:Analyst2026!' | chpasswd
        echo "Kalit soʻz: ssh_logs_you_in" >/home/analyst/welcome.txt
        mkdir -p /home/analyst/reports
        printf 'Q3_CONTENT' >/home/analyst/reports/q3.csv
        chown -R analyst:analyst /home/analyst; chmod 700 /home/analyst
        id keyuser >/dev/null 2>&1 || useradd -m -s /bin/bash keyuser
        passwd -l keyuser >/dev/null
        mkdir -p /home/keyuser/.ssh
        ssh-keygen -q -t ed25519 -N '' -C keyuser@radar -f /tmp/keyuser_key
        cp /tmp/keyuser_key.pub /home/keyuser/.ssh/authorized_keys
        echo "Kalit soʻz: keys_beat_passwords" >/home/keyuser/secret.txt
        chown -R keyuser:keyuser /home/keyuser; chmod 700 /home/keyuser /home/keyuser/.ssh; chmod 600 /home/keyuser/.ssh/authorized_keys
    """).replace("Q3_CONTENT", Q3.replace("\n", "\\n")),
}

PACK["boot"] = """
    grep -q vault.radar.lab /etc/hosts || printf '10.50.0.99\\tvault.radar.lab vault\\n' >>/etc/hosts
    mkdir -p /run/lab && chown svc-net:svc-net /run/lab && chmod 755 /run/lab
    setpriv --reuid=svc-net --regid=svc-net --init-groups -- python3 /opt/lab/net/svc.py </dev/null >/dev/null 2>&1 &
"""

S1 = "01 · Asosiy vositalar"
S2 = "02 · Faol ulanishlar"
S4 = "04 · Nomlarni yechish"
S5 = "05 · SSH va SCP"
S6 = "06 · Netcat"
S7 = "07 · Socat"

STATIONS = [
    {
        "slug": "ip-quiz",
        "title": "ip va interfeyslar",
        "section": S1,
        "difficulty": "easy",
        "type": "quiz",
        "readme": """
            Labda ip addr va ip link ni ishga tushirib koʻring.
        """,
        "answers": [
            ("Interfeyslar va IP manzillarni koʻrsatadigan zamonaviy buyruq? (ikki soʻz)", ["ip addr", "ip a", "ip address"]),
            ("Eskirgan, lekin hali uchraydigan muqobil buyruq?", ["ifconfig"]),
            ("Loopback interfeysining IPv4 manzili?", ["127.0.0.1"]),
            ("ip addr chiqishida IPv4 manzil qaysi kalit soʻzdan keyin keladi?", ["inet"]),
            ("ip addr chiqishida MAC manzil qaysi kalit soʻzdan keyin keladi?", ["link/ether"]),
            ("Kompyuter nomini koʻrsatadigan buyruq?", ["hostname"]),
        ],
    },
    {
        "slug": "etc-hosts",
        "title": "/etc/hosts",
        "section": S4,
        "difficulty": "easy",
        "type": "keyword",
        "keyword": "10.50.0.99",
        "readme": """
            vault.radar.lab nomi DNS da yoʻq, lekin bu kompyuterda u baribir
            yechiladi: /etc/hosts DNS dan oldin tekshiriladi.

            Kalit soʻz: vault.radar.lab ning IP manzili.
        """,
        "hints": ["cat /etc/hosts", "getent hosts vault.radar.lab"],
    },
    {
        "slug": "resolve-quiz",
        "title": "Nomlarni yechish tartibi",
        "section": S4,
        "difficulty": "medium",
        "type": "quiz",
        "readme": """
            Linux nomni IP ga qanday aylantiradi.
        """,
        "answers": [
            ("DNS serverlar manzili yoziladigan fayl?", ["/etc/resolv.conf", "resolv.conf"]),
            ("Qoʻlda nom-IP juftliklari yoziladigan fayl?", ["/etc/hosts", "hosts"]),
            ("Qaysi manba birinchi tekshirilishini belgilovchi fayl?", ["/etc/nsswitch.conf", "nsswitch.conf"]),
            ("nsswitch.conf dagi hosts qatorida /etc/hosts ni bildiruvchi soʻz?", ["files"]),
            ("Tizim kutubxonasi orqali nom yechadigan buyruq (getent ...)?", ["getent hosts", "getent"]),
        ],
    },
    {
        "slug": "ss-listen",
        "title": "Kim tinglayapti?",
        "section": S2,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "ss_lists_listeners",
        "readme": """
            Labda bir nechta xizmat 127.0.0.1 da TCP portlarni tinglayapti.
            Ulardan biri 40000 dan yuqori portda yashiringan.

            ss bilan tinglovchi TCP portlarni roʻyxatlang, oʻsha portni toping va
            unga nc bilan ulaning: xizmat kalit soʻzni aytadi.
        """,
        "hints": ["ss -tln", "nc 127.0.0.1 <port>"],
    },
    {
        "slug": "banner",
        "title": "Xizmat banneri",
        "section": S2,
        "difficulty": "easy",
        "type": "keyword",
        "keyword": "banners_talk_first",
        "readme": """
            Koʻp xizmatlar ulanishingiz bilanoq oʻzini tanishtiradi (banner).
            127.0.0.1 dagi 2323-portga ulaning.
        """,
        "hints": ["nc 127.0.0.1 2323"],
    },
    {
        "slug": "ss-states",
        "title": "TCP holatlari",
        "section": S2,
        "difficulty": "medium",
        "type": "quiz",
        "readme": """
            ss va netstat chiqishidagi TCP holatlari.
        """,
        "answers": [
            ("Port ulanishlarni kutib turgan holat?", ["listen"]),
            ("Ulanish faol, maʼlumot almashilmoqda?", ["established", "estab"]),
            ("Ulanish yopilgandan keyin biroz kutib turadigan holat?", ["time_wait", "time-wait", "timewait"]),
            ("SYN yuborildi, javob kutilmoqda (mijoz tomoni)?", ["syn_sent", "syn-sent", "synsent"]),
            ("ss da faqat TCP ni koʻrsatadigan variant?", ["-t"]),
            ("ss da faqat tinglovchi soketlarni koʻrsatadigan variant?", ["-l"]),
            ("ss da jarayon nomini ham koʻrsatadigan variant?", ["-p"]),
        ],
    },
    # ---------------- SSH ----------------
    {
        "slug": "ssh-password",
        "title": "SSH bilan kirish",
        "section": S5,
        "difficulty": "easy",
        "type": "keyword",
        "keyword": "ssh_logs_you_in",
        "readme": """
            Shu kompyuterning oʻzida analyst hisobi bor. Unga SSH orqali kiring:

              foydalanuvchi: analyst
              parol:         Analyst2026!
              xost:          localhost

            Uning uy papkasidagi welcome.txt da kalit soʻz bor. Birinchi
            ulanishda xost kaliti haqida soʻraladi: yes deb javob bering.
        """,
        "hints": ["ssh analyst@localhost", "cat welcome.txt", "exit bilan qayting."],
    },
    {
        "slug": "sshpass",
        "title": "sshpass: bitta buyruq",
        "section": S5,
        "difficulty": "medium",
        "type": "task",
        "readme": """
            Skriptlarda parolni qoʻlda kiritib boʻlmaydi. sshpass parolni SSH ga
            uzatadi (faqat oʻquv maqsadida: haqiqiy hayotda kalit ishlating).

            Topshiriq: sshpass va ssh bilan analyst hisobida hostname va whoami
            buyruqlarini bajaring va natijani shu papkadagi remote.txt ga yozing.
            Natijada ikki qator boʻlishi kerak: xost nomi va analyst.
        """,
        "hints": ["sshpass -p 'Analyst2026!' ssh -o StrictHostKeyChecking=accept-new analyst@localhost 'hostname; whoami' > remote.txt"],
        "check": """
            [ -f remote.txt ] || fail "remote.txt topilmadi."
            [ "$(sed -n 1p remote.txt)" = "$(hostname)" ] || fail "Birinchi qator xost nomi emas."
            [ "$(sed -n 2p remote.txt)" = "analyst" ] || fail "Ikkinchi qator analyst emas (buyruq analyst hisobida bajarilmadimi?)."
        """,
    },
    {
        "slug": "ssh-key",
        "title": "SSH kaliti bilan kirish",
        "section": S5,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "keys_beat_passwords",
        "readme": """
            keyuser hisobiga parol bilan kirib boʻlmaydi: u faqat kalitni qabul
            qiladi. Yopiq kalit shu papkada: id_keyuser

            Kalit bilan kirib, ~/secret.txt ni oʻqing. Agar SSH kalitni rad etsa,
            xabarni diqqat bilan oʻqing: yopiq kalit faylining ruxsatlari juda
            ochiq boʻlsa, SSH undan foydalanmaydi.
        """,
        "hints": ["ssh -i id_keyuser keyuser@localhost", "chmod 600 id_keyuser"],
        "setup": """
            cp /tmp/keyuser_key "$D/id_keyuser"; cp /tmp/keyuser_key.pub "$D/id_keyuser.pub"
            rm -f /tmp/keyuser_key /tmp/keyuser_key.pub
        """,
        "post": """
            chmod 644 "$D/id_keyuser"
        """,
    },
    {
        "slug": "scp",
        "title": "scp bilan fayl olish",
        "section": S5,
        "difficulty": "medium",
        "type": "task",
        "readme": """
            analyst ning uy papkasida reports/q3.csv bor. Uni scp bilan shu
            papkaga q3.csv nomi bilan nusxalang. (Fayl faqat analyst ga ochiq:
            cp ishlamaydi.)
        """,
        "hints": ["scp analyst@localhost:reports/q3.csv ."],
        "check": f"""
            [ -f q3.csv ] || fail "q3.csv topilmadi."
            [ "$(sha256sum <q3.csv | cut -d' ' -f1)" = "{Q3_SHA}" ] || fail "q3.csv analyst dagi fayl bilan bir xil emas."
        """,
    },
    {
        "slug": "ssh-quiz",
        "title": "SSH testi",
        "section": S5,
        "difficulty": "medium",
        "type": "quiz",
        "readme": """
            SSH fayllari va variantlari.
        """,
        "answers": [
            ("SSH server sozlama fayli? (toʻliq yoʻl)", ["/etc/ssh/sshd_config"]),
            ("Serverga kirishga ruxsat berilgan ochiq kalitlar fayli? (~/.ssh/...)", ["authorized_keys", "~/.ssh/authorized_keys"]),
            ("Tanish serverlar xost kalitlari saqlanadigan fayl? (~/.ssh/...)", ["known_hosts", "~/.ssh/known_hosts"]),
            ("ssh da boshqa portni beradigan variant?", ["-p"]),
            ("ssh da yopiq kalit faylini beradigan variant?", ["-i"]),
            ("scp da papkani nusxalash varianti?", ["-r"]),
            ("scp da port qaysi variant bilan beriladi? (ssh dan farqli)", ["-p", "-P"]),
        ],
    },
    # ---------------- netcat ----------------
    {
        "slug": "nc-udp",
        "title": "UDP soʻrov",
        "section": S6,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "udp_has_no_handshake",
        "readme": """
            127.0.0.1 dagi 5005-UDP portda xizmat bor. U "ping" xabarini olsa,
            javob qaytaradi. UDP da ulanish yoʻq: nc ga -u bering va javobni
            kutish uchun -w 1.
        """,
        "hints": ["echo ping | nc -u -w1 127.0.0.1 5005"],
    },
    {
        "slug": "nc-receive",
        "title": "nc bilan fayl qabul qilish",
        "section": S6,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "nc_moves_files",
        "readme": """
            127.0.0.1:9100 ga ulangan har kimga xizmat .tar.gz arxiv yuboradi.
            Uni ekranga emas, faylga yozing, keyin arxivni oching.
        """,
        "hints": ["nc 127.0.0.1 9100 > got.tgz", "tar -xzf got.tgz"],
    },
    {
        "slug": "nc-send",
        "title": "nc bilan fayl yuborish",
        "section": S6,
        "difficulty": "medium",
        "type": "task",
        "readme": """
            127.0.0.1:9200 da qabul qiluvchi xizmat turibdi: ulanib nima yuborsangiz,
            saqlab oladi. Shu papkadagi report.txt ni unga yuboring.

            Yuborib boʻlgach ulanish yopilishi kerak: nc ning -q 1 (yoki -N)
            varianti fayl tugagach ulanishni yopadi.
        """,
        "hints": ["nc -q 1 127.0.0.1 9200 < report.txt", "yoki: nc -N 127.0.0.1 9200 < report.txt"],
        "setup": "printf '" + SEND.replace("\n", "\\n") + "' >\"$D/report.txt\"\n",
        "check": f"""
            f=/var/lib/lab/net/received
            [ -f "$f" ] || fail "Qabul qiluvchi hali hech narsa olmagan."
            [ "$(sha256sum <"$f" | cut -d' ' -f1)" = "{SEND_SHA}" ] || fail "Qabul qilingan maʼlumot report.txt bilan bir xil emas (toʻliq yuborildimi?)."
        """,
    },
    {
        "slug": "nc-listen",
        "title": "Kelayotgan ulanishni kutish",
        "section": S6,
        "difficulty": "hard",
        "type": "keyword",
        "keyword": "listeners_wait_for_calls",
        "readme": """
            Bu safar siz server boʻlasiz. Labdagi bir dastur har 3 soniyada
            127.0.0.1:4444 ga ulanib, xabar qoldirmoqchi boʻladi. Hozir u yerda
            hech kim tinglamayapti.

            nc bilan 4444-portda tinglang va kelgan xabarni oʻqing.
        """,
        "hints": ["nc -lvnp 4444", "-l tinglash, -v batafsil, -n DNS siz, -p port"],
    },
    {
        "slug": "nc-quiz",
        "title": "Netcat testi",
        "section": S6,
        "difficulty": "medium",
        "type": "quiz",
        "readme": """
            Netcat variantlari va bind/reverse tushunchalari.
        """,
        "answers": [
            ("nc da tinglash rejimi varianti?", ["-l"]),
            ("nc da UDP rejimi varianti?", ["-u"]),
            ("nc da port skanerlash (maʼlumot yubormasdan) varianti?", ["-z"]),
            ("Hujumchi nishondagi portga ulanib qobiq oladigan usul? (inglizcha, ikki soʻz)", ["bind shell"]),
            ("Nishon hujumchiga oʻzi ulanadigan usul? (inglizcha, ikki soʻz)", ["reverse shell"]),
            ("Firewall kiruvchi ulanishlarni toʻssa, qaysi biri koʻproq ishlaydi: bind yoki reverse?", ["reverse", "reverse shell"]),
        ],
    },
    # ---------------- socat ----------------
    {
        "slug": "socat-unix",
        "title": "socat: Unix soket",
        "section": S7,
        "difficulty": "hard",
        "type": "keyword",
        "keyword": "socat_speaks_unix",
        "readme": """
            Radar boshqaruv xizmati TCP portda emas, Unix soketda tinglaydi:
            /run/lab/radar.sock (ls -l da birinchi belgi s). nc unga ulana olmaydi,
            socat esa deyarli har qanday ikki "manzil"ni ulay oladi.

            socat bilan soketga ulaning.
        """,
        "hints": ["socat - UNIX-CONNECT:/run/lab/radar.sock"],
    },
    {
        "slug": "socat-forward",
        "title": "socat: port uzatish",
        "section": S7,
        "difficulty": "hard",
        "type": "task",
        "readme": """
            Unix soketdagi xizmatni boshqa vositalar ham ishlatishi uchun uni TCP
            portga chiqaring: socat bilan 127.0.0.1:7777 ni tinglang va har bir
            ulanishni /run/lab/radar.sock ga uzating. socat fonda ishlab tursin,
            keyin ./verify ni ishga tushiring.
        """,
        "hints": ["socat TCP-LISTEN:7777,bind=127.0.0.1,fork,reuseaddr UNIX-CONNECT:/run/lab/radar.sock &"],
        "check": """
            out=$(nc -w 2 127.0.0.1 7777 </dev/null 2>/dev/null)
            echo "$out" | grep -q "Radar boshqaruv soketi" || fail "127.0.0.1:7777 ga ulanganda Unix soketdagi xizmat javob bermadi."
        """,
    },
]

SOLVES = {
    "etc-hosts": "./checker \"$(getent hosts vault.radar.lab | awk '{print $1}')\"",
    "ss-listen": "p=$(ss -tlnH | awk '{print $4}' | awk -F: '$NF > 40000 {print $NF}' | head -1) && ./checker \"$(nc -w2 127.0.0.1 $p </dev/null | sed 's/.*: //')\"",
    "banner": "./checker \"$(nc -w2 127.0.0.1 2323 </dev/null | grep -o 'banners_[a-z_]*')\"",
    "ssh-password": "./checker \"$(sshpass -p 'Analyst2026!' ssh -o StrictHostKeyChecking=accept-new analyst@localhost cat welcome.txt 2>/dev/null | sed 's/.*: //')\"",
    "sshpass": "sshpass -p 'Analyst2026!' ssh -o StrictHostKeyChecking=accept-new analyst@localhost 'hostname; whoami' > remote.txt 2>/dev/null; ./verify",
    "ssh-key": "chmod 600 id_keyuser && ./checker \"$(ssh -i id_keyuser -o StrictHostKeyChecking=accept-new -o BatchMode=yes keyuser@localhost cat secret.txt 2>/dev/null | sed 's/.*: //')\"",
    "scp": "sshpass -p 'Analyst2026!' scp -o StrictHostKeyChecking=accept-new analyst@localhost:reports/q3.csv . 2>/dev/null; ./verify",
    "nc-udp": "./checker \"$(echo ping | nc -u -w1 127.0.0.1 5005 | sed 's/.*: //')\"",
    "nc-receive": "nc -w3 127.0.0.1 9100 > got.tgz; tar -xzf got.tgz && ./checker \"$(sed 's/.*: //' delivery/key.txt)\"",
    "nc-send": "nc -q 1 127.0.0.1 9200 < report.txt; sleep 1; ./verify",
    "nc-listen": "./checker \"$(timeout 10 nc -lnp 4444 2>/dev/null | head -1 | sed 's/.*: //')\"",
    "socat-unix": "./checker \"$(socat - UNIX-CONNECT:/run/lab/radar.sock </dev/null | sed 's/.*: //')\"",
    "socat-forward": "(socat TCP-LISTEN:7777,bind=127.0.0.1,fork,reuseaddr UNIX-CONNECT:/run/lab/radar.sock &) ; sleep 1; ./verify",
}
