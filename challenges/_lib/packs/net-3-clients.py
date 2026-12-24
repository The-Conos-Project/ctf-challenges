"""Network clients: curl and wget, DNS with dig/host/nslookup, FTP (RED-0 09.08-09.10)."""
import hashlib
import textwrap

DATA = "id,host,status\n" + "".join(f"{i},srv{i:02d}.radar.lab,{'up' if i % 7 else 'down'}\n" for i in range(1, 41))
DATA_SHA = hashlib.sha256(DATA.encode()).hexdigest()
UPLOAD = "Haftalik hisobot\n" + "qator\n" * 30
UPLOAD_SHA = hashlib.sha256(UPLOAD.encode()).hexdigest()

PACK = {
    "name": "net-3-clients",
    "short": "net3",
    "display": "Tarmoq mijozlari: HTTP, DNS, FTP",
    "summary": "curl va wget (sarlavhalar, POST, cookie, redirect, Basic auth, yuklab olish, nusxalash), dig, host va nslookup bilan DNS yozuvlari, FTP: 24 ta stansiya.",
    "description": """
        Labda haqiqiy veb server, DNS server va FTP server ishlab turadi.
        curl bilan sarlavha, User-Agent, POST, cookie va yoʻnaltirishlarni
        boshqaring, wget bilan fayl va sayt yuklab oling. dig bilan A, TXT,
        MX, CNAME va PTR yozuvlarini soʻrang. FTP ga anonim va parol bilan
        kiring, fayl yuklab oling va yuklang.
    """,
    "source": "Linux Networking and Services I, 08-10 darslar",
    "category": "networking",
    "tags": ["networking", "http", "curl", "wget", "dns", "dig", "ftp"],
    "packages": ["curl", "wget", "dnsutils", "dnsmasq-base", "python3-pyftpdlib", "ftp"],
    "setup": textwrap.dedent(r"""
        id svc-net >/dev/null 2>&1 || useradd -M -s /usr/sbin/nologin svc-net
        mkdir -p /opt/lab/net/site
        printf 'DATA_CSV' >/opt/lab/net/data.csv
        for p in index about contact; do
          printf '<html><body><h1>%s</h1><a href="index.html">bosh</a> <a href="about.html">haqida</a> <a href="contact.html">aloqa</a></body></html>\n' "$p" >/opt/lab/net/site/$p.html
        done
        cat >/opt/lab/net/web.py <<'PY'
        import base64, http.server, json, socketserver
        DATA = open("/opt/lab/net/data.csv", "rb").read()
        SITE = "/opt/lab/net/site"

        class H(http.server.BaseHTTPRequestHandler):
            server_version = "RadarWeb/1.0"
            def log_message(self, *a): pass
            def out(self, code, body, ctype="text/plain; charset=utf-8", headers=None):
                b = body if isinstance(body, bytes) else body.encode()
                self.send_response(code)
                self.send_header("Content-Type", ctype)
                self.send_header("Content-Length", str(len(b)))
                for k, v in (headers or {}).items():
                    self.send_header(k, v)
                self.end_headers()
                if self.command != "HEAD":
                    self.wfile.write(b)
            def form(self):
                n = int(self.headers.get("Content-Length") or 0)
                raw = self.rfile.read(n).decode(errors="replace")
                return dict(p.split("=", 1) for p in raw.split("&") if "=" in p)
            def do_HEAD(self): self.do_GET()
            def do_GET(self):
                p = self.path.split("?")[0]
                if p == "/":
                    return self.out(200, "<html><body><h1>Radar</h1><p>Kalit soʻz: curl_fetches_pages</p></body></html>\n", "text/html; charset=utf-8")
                if p == "/robots.txt":
                    return self.out(200, "User-agent: *\nDisallow: /backup-panel-7f2/\n")
                if p == "/backup-panel-7f2/":
                    return self.out(200, "Yashirin panel. Kalit soʻz: robots_txt_reveals_paths\n")
                if p == "/headers":
                    return self.out(200, "Sarlavhalarga qarang.\n", headers={"X-Radar-Secret": "response_headers_matter"})
                if p == "/api/key":
                    if self.headers.get("X-Lab-Token") == "radar-123":
                        return self.out(200, "Kalit soʻz: custom_headers_unlock\n")
                    return self.out(403, "403: X-Lab-Token sarlavhasi kerak\n")
                if p == "/bot":
                    if self.headers.get("User-Agent") == "RadarBot/1.0":
                        return self.out(200, "Salom, RadarBot. Kalit soʻz: user_agent_is_just_a_header\n")
                    return self.out(403, "Bu sahifa faqat RadarBot/1.0 uchun. Siz: %s\n" % self.headers.get("User-Agent"))
                if p == "/panel":
                    if "session=radar-s3ss10n" in (self.headers.get("Cookie") or ""):
                        return self.out(200, "Panel. Kalit soʻz: cookies_keep_you_logged_in\n")
                    return self.out(401, "Avval /session-login ga POST qiling.\n")
                if p == "/go":
                    return self.out(302, "", headers={"Location": "/step2"})
                if p == "/step2":
                    return self.out(301, "", headers={"Location": "/final"})
                if p == "/final":
                    return self.out(200, "Yetib keldingiz. Kalit soʻz: follow_the_redirects\n")
                if p == "/admin":
                    want = "Basic " + base64.b64encode(b"ops:Ops-Pass-77").decode()
                    if self.headers.get("Authorization") == want:
                        return self.out(200, "Admin. Kalit soʻz: basic_auth_with_curl\n")
                    return self.out(401, "Login kerak\n", headers={"WWW-Authenticate": 'Basic realm="radar"'})
                if p == "/api/status":
                    return self.out(200, json.dumps({"service": "radar", "nodes": [{"name": "a", "ok": True}, {"name": "b", "ok": False, "note": "json_is_structured_text"}]}), "application/json")
                if p == "/files/data.csv":
                    return self.out(200, DATA, "text/csv")
                if p.startswith("/site/"):
                    name = p[len("/site/"):] or "index.html"
                    if name in ("index.html", "about.html", "contact.html"):
                        return self.out(200, open(f"{SITE}/{name}", "rb").read(), "text/html")
                if p in ("/login", "/session-login", "/resource"):
                    return self.out(405, "Bu manzil boshqa HTTP metodini kutadi.\n")
                return self.out(404, "topilmadi\n")
            def do_POST(self):
                p = self.path
                if p == "/login":
                    f = self.form()
                    if f.get("username") == "student" and f.get("password") == "lab2026":
                        return self.out(200, "Xush kelibsiz. Kalit soʻz: post_sends_forms\n")
                    return self.out(403, "Login yoki parol notoʻgʻri\n")
                if p == "/session-login":
                    f = self.form()
                    if f.get("username") == "student" and f.get("password") == "lab2026":
                        return self.out(200, "Kirdingiz. Endi /panel ni oching.\n", headers={"Set-Cookie": "session=radar-s3ss10n; Path=/"})
                    return self.out(403, "Login yoki parol notoʻgʻri\n")
                return self.out(405, "POST bu yerda ishlatilmaydi\n")
            def do_DELETE(self):
                if self.path == "/resource":
                    return self.out(200, "Oʻchirildi. Kalit soʻz: methods_beyond_get\n")
                return self.out(405, "DELETE bu yerda ishlatilmaydi\n")

        class S(socketserver.ThreadingMixIn, http.server.HTTPServer):
            daemon_threads = True
            allow_reuse_address = True
        S(("127.0.0.1", 8080), H).serve_forever()
        PY
        cat >/etc/dnsmasq-lab.conf <<'DNS'
        port=53
        listen-address=127.0.0.1
        bind-interfaces
        no-resolv
        no-hosts
        address=/web.radar.lab/10.50.0.80
        address=/mail.radar.lab/10.50.0.25
        cname=www.radar.lab,web.radar.lab
        mx-host=radar.lab,mail.radar.lab,10
        txt-record=key.radar.lab,"dig_reads_txt_records"
        ptr-record=99.0.50.10.in-addr.arpa,vault.radar.lab
        DNS
        mkdir -p /srv/ftp/pub /srv/ftp/ftpuser/incoming
        echo "Kalit soʻz: anonymous_ftp_is_public" >/srv/ftp/pub/note.txt
        echo "Kalit soʻz: ftp_get_downloads" >/srv/ftp/ftpuser/secret.txt
        chown -R svc-net:svc-net /srv/ftp
        cat >/opt/lab/net/ftp.py <<'PY'
        from pyftpdlib.authorizers import DummyAuthorizer
        from pyftpdlib.handlers import FTPHandler
        from pyftpdlib.servers import FTPServer
        import logging
        logging.disable(logging.CRITICAL)
        a = DummyAuthorizer()
        a.add_anonymous("/srv/ftp/pub")
        a.add_user("ftpuser", "ftp2026", "/srv/ftp/ftpuser", perm="elradfmw")
        h = FTPHandler
        h.authorizer = a
        h.banner = "Radar FTP tayyor"
        h.passive_ports = range(30000, 30020)
        FTPServer(("127.0.0.1", 2121), h).serve_forever()
        PY
        chmod 644 /opt/lab/net/*.py
    """).replace("DATA_CSV", DATA.replace("\n", "\\n")),
}

