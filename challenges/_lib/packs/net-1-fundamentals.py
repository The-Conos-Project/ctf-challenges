"""Networking fundamentals: models, protocols, subnetting and packet analysis (RED-0 05)."""

PACK = {
    "name": "net-1-fundamentals",
    "short": "net1",
    "display": "Tarmoq asoslari · paketlar tahlili",
    "summary": "OSI va TCP/IP, protokollar va portlar, subnetting, tcpdump bilan pcap tahlili, ARP spoofing, marshrutlash, NAT: 22 ta stansiya.",
    "description": """
        Tarmoq qanday ishlashini nazariya va real trafik orqali oʻrganing.
        OSI va TCP/IP modellari, Ethernet, IP, TCP va UDP, portlar, CIDR va
        subnetting. Soʻng tayyor .pcap fayllarni tcpdump bilan tahlil qiling:
        DNS soʻrovlari, ochiq matnli HTTP va FTP parollari, port skanerlash,
        TCP oqimini tiklash, ARP spoofing va filtrlangan pcap yozish.
    """,
    "source": "Networking Fundamentals moduli, 01-07 darslar",
    "category": "networking",
    "tags": ["networking", "osi", "tcp-ip", "subnetting", "tcpdump", "pcap"],
    "packages": ["tcpdump", "ipcalc", "python3-scapy"],
}

S1 = "01-02 · OSI va TCP/IP modellari"
S3 = "03 · Protokollar va manzillar"
S4 = "04-05 · Paketlar tahlili"
S6 = "06-07 · ARP, marshrutlash, NAT"

PCAP = r'''
python3 - "$D" <<'PY'
import sys, random
from scapy.all import Ether, IP, TCP, UDP, DNS, DNSQR, DNSRR, ARP, Raw, wrpcap
random.seed(5)
D = sys.argv[1]
C, S = "10.10.0.5", "10.10.0.80"

def tcp_session(cli, srv, sport, dport, msgs, base=0.0):
    """msgs: list of (from_client: bool, payload bytes). Returns packets with a handshake."""
    pk, cs, ss, t = [], 1000, 5000, base
    def add(p):
        nonlocal t
        p.time = t; t += 0.01; pk.append(p)
    add(IP(src=cli, dst=srv) / TCP(sport=sport, dport=dport, flags="S", seq=cs))
    add(IP(src=srv, dst=cli) / TCP(sport=dport, dport=sport, flags="SA", seq=ss, ack=cs + 1))
    cs += 1; ss += 1
    add(IP(src=cli, dst=srv) / TCP(sport=sport, dport=dport, flags="A", seq=cs, ack=ss))
    for fc, data in msgs:
        if fc:
            add(IP(src=cli, dst=srv) / TCP(sport=sport, dport=dport, flags="PA", seq=cs, ack=ss) / Raw(data)); cs += len(data)
        else:
            add(IP(src=srv, dst=cli) / TCP(sport=dport, dport=sport, flags="PA", seq=ss, ack=cs) / Raw(data)); ss += len(data)
    add(IP(src=cli, dst=srv) / TCP(sport=sport, dport=dport, flags="FA", seq=cs, ack=ss))
    return pk

def noise(n, base=0.0):
    out = []
    for i in range(n):
        p = IP(src=f"10.10.0.{random.randint(2, 60)}", dst=random.choice(["10.10.0.80", "10.10.0.1", "10.10.0.53"])) / TCP(sport=random.randint(30000, 60000), dport=random.choice([80, 22, 3306]), flags="A")
        p.time = base + i * 0.05; out.append(p)
    return out

# 1. count packets to 443 (exactly 37)
pk = noise(300)
for i in range(37):
    p = IP(src="10.10.0.7", dst="93.184.216.34") / TCP(sport=40000 + i, dport=443, flags="S"); p.time = 20 + i * 0.1; pk.append(p)
for i in range(12):
    p = IP(src="93.184.216.34", dst="10.10.0.7") / TCP(sport=443, dport=40000 + i, flags="SA"); p.time = 21 + i * 0.1; pk.append(p)
wrpcap(f"{D}/count.pcap", sorted(pk, key=lambda p: p.time))

# 2. DNS: the one TXT lookup
pk = []
for i, name in enumerate(["conos.uz", "google.com", "github.com", "cdn.radar.uz", "mail.radar.uz", "api.github.com"]):
    q = IP(src=C, dst="10.10.0.53") / UDP(sport=50000 + i, dport=53) / DNS(id=i, rd=1, qd=DNSQR(qname=name, qtype="A"))
    r = IP(src="10.10.0.53", dst=C) / UDP(sport=53, dport=50000 + i) / DNS(id=i, qr=1, qd=DNSQR(qname=name), an=DNSRR(rrname=name, rdata=f"10.0.0.{i + 1}"))
    q.time, r.time = i, i + 0.01; pk += [q, r]
q = IP(src=C, dst="10.10.0.53") / UDP(sport=51111, dport=53) / DNS(id=99, rd=1, qd=DNSQR(qname="exfil-dns-tunnel.radar-c2.example", qtype="TXT"))
q.time = 3.5; pk.append(q)
wrpcap(f"{D}/dns.pcap", sorted(pk, key=lambda p: p.time))

# 3. HTTP POST login
body = b"username=admin&password=cleartext_is_dangerous"
req = (b"POST /login HTTP/1.1\r\nHost: radar.local\r\nContent-Type: application/x-www-form-urlencoded\r\nContent-Length: "
       + str(len(body)).encode() + b"\r\n\r\n" + body)
pk = noise(120) + tcp_session(C, S, 41000, 80, [(True, req), (False, b"HTTP/1.1 302 Found\r\nLocation: /panel\r\n\r\n")], base=3)
wrpcap(f"{D}/http-login.pcap", sorted(pk, key=lambda p: p.time))

# 4. HTTP Basic auth
import base64
tok = base64.b64encode(b"ops:Basic_Is_Just_Base64").decode()
req = f"GET /admin/ HTTP/1.1\r\nHost: radar.local\r\nAuthorization: Basic {tok}\r\n\r\n".encode()
pk = noise(80) + tcp_session(C, S, 42000, 80, [(True, req), (False, b"HTTP/1.1 200 OK\r\nContent-Length: 2\r\n\r\nok")], base=2)
wrpcap(f"{D}/basic-auth.pcap", sorted(pk, key=lambda p: p.time))

# 5. FTP login
msgs = [(False, b"220 Radar FTP ready\r\n"), (True, b"USER backup\r\n"), (False, b"331 Password required\r\n"),
        (True, b"PASS ftp_sends_plaintext\r\n"), (False, b"230 Login successful\r\n"), (True, b"RETR db.sql\r\n"), (False, b"150 Opening\r\n"), (True, b"QUIT\r\n")]
pk = noise(60) + tcp_session(C, "10.10.0.21", 43000, 21, msgs, base=1)
wrpcap(f"{D}/ftp.pcap", sorted(pk, key=lambda p: p.time))

# 6. SYN scan from one host
pk = noise(200)
for i, port in enumerate(random.sample(range(1, 1025), 300)):
    p = IP(src="10.10.0.66", dst=S) / TCP(sport=61000, dport=port, flags="S"); p.time = 5 + i * 0.002; pk.append(p)
for i in range(5):
    p = IP(src="10.10.0.12", dst=S) / TCP(sport=45000 + i, dport=80, flags="S"); p.time = 6 + i; pk.append(p)
wrpcap(f"{D}/scan.pcap", sorted(pk, key=lambda p: p.time))

# 7. TCP stream: message split across packets
msgs = [(False, b"Radar chat v1\r\n"), (True, b"salom, kalit kerak\r\n"), (False, b"mana: tcp_"), (False, b"streams_"), (False, b"reassemble\r\n"), (True, b"rahmat\r\n")]
pk = noise(50) + tcp_session("10.10.0.9", S, 44000, 7000, msgs, base=2)
wrpcap(f"{D}/stream.pcap", sorted(pk, key=lambda p: p.time))

# 8. mixed traffic for the filter task: 23 DNS packets among others
pk = noise(400)
for i in range(23):
    p = IP(src=C, dst="10.10.0.53") / UDP(sport=52000 + i, dport=53) / DNS(id=i, rd=1, qd=DNSQR(qname=f"h{i}.radar.uz")); p.time = i * 0.7; pk.append(p)
for i in range(15):
    p = IP(src=C, dst="10.10.0.123") / UDP(sport=123, dport=123) / Raw(b"\x1b" + b"\0" * 47); p.time = i * 0.9; pk.append(p)
wrpcap(f"{D}/mixed.pcap", sorted(pk, key=lambda p: p.time))

# 9. ARP spoofing: two MACs claim the gateway
pk = []
real, evil = "52:54:00:12:34:01", "de:ad:be:ef:13:37"
for i in range(10):
    for ip, mac in [("192.168.1.1", real), ("192.168.1.20", "52:54:00:aa:00:20"), ("192.168.1.30", "52:54:00:aa:00:30")]:
        p = Ether(src=mac, dst="ff:ff:ff:ff:ff:ff") / ARP(op=2, psrc=ip, hwsrc=mac, pdst="192.168.1.255"); p.time = i * 3 + len(pk) * 0.01; pk.append(p)
for i in range(25):
    p = Ether(src=evil, dst="52:54:00:aa:00:20") / ARP(op=2, psrc="192.168.1.1", hwsrc=evil, pdst="192.168.1.20", hwdst="52:54:00:aa:00:20"); p.time = 15 + i * 0.5; pk.append(p)
wrpcap(f"{D}/arp.pcap", sorted(pk, key=lambda p: p.time))
PY
'''