PACK["boot"] = """
    dnsmasq --conf-file=/etc/dnsmasq-lab.conf --user=nobody 2>/dev/null
    setpriv --reuid=svc-net --regid=svc-net --init-groups -- python3 /opt/lab/net/web.py </dev/null >/dev/null 2>&1 &
    setpriv --reuid=svc-net --regid=svc-net --init-groups -- python3 /opt/lab/net/ftp.py </dev/null >/dev/null 2>&1 &
"""

S1 = "08.1 · curl asoslari"
S2 = "08.2 · Sarlavhalar, formalar, cookie"
S3 = "08.3 · wget"
S4 = "09 · DNS"
S5 = "10 · FTP"
WEB = "http://127.0.0.1:8080"

STATIONS = [
    {
        "slug": "curl-get",
        "title": "curl bilan sahifa olish",
        "section": S1,
        "difficulty": "easy",
        "type": "keyword",
        "keyword": "curl_fetches_pages",
        "readme": f"""
            Labda veb server ishlayapti: {WEB}
            Brauzer yoʻq, lekin curl bor. Bosh sahifani oling.
        """,
        "hints": [f"curl {WEB}/"],
    },
    {
        "slug": "robots",
        "title": "robots.txt",
        "section": S1,
        "difficulty": "easy",
        "type": "keyword",
        "keyword": "robots_txt_reveals_paths",
        "readme": """
            robots.txt qidiruv botlariga qaysi sahifalarni koʻrsatmaslikni aytadi.
            Lekin u hammaga ochiq, shuning uchun yashirin yoʻllarni ham ochib
            qoʻyishi mumkin. Oʻsha yoʻlni oching.
        """,
        "hints": [f"curl {WEB}/robots.txt"],
    },
    {
        "slug": "response-headers",
        "title": "Javob sarlavhalari",
        "section": S1,
        "difficulty": "easy",
        "type": "keyword",
        "keyword": "response_headers_matter",
        "readme": f"""
            {WEB}/headers sahifasining tanasida hech narsa yoʻq. Kalit soʻz javob
            sarlavhalaridan birida. curl ga sarlavhalarni koʻrsatishni ayting.
        """,
        "hints": [f"curl -i {WEB}/headers", "yoki curl -I (faqat sarlavhalar)"],
    },
    {
        "slug": "json",
        "title": "JSON API",
        "section": S1,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "json_is_structured_text",
        "readme": f"""
            {WEB}/api/status JSON qaytaradi. Uni chiroyli formatlab oʻqing va
            ishlamayotgan (ok: false) tugunning note maydonini toping.
        """,
        "hints": [f"curl -s {WEB}/api/status | python3 -m json.tool"],
    },
    {
        "slug": "methods",
        "title": "HTTP metodlari",
        "section": S1,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "methods_beyond_get",
        "readme": f"""
            {WEB}/resource GET ga "boshqa metod kerak" deb javob beradi. HTTP da
            GET va POST dan tashqari PUT, DELETE, PATCH kabi metodlar bor.
            Resursni oʻchiradigan metodni curl -X bilan yuboring.
        """,
        "hints": [f"curl -X DELETE {WEB}/resource"],
    },
    {
        "slug": "custom-header",
        "title": "Soʻrov sarlavhasi",
        "section": S2,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "custom_headers_unlock",
        "readme": f"""
            {WEB}/api/key faqat X-Lab-Token sarlavhasi bilan ishlaydi. Token:
            radar-123. Sarlavhani curl -H bilan yuboring.
        """,
        "hints": [f"curl -H 'X-Lab-Token: radar-123' {WEB}/api/key"],
    },
    {
        "slug": "user-agent",
        "title": "User-Agent",
        "section": S2,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "user_agent_is_just_a_header",
        "readme": f"""
            {WEB}/bot faqat RadarBot/1.0 ga javob beradi. Server buni User-Agent
            sarlavhasidan biladi, uni esa mijoz istagancha oʻzgartira oladi.
        """,
        "hints": [f"curl -A 'RadarBot/1.0' {WEB}/bot"],
    },
    {
        "slug": "post-form",
        "title": "POST bilan forma yuborish",
        "section": S2,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "post_sends_forms",
        "readme": f"""
            {WEB}/login login formasini POST orqali qabul qiladi. Maydonlar:
              username = student
              password = lab2026
        """,
        "hints": [f"curl -d 'username=student&password=lab2026' {WEB}/login"],
    },
    {
        "slug": "cookies",
        "title": "Cookie va sessiya",
        "section": S2,
        "difficulty": "hard",
        "type": "keyword",
        "keyword": "cookies_keep_you_logged_in",
        "readme": f"""
            {WEB}/panel ga faqat tizimga kirganlar kira oladi. Kirish:
            {WEB}/session-login ga yuqoridagi login va parolni POST qiling. Server
            javobda cookie beradi. Keyingi soʻrovda shu cookie ni qaytarib yuborish
            kerak.

            curl -c cookie ni faylga saqlaydi, -b esa fayldan yuboradi.
        """,
        "hints": [f"curl -c jar.txt -d 'username=student&password=lab2026' {WEB}/session-login", f"curl -b jar.txt {WEB}/panel"],
    },
    {
        "slug": "redirects",
        "title": "Yoʻnaltirishlar",
        "section": S2,
        "difficulty": "easy",
        "type": "keyword",
        "keyword": "follow_the_redirects",
        "readme": f"""
            {WEB}/go hech narsa koʻrsatmaydi: u sizni boshqa manzilga yoʻnaltiradi,
            u esa yana boshqasiga. curl odatda yoʻnaltirishga ergashmaydi.
        """,
        "hints": [f"curl -L {WEB}/go", "curl -i bilan Location sarlavhasini koʻring."],
    },
    {
        "slug": "basic-auth",
        "title": "Basic autentifikatsiya",
        "section": S2,
        "difficulty": "easy",
        "type": "keyword",
        "keyword": "basic_auth_with_curl",
        "readme": f"""
            {WEB}/admin login soʻraydi (401). Hisob: ops / Ops-Pass-77
        """,
        "hints": [f"curl -u ops:Ops-Pass-77 {WEB}/admin"],
    },
    {
        "slug": "wget-file",
        "title": "wget bilan yuklab olish",
        "section": S3,
        "difficulty": "easy",
        "type": "task",
        "readme": f"""
            {WEB}/files/data.csv ni wget bilan shu papkaga yuklab oling.
            Fayl nomi data.csv boʻlsin.
        """,
        "hints": [f"wget {WEB}/files/data.csv"],
        "check": f"""
            [ -f data.csv ] || fail "data.csv topilmadi."
            [ "$(sha256sum <data.csv | cut -d' ' -f1)" = "{DATA_SHA}" ] || fail "data.csv serverdagi fayl bilan bir xil emas."
        """,
    },
    {
        "slug": "wget-output",
        "title": "Boshqa nom bilan saqlash",
        "section": S3,
        "difficulty": "easy",
        "type": "task",
        "readme": f"""
            Oʻsha faylni endi servers.csv nomi bilan saqlang. curl yoki wget, farqi
            yoʻq: curl -o va wget -O ikkalasi ham nom beradi.
        """,
        "hints": [f"curl -o servers.csv {WEB}/files/data.csv", f"wget -O servers.csv {WEB}/files/data.csv"],
        "check": f"""
            [ -f servers.csv ] || fail "servers.csv topilmadi."
            [ "$(sha256sum <servers.csv | cut -d' ' -f1)" = "{DATA_SHA}" ] || fail "servers.csv serverdagi data.csv bilan bir xil emas."
        """,
    },
    {
        "slug": "wget-mirror",
        "title": "Saytni nusxalash",
        "section": S3,
        "difficulty": "medium",
        "type": "task",
        "readme": f"""
            {WEB}/site/ da kichik sayt bor: index.html dan boshqa sahifalarga
            havolalar ketadi. wget ni rekursiv rejimda ishlatib, saytni shu papkaga
            nusxalang. Yuqori papkalarga chiqmasin (-np).

            Natijada shu papkada 127.0.0.1:8080/site/ ichida 3 ta .html boʻladi.
        """,
        "hints": [f"wget -r -np {WEB}/site/"],
        "check": """
            for f in index about contact; do
              [ -f "127.0.0.1:8080/site/$f.html" ] || fail "127.0.0.1:8080/site/$f.html topilmadi."
            done
        """,
    },
    {
        "slug": "http-quiz",
        "title": "HTTP va curl testi",
        "section": S3,
        "difficulty": "medium",
        "type": "quiz",
        "readme": """
            HTTP status kodlari va curl variantlari.
        """,
        "answers": [
            ("Muvaffaqiyatli javob kodi?", ["200"]),
            ("Sahifa topilmadi kodi?", ["404"]),
            ("Login kerak (autentifikatsiya) kodi?", ["401"]),
            ("Ruxsat yoʻq (taqiqlangan) kodi?", ["403"]),
            ("Vaqtinchalik yoʻnaltirish kodi? (302 yoki 301)", ["302"]),
            ("curl da faqat sarlavhalarni oladigan variant?", ["-i", "-I", "--head"]),
            ("curl da proksi beradigan variant?", ["-x", "--proxy"]),
        ],
    },
    # ---------------- DNS ----------------
    {
        "slug": "dig-a",
        "title": "dig: A yozuvi",
        "section": S4,
        "difficulty": "easy",
        "type": "keyword",
        "keyword": "10.50.0.80",
        "readme": """
            Labda 127.0.0.1 da DNS server ishlayapti. U radar.lab zonasini biladi.
            web.radar.lab ning IPv4 manzilini dig bilan oʻsha serverdan soʻrang.

            @server bilan qaysi DNS serverga murojaat qilishni aytasiz.
        """,
        "hints": ["dig @127.0.0.1 web.radar.lab", "dig @127.0.0.1 +short web.radar.lab"],
    },
    {
        "slug": "dig-txt",
        "title": "dig: TXT yozuvi",
        "section": S4,
        "difficulty": "easy",
        "type": "keyword",
        "keyword": "dig_reads_txt_records",
        "readme": """
            key.radar.lab da TXT yozuv bor. TXT da istalgan matn saqlanadi (SPF,
            domen tasdiqlash kodlari...). Uni soʻrang.
        """,
        "hints": ["dig @127.0.0.1 key.radar.lab TXT +short"],
    },
    {
        "slug": "dig-mx",
        "title": "dig: MX yozuvi",
        "section": S4,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "mail.radar.lab",
        "readme": """
            radar.lab domeniga xatlar qaysi serverga boradi? Buni MX yozuvi aytadi.
            Kalit soʻz: pochta serverining nomi (oxiridagi nuqtasiz).
        """,
        "hints": ["dig @127.0.0.1 radar.lab MX"],
    },
    {
        "slug": "dig-cname",
        "title": "CNAME: taxallus",
        "section": S4,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "web.radar.lab",
        "readme": """
            www.radar.lab oʻzining IP manziliga ega emas: u boshqa nomning
            taxallusi (CNAME). Kalit soʻz: u ishora qiladigan asosiy nom (nuqtasiz).
        """,
        "hints": ["dig @127.0.0.1 www.radar.lab", "host -t CNAME www.radar.lab 127.0.0.1"],
    },
    {
        "slug": "dig-ptr",
        "title": "Teskari soʻrov",
        "section": S4,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "vault.radar.lab",
        "readme": """
            Jurnalda 10.50.0.99 manzili uchraydi. Bu qaysi xost? IP dan nomni
            topish teskari (PTR) soʻrov deyiladi.

            Kalit soʻz: xost nomi (nuqtasiz).
        """,
        "hints": ["dig @127.0.0.1 -x 10.50.0.99 +short", "nslookup 10.50.0.99 127.0.0.1"],
    },
    {
        "slug": "dns-quiz",
        "title": "DNS yozuv turlari",
        "section": S4,
        "difficulty": "medium",
        "type": "quiz",
        "readme": """
            DNS yozuvlari va vositalari.
        """,
        "answers": [
            ("IPv4 manzilni beradigan yozuv turi?", ["a"]),
            ("IPv6 manzilni beradigan yozuv turi?", ["aaaa"]),
            ("Pochta serverini koʻrsatadigan yozuv?", ["mx"]),
            ("Domen uchun nom serverlarni koʻrsatadigan yozuv?", ["ns"]),
            ("IP dan nomga (teskari) yozuv?", ["ptr"]),
            ("dig da qisqa javob variant? (+...)", ["+short"]),
            ("DNS asosan qaysi transport protokolidan foydalanadi?", ["udp"]),
        ],
    },
    # ---------------- FTP ----------------
    {
        "slug": "ftp-anon",
        "title": "Anonim FTP",
        "section": S5,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "anonymous_ftp_is_public",
        "readme": """
            127.0.0.1 ning 2121-portida FTP server bor va u anonim kirishga ruxsat
            beradi: foydalanuvchi "anonymous", parol istalgan.

            Kiring, fayllarni koʻring (ls) va note.txt ni yuklab oling (get).
        """,
        "hints": ["ftp 127.0.0.1 2121", "Name: anonymous", "ls, get note.txt, bye"],
    },
    {
        "slug": "ftp-get",
        "title": "FTP: hisob bilan kirish",
        "section": S5,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "ftp_get_downloads",
        "readme": """
            Endi ftpuser hisobi bilan kiring (parol: ftp2026) va secret.txt ni
            yuklab oling.

            -n varianti avtomatik login qilmaydi, keyin user buyrugʻi bilan
            kirasiz:  ftp -n 127.0.0.1 2121  ->  user ftpuser ftp2026
        """,
        "hints": ["ftp -n 127.0.0.1 2121", "user ftpuser ftp2026", "get secret.txt"],
    },
    {
        "slug": "ftp-put",
        "title": "FTP: fayl yuklash",
        "section": S5,
        "difficulty": "hard",
        "type": "task",
        "readme": """
            Shu papkadagi weekly.txt ni ftpuser hisobining incoming/ papkasiga
            yuklang (put). Matnli fayl, lekin baribir ikkilik (binary) rejimda
            yuborish xavfsizroq.
        """,
        "hints": ["ftp -n 127.0.0.1 2121", "user ftpuser ftp2026", "binary", "cd incoming", "put weekly.txt"],
        "setup": "printf '" + UPLOAD.replace("\n", "\\n") + "' >\"$D/weekly.txt\"\n",
        "check": f"""
            f=/srv/ftp/ftpuser/incoming/weekly.txt
            [ -f "$f" ] || fail "incoming/weekly.txt serverda topilmadi."
            [ "$(sha256sum <"$f" | cut -d' ' -f1)" = "{UPLOAD_SHA}" ] || fail "Yuklangan fayl weekly.txt bilan bir xil emas."
        """,
    },
    {
        "slug": "ftp-quiz",
        "title": "FTP testi",
        "section": S5,
        "difficulty": "medium",
        "type": "quiz",
        "readme": """
            FTP rejimlari va buyruqlari.
        """,
        "answers": [
            ("Serverdan fayl yuklab olish buyrugʻi?", ["get"]),
            ("Serverga fayl yuklash buyrugʻi?", ["put"]),
            ("Mijoz maʼlumot portini serverga ochadigan rejim? (faol/passiv)", ["passiv", "passive"]),
            ("Rasm va arxivlarni buzmasdan uzatish uchun qaysi rejim? (ascii/binary)", ["binary", "ikkilik"]),
            ("FTP parolni shifrlaydimi? (ha/yoʻq)", ["yoʻq", "yo'q", "yoq", "no"]),
            ("FTP ning xavfsiz muqobili SSH ustida? (4 harf)", ["sftp"]),
        ],
    },
]