STATIONS = [
    {
        "slug": "osi",
        "title": "OSI modeli",
        "section": S1,
        "difficulty": "easy",
        "type": "quiz",
        "readme": """
            OSI ning yetti qatlami. Javob qatlam nomi (inglizcha) yoki raqami.
        """,
        "answers": [
            ("OSI da nechta qatlam bor?", ["7"]),
            ("1-qatlam nomi?", ["physical", "fizik"]),
            ("MAC manzillar qaysi qatlamda ishlaydi? (raqam)", ["2"]),
            ("IP manzillar va marshrutlash qaysi qatlamda? (raqam)", ["3"]),
            ("TCP va UDP qaysi qatlamda? (raqam)", ["4"]),
            ("HTTP, DNS, FTP qaysi qatlamda? (raqam)", ["7"]),
            ("Har bir qatlam maʼlumotga oʻz sarlavhasini qoʻshishi nima deb ataladi? (inglizcha)", ["encapsulation", "inkapsulyatsiya"]),
        ],
    },
    {
        "slug": "tcpip",
        "title": "TCP/IP modeli",
        "section": S1,
        "difficulty": "easy",
        "type": "quiz",
        "readme": """
            TCP/IP modeli va uning OSI bilan aloqasi.
        """,
        "answers": [
            ("TCP/IP modelida nechta qatlam bor?", ["4"]),
            ("TCP/IP ning eng yuqori qatlami OSI ning 5, 6, 7 qatlamlarini birlashtiradi. Uning nomi?", ["application", "ilova"]),
            ("TCP/IP da IP ishlaydigan qatlam nomi?", ["internet"]),
            ("TCP/IP ning eng pastki qatlami nomi? (inglizcha, ikki soʻz yoki link)", ["link", "network access", "network interface"]),
            ("Transport qatlamidagi maʼlumot birligi TCP da nima deb ataladi?", ["segment"]),
            ("3-qatlamdagi maʼlumot birligi nima deb ataladi?", ["packet", "paket"]),
            ("2-qatlamdagi maʼlumot birligi nima deb ataladi?", ["frame", "kadr"]),
        ],
    },
    {
        "slug": "ports",
        "title": "Mashhur portlar",
        "section": S3,
        "difficulty": "easy",
        "type": "quiz",
        "readme": """
            Xizmatlarning standart portlari. Kerak boʻlsa: grep -w ssh /etc/services
        """,
        "answers": [
            ("SSH porti?", ["22"]),
            ("DNS porti?", ["53"]),
            ("HTTP porti?", ["80"]),
            ("HTTPS porti?", ["443"]),
            ("FTP boshqaruv porti?", ["21"]),
            ("SMTP porti?", ["25"]),
            ("MySQL porti?", ["3306"]),
            ("RDP porti?", ["3389"]),
        ],
    },
    {
        "slug": "tcp-udp",
        "title": "TCP va UDP",
        "section": S3,
        "difficulty": "medium",
        "type": "quiz",
        "readme": """
            Transport protokollari va TCP ulanishi.
        """,
        "answers": [
            ("Ulanish oʻrnatadigan va yetkazishni kafolatlaydigan protokol?", ["tcp"]),
            ("Ulanishsiz, tezkor, kafolatsiz protokol?", ["udp"]),
            ("TCP uch tomonlama qoʻl siqishning birinchi paketi qaysi bayroqli?", ["syn"]),
            ("Ikkinchi paket qaysi bayroqlar bilan? (masalan ABC-XYZ)", ["syn-ack", "syn ack", "synack", "syn,ack"]),
            ("Uchinchi paket qaysi bayroq bilan?", ["ack"]),
            ("Ulanishni keskin uzadigan bayroq?", ["rst"]),
            ("Ulanishni tartibli yopadigan bayroq?", ["fin"]),
        ],
    },
    {
        "slug": "subnet",
        "title": "Subnetting",
        "section": S3,
        "difficulty": "hard",
        "type": "quiz",
        "readme": """
            CIDR hisob-kitoblari. Labda ipcalc bor:  ipcalc 192.168.10.77/26
            Lekin avval oʻzingiz hisoblab koʻring.
        """,
        "answers": [
            ("/24 tarmoqda nechta foydalaniladigan host manzili bor?", ["254"]),
            ("/26 niqobi (mask) nuqtali koʻrinishda?", ["255.255.255.192"]),
            ("192.168.10.77/26 qaysi tarmoqqa tegishli? (tarmoq manzili)", ["192.168.10.64"]),
            ("192.168.10.77/26 ning broadcast manzili?", ["192.168.10.127"]),
            ("/20 niqobi nuqtali koʻrinishda?", ["255.255.240.0"]),
            ("10.0.0.0/8 qaysi turdagi manzil: public yoki private?", ["private", "xususiy"]),
            ("127.0.0.1 qanday manzil? (inglizcha, bitta soʻz)", ["loopback"]),
        ],
    },
    {
        "slug": "ipcalc",
        "title": "Tarmoq chegaralari",
        "section": S3,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "172.16.47.254",
        "readme": """
            Ofis tarmogʻi: 172.16.40.0/21. Bu tarmoqdagi oxirgi foydalaniladigan
            host manzili qaysi? (broadcast emas)

            Kalit soʻz: oʻsha manzil.
        """,
        "hints": ["ipcalc 172.16.40.0/21", "HostMax qatori"],
    },
    # ---------------- packets ----------------
    {
        "slug": "pcap-count",
        "title": "tcpdump: paketlarni sanash",
        "section": S4,
        "difficulty": "easy",
        "type": "keyword",
        "keyword": "37",
        "readme": """
            count.pcap da ushlangan trafik bor. 443-portga (manzil porti) nechta
            paket yuborilgan?

            tcpdump -r fayl o‘qiydi, filtr oxiriga yoziladi. -n nomlarni yechmaydi.
        """,
        "hints": ["tcpdump -nr count.pcap 'dst port 443' | wc -l"],
    },
    {
        "slug": "pcap-dns",
        "title": "Shubhali DNS soʻrovi",
        "section": S4,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "exfil-dns-tunnel.radar-c2.example",
        "readme": """
            dns.pcap dagi DNS soʻrovlaridan bittasi A emas, TXT yozuv soʻragan va
            javob olmagan. Bunday soʻrovlar koʻpincha DNS orqali maʼlumot chiqarishda
            ishlatiladi.

            Kalit soʻz: oʻsha domen nomi (oxiridagi nuqtasiz).
        """,
        "hints": ["tcpdump -nr dns.pcap port 53", "TXT? yozuvini qidiring."],
    },
    {
        "slug": "pcap-http",
        "title": "Ochiq matnli HTTP login",
        "section": S4,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "cleartext_is_dangerous",
        "readme": """
            http-login.pcap da kimdir HTTPS siz saytga kirgan. HTTP shifrlanmaydi:
            parol tarmoqda ochiq ketadi.

            Kalit soʻz: parol. -A paket mazmunini ASCII da koʻrsatadi.
        """,
        "hints": ["tcpdump -nr http-login.pcap -A 'tcp port 80' | grep -a password"],
    },
    {
        "slug": "pcap-basic",
        "title": "HTTP Basic autentifikatsiya",
        "section": S4,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "Basic_Is_Just_Base64",
        "readme": """
            basic-auth.pcap da admin panelga Basic autentifikatsiya bilan kirilgan.
            Authorization sarlavhasidagi qiymat shifr emas, Base64.

            Kalit soʻz: parol (foydalanuvchi:parol juftligidagi ikkinchi qism).
        """,
        "hints": ["tcpdump -nr basic-auth.pcap -A | grep -a Authorization", "echo ... | base64 -d"],
    },
    {
        "slug": "pcap-ftp",
        "title": "FTP paroli",
        "section": S4,
        "difficulty": "easy",
        "type": "keyword",
        "keyword": "ftp_sends_plaintext",
        "readme": """
            ftp.pcap da FTP sessiyasi bor. FTP ham hamma narsani ochiq matnda
            yuboradi. Kalit soʻz: PASS buyrugʻi bilan yuborilgan parol.
        """,
        "hints": ["tcpdump -nr ftp.pcap -A port 21 | grep -a -E 'USER|PASS'"],
    },
    {
        "slug": "pcap-scan",
        "title": "Port skanerlash",
        "section": S4,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "10.10.0.66",
        "readme": """
            scan.pcap da bitta xost serverning yuzlab portiga SYN paket yuborgan:
            bu port skanerlash. Kalit soʻz: skanerlovchi IP.
        """,
        "hints": ["tcpdump -nr scan.pcap 'tcp[tcpflags] == tcp-syn' | awk '{print $3}' | cut -d. -f1-4 | sort | uniq -c | sort -nr"],
    },
    {
        "slug": "pcap-stream",
        "title": "TCP oqimini tiklash",
        "section": S4,
        "difficulty": "hard",
        "type": "keyword",
        "keyword": "tcp_streams_reassemble",
        "readme": """
            stream.pcap da 7000-portdagi chat bor. Server kalit soʻzni bir nechta
            paketga boʻlib yuborgan. Oqimdagi paketlar mazmunini ketma-ket oʻqib,
            boʻlaklarni birlashtiring (boʻshliqsiz).
        """,
        "hints": ["tcpdump -nr stream.pcap -A 'tcp port 7000 and src port 7000'"],
    },
    {
        "slug": "pcap-filter",
        "title": "Filtrlangan pcap yozish",
        "section": S4,
        "difficulty": "medium",
        "type": "task",
        "readme": """
            mixed.pcap da turli trafik bor. Faqat DNS paketlarini (UDP 53-port)
            dns-only.pcap fayliga yozing.

            tcpdump -r oʻqiydi, -w yozadi.
        """,
        "hints": ["tcpdump -nr mixed.pcap -w dns-only.pcap 'udp port 53'"],
        "check": """
            [ -f dns-only.pcap ] || fail "dns-only.pcap topilmadi."
            total=$(tcpdump -nr dns-only.pcap 2>/dev/null | wc -l)
            dns=$(tcpdump -nr dns-only.pcap 'udp port 53' 2>/dev/null | wc -l)
            [ "$total" -eq 23 ] && [ "$dns" -eq 23 ] || fail "dns-only.pcap da 23 ta DNS paketi va boshqa hech narsa boʻlmasligi kerak (hozir: jami $total, DNS $dns)."
        """,
    },
    {
        "slug": "tcpdump-quiz",
        "title": "tcpdump testi",
        "section": S4,
        "difficulty": "medium",
        "type": "quiz",
        "readme": """
            tcpdump variantlari va filtrlari.
        """,
        "answers": [
            ("pcap fayldan oʻqish varianti?", ["-r"]),
            ("Ushlangan paketlarni faylga yozish varianti?", ["-w"]),
            ("Interfeysni tanlash varianti?", ["-i"]),
            ("IP va portlarni nomga aylantirmaslik varianti?", ["-n"]),
            ("Paket mazmunini ASCII da koʻrsatish varianti?", ["-a", "-A"]),
            ("Faqat 10.0.0.5 xostga tegishli trafik filtri? (ikki soʻz)", ["host 10.0.0.5"]),
            ("Loopback interfeysi nomi Linux da?", ["lo"]),
        ],
    },
    # ---------------- ARP / routing / NAT ----------------
    {
        "slug": "arp-spoof",
        "title": "ARP spoofing",
        "section": S6,
        "difficulty": "hard",
        "type": "keyword",
        "keyword": "de:ad:be:ef:13:37",
        "readme": """
            arp.pcap da ARP javoblari bor. Odatda har bir IP ga bitta MAC mos
            keladi. Bu yerda esa shlyuz (192.168.1.1) uchun ikkita turli MAC javob
            bergan: biri soxta va trafikni oʻziga burmoqchi.

            Haqiqiy shlyuz oʻzini vaqti-vaqti bilan eʼlon qiladi, hujumchi esa
            qurbonga soxta javoblarni tinimsiz yuboradi. Kalit soʻz: soxta MAC manzil.
        """,
        "hints": ["tcpdump -enr arp.pcap arp", "grep '192.168.1.1 is-at'"],
    },
    {
        "slug": "routing",
        "title": "Marshrutlash jadvali",
        "section": S6,
        "difficulty": "hard",
        "type": "quiz",
        "readme": """
            routes.txt da serverning marshrutlash jadvali (ip route chiqishi) bor.
            Eng uzun mos prefiks (longest prefix match) qoidasi boʻyicha har bir
            manzil qaysi shlyuz orqali ketadi? Shlyuz kerak boʻlmasa (toʻgʻridan
            toʻgʻri ulangan tarmoq) interfeys nomini yozing.

            cat routes.txt
        """,
        "setup": """
            cat >"$D/routes.txt" <<'R'
            default via 203.0.113.1 dev eth0
            10.0.0.0/8 via 10.255.0.1 dev eth1
            10.20.0.0/16 via 10.20.255.1 dev eth1
            10.20.5.0/24 dev eth2 proto kernel scope link src 10.20.5.10
            192.168.50.0/24 via 192.168.1.254 dev eth3
            R
        """,
        "answers": [
            ("8.8.8.8 qaysi shlyuz orqali?", ["203.0.113.1"]),
            ("10.3.4.5 qaysi shlyuz orqali?", ["10.255.0.1"]),
            ("10.20.9.9 qaysi shlyuz orqali?", ["10.20.255.1"]),
            ("10.20.5.77 ga qaysi interfeys orqali toʻgʻridan-toʻgʻri?", ["eth2"]),
            ("192.168.50.10 qaysi shlyuz orqali?", ["192.168.1.254"]),
            ("Linux da marshrutlash jadvalini koʻrsatadigan zamonaviy buyruq?", ["ip route", "ip r"]),
        ],
    },
    {
        "slug": "net-tech-quiz",
        "title": "ARP, NAT, VPN, firewall",
        "section": S6,
        "difficulty": "medium",
        "type": "quiz",
        "readme": """
            Foydali tarmoq texnologiyalari.
        """,
        "answers": [
            ("IP manzilni MAC manzilga aylantiruvchi protokol?", ["arp"]),
            ("Linux da ARP jadvalini koʻrsatadigan zamonaviy buyruq?", ["ip neigh", "ip n", "ip neighbor", "ip neighbour"]),
            ("Koʻp ichki qurilmalarning bitta tashqi IP dan chiqishi nima deb ataladi? (3 harf)", ["nat", "pat"]),
            ("Ochiq tarmoq ustidan shifrlangan tunnel? (3 harf)", ["vpn"]),
            ("Trafikni qoidalar asosida oʻtkazuvchi yoki toʻsuvchi tizim?", ["firewall", "fayervol", "brandmauer"]),
            ("Linux yadrosidagi paket filtrlash tizimi nomi?", ["netfilter"]),
        ],
    },
]