FTP = "ftp -n 127.0.0.1 2121 >/dev/null 2>&1 <<'EOF'\n{}\nbye\nEOF\n"
SOLVES = {
    "curl-get": f"./checker \"$(curl -s {WEB}/ | grep -o 'curl_[a-z_]*')\"",
    "robots": f"p=$(curl -s {WEB}/robots.txt | awk '/Disallow/ {{print $2}}') && ./checker \"$(curl -s {WEB}$p | sed 's/.*: //')\"",
    "response-headers": f"./checker \"$(curl -si {WEB}/headers | grep -i x-radar-secret | awk '{{print $2}}' | tr -d '\\r')\"",
    "json": f"./checker \"$(curl -s {WEB}/api/status | python3 -m json.tool | grep -o 'json_is_[a-z_]*')\"",
    "methods": f"./checker \"$(curl -s -X DELETE {WEB}/resource | sed 's/.*: //')\"",
    "custom-header": f"./checker \"$(curl -s -H 'X-Lab-Token: radar-123' {WEB}/api/key | sed 's/.*: //')\"",
    "user-agent": f"./checker \"$(curl -s -A 'RadarBot/1.0' {WEB}/bot | sed 's/.*: //')\"",
    "post-form": f"./checker \"$(curl -s -d 'username=student&password=lab2026' {WEB}/login | sed 's/.*: //')\"",
    "cookies": f"curl -s -c jar.txt -d 'username=student&password=lab2026' {WEB}/session-login >/dev/null && ./checker \"$(curl -s -b jar.txt {WEB}/panel | sed 's/.*: //')\"",
    "redirects": f"./checker \"$(curl -sL {WEB}/go | sed 's/.*: //')\"",
    "basic-auth": f"./checker \"$(curl -s -u ops:Ops-Pass-77 {WEB}/admin | sed 's/.*: //')\"",
    "wget-file": f"wget -q {WEB}/files/data.csv && ./verify",
    "wget-output": f"curl -s -o servers.csv {WEB}/files/data.csv && ./verify",
    "wget-mirror": f"wget -q -r -np {WEB}/site/; ./verify",
    "dig-a": "./checker \"$(dig @127.0.0.1 +short web.radar.lab)\"",
    "dig-txt": "./checker \"$(dig @127.0.0.1 +short key.radar.lab TXT | tr -d '\\\"')\"",
    "dig-mx": "./checker \"$(dig @127.0.0.1 +short radar.lab MX | awk '{print $2}' | sed 's/\\.$//')\"",
    "dig-cname": "./checker \"$(dig @127.0.0.1 +short www.radar.lab CNAME | sed 's/\\.$//')\"",
    "dig-ptr": "./checker \"$(dig @127.0.0.1 +short -x 10.50.0.99 | sed 's/\\.$//')\"",
    "ftp-anon": FTP.format("user anonymous x\nget note.txt") + "./checker \"$(sed 's/.*: //' note.txt)\"",
    "ftp-get": FTP.format("user ftpuser ftp2026\nget secret.txt") + "./checker \"$(sed 's/.*: //' secret.txt)\"",
    "ftp-put": FTP.format("user ftpuser ftp2026\nbinary\ncd incoming\nput weekly.txt") + "./verify",
}