# Build the pcaps into the pcap station directories (they share one generator).
_PCAP_STATIONS = {
    "pcap-count": "count.pcap", "pcap-dns": "dns.pcap", "pcap-http": "http-login.pcap",
    "pcap-basic": "basic-auth.pcap", "pcap-ftp": "ftp.pcap", "pcap-scan": "scan.pcap",
    "pcap-stream": "stream.pcap", "pcap-filter": "mixed.pcap", "arp-spoof": "arp.pcap",
}
PACK["setup"] = 'mkdir -p /tmp/pcaps\nD=/tmp/pcaps\n' + PCAP
for _st in STATIONS:
    if _st["slug"] in _PCAP_STATIONS:
        _st["setup"] = f'cp /tmp/pcaps/{_PCAP_STATIONS[_st["slug"]]} "$D/"\n' + _st.get("setup", "")
PACK["post"] = "rm -rf /tmp/pcaps"

SOLVES = {
    "ipcalc": "./checker \"$(ipcalc -nb 172.16.40.0/21 | awk '/HostMax/ {print $2}')\"",
    "pcap-count": "./checker \"$(tcpdump -nr count.pcap 'dst port 443' 2>/dev/null | wc -l)\"",
    "pcap-dns": "./checker \"$(tcpdump -nr dns.pcap 2>/dev/null | grep -a -o 'TXT? [^ ]*' | awk '{print $2}' | sed 's/\\.$//')\"",
    "pcap-http": "./checker \"$(tcpdump -nr http-login.pcap -A 'tcp port 80' 2>/dev/null | grep -a -o 'password=[a-z_]*' | cut -d= -f2)\"",
    "pcap-basic": "./checker \"$(tcpdump -nr basic-auth.pcap -A 2>/dev/null | grep -a -o 'Basic [A-Za-z0-9+/=]*' | awk '{print $2}' | base64 -d | cut -d: -f2)\"",
    "pcap-ftp": "./checker \"$(tcpdump -nr ftp.pcap -A 2>/dev/null | grep -a -o 'PASS [a-z_]*' | awk '{print $2}' | head -1)\"",
    "pcap-scan": "./checker \"$(tcpdump -nr scan.pcap 'tcp[tcpflags] == tcp-syn' 2>/dev/null | awk '{print $3}' | cut -d. -f1-4 | sort | uniq -c | sort -nr | head -1 | awk '{print $2}')\"",
    "pcap-stream": "./checker \"$(tcpdump -nr stream.pcap -A 'src port 7000' 2>/dev/null | grep -a -oE '(mana: )?(tcp_|streams_|reassemble)' | sed 's/mana: //' | tr -d '\\n')\"",
    "pcap-filter": "tcpdump -nr mixed.pcap -w dns-only.pcap 'udp port 53' 2>/dev/null && ./verify",
    "arp-spoof": "./checker \"$(tcpdump -enr arp.pcap arp 2>/dev/null | grep -a -o '192.168.1.1 is-at [0-9a-f:]*' | awk '{print $3}' | sort | uniq -c | sort -n | tail -1 | awk '{print $2}')\"",
}
