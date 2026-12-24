"""Linux Basics I, part 4: redirection, pipes and text processing (RED-0 01.07-01.08)."""

PACK = {
    "name": "linux-1-text",
    "short": "l1text",
    "display": "Linux Basics I · 4. Quvurlar va matn",
    "summary": "> >> < 2> | tee, grep, regex, cut, awk, sed, tr, sort, uniq, comm, diff: 26 ta stansiya.",
    "description": """
        Chiqishni faylga yoʻnaltirish, xatolarni ajratish, buyruqlarni quvur
        bilan ulash va matnni qayta ishlash: grep va muntazam ifodalar, cut,
        awk, sed, tr, sort, uniq, comm va diff. Jurnallar, CSV va sozlama
        fayllari ustida real vazifalar.
    """,
    "source": "Linux Basics I, 07-08 darslar",
    "tags": ["linux", "pipes", "redirection", "grep", "awk", "sed", "regex"],
}

S7 = "07 · Quvurlar va yoʻnaltirish"
S8a = "08.1 · grep va muntazam ifodalar"
S8b = "08.2 · cut, awk, sed, tr"
S8c = "08.3 · Saralash va solishtirish"

SCAN = r"""
cat >"$D/scan" <<'SH'
#!/bin/bash
for h in 10.0.0.1 10.0.0.2 10.0.0.3 10.0.0.4 10.0.0.5 10.0.0.6; do
  case "$h" in
    10.0.0.2|10.0.0.5) echo "ERROR $h: javob yoʻq" >&2 ;;
    *) echo "OK $h: 22/tcp ochiq" ;;
  esac
done
SH
chmod 755 "$D/scan"
"""

STATIONS = [
    # ---------------- 07 redirection and pipes ----------------
    {
        "slug": "redirect-out",
        "title": "> bilan faylga yozish",
        "section": S7,
        "difficulty": "easy",
        "type": "task",
        "readme": """
            ls /etc buyrugʻining chiqishini ekranga emas, etc-list.txt fayliga
            yozing.
        """,
        "hints": ["ls /etc > etc-list.txt"],
        "check": """
            [ -f etc-list.txt ] || fail "etc-list.txt topilmadi."
            diff -q <(ls /etc) etc-list.txt >/dev/null 2>&1 || fail "etc-list.txt ichidagi roʻyxat ls /etc chiqishi bilan mos emas."
        """,
    },
    {
        "slug": "append",
        "title": ">> bilan qoʻshish",
        "section": S7,
        "difficulty": "easy",
        "type": "task",
        "readme": """
            journal.log da 3 ta yozuv bor. Oxiriga aynan shu qatorni qoʻshing:

              checked by user

            Eski yozuvlar oʻchmasin. > faylni qayta yozadi, >> esa oxiriga qoʻshadi.
        """,
        "hints": ["echo 'checked by user' >> journal.log"],
        "setup": """
            printf '09:00 server ishga tushdi\\n09:05 zaxira boshlandi\\n09:40 zaxira tugadi\\n' >"$D/journal.log"
        """,
        "check": """
            [ "$(wc -l <journal.log)" -eq 4 ] || fail "journal.log da 4 ta qator boʻlishi kerak."
            [ "$(head -n1 journal.log)" = "09:00 server ishga tushdi" ] || fail "Eski yozuvlar oʻchib ketgan. >> ishlating."
            [ "$(tail -n1 journal.log)" = "checked by user" ] || fail "Oxirgi qator 'checked by user' emas."
        """,
    },
    {
        "slug": "stdin",
        "title": "< bilan kirish berish",
        "section": S7,
        "difficulty": "easy",
        "type": "keyword",
        "keyword": "stdin_comes_from_file",
        "readme": """
            decoder dasturi fayl nomini argument sifatida qabul qilmaydi: u faqat
            standart kirishdan (stdin) oʻqiydi. message.txt ni unga < bilan bering.
        """,
        "hints": ["./decoder < message.txt"],
        "setup": """
            echo "c3RkaW5fY29tZXNfZnJvbV9maWxl" >"$D/message.txt"
            cat >"$D/decoder" <<'SH'
            #!/bin/bash
            if [ $# -gt 0 ]; then echo "Men argument qabul qilmayman. Matnni stdin orqali bering."; exit 1; fi
            if [ -t 0 ]; then echo "stdin boʻsh. Fayl bering: ./decoder < fayl"; exit 1; fi
            echo "Kalit soʻz: $(base64 -d)"
            SH
            chmod 755 "$D/decoder"
        """,
    },
    {
        "slug": "devnull",
        "title": "Shovqinni /dev/null ga",
        "section": S7,
        "difficulty": "easy",
        "type": "keyword",
        "keyword": "silence_the_noise",
        "readme": """
            noisy dasturi ekranni minglab xato xabarlari bilan toʻldiradi. Ular
            orasida standart chiqishga (stdout) yozilgan bitta foydali qator bor.

            Xatolar oqimini (2) /dev/null ga yuboring va qolganini oʻqing.
        """,
        "hints": ["./noisy 2>/dev/null"],
        "setup": """
            cat >"$D/noisy" <<'SH'
            #!/bin/bash
            for i in $(seq 1 1500); do echo "warning: modul $i eskirgan" >&2; done
            echo "Kalit soʻz: silence_the_noise"
            for i in $(seq 1501 3000); do echo "warning: modul $i eskirgan" >&2; done
            SH
            chmod 755 "$D/noisy"
        """,
    },
    {
        "slug": "split-streams",
        "title": "stdout va stderr ni ajratish",
        "section": S7,
        "difficulty": "medium",
        "type": "task",
        "readme": """
            scan dasturi natijalarni stdout ga, xatolarni stderr ga yozadi.

            Topshiriq: bitta buyruq bilan natijalarni results.log ga, xatolarni
            errors.log ga yozing.
        """,
        "hints": ["./scan > results.log 2> errors.log"],
        "setup": SCAN,
        "check": """
            [ -f results.log ] && [ -f errors.log ] || fail "results.log va errors.log ikkalasi ham boʻlishi kerak."
            [ "$(grep -c '^OK' results.log)" -eq 4 ] && ! grep -q ERROR results.log || fail "results.log da faqat 4 ta OK qatori boʻlishi kerak."
            [ "$(grep -c '^ERROR' errors.log)" -eq 2 ] && ! grep -q '^OK' errors.log || fail "errors.log da faqat 2 ta ERROR qatori boʻlishi kerak."
        """,
    },
    {
        "slug": "merge-streams",
        "title": "Ikkala oqim bitta faylga",
        "section": S7,
        "difficulty": "medium",
        "type": "task",
        "readme": """
            Endi scan ning hamma chiqishini (natija ham, xato ham) all.log ga
            yozing. 2>&1 stderr ni stdout ketayotgan joyga yuboradi.
        """,
        "hints": ["./scan > all.log 2>&1", "Tartib muhim: avval > fayl, keyin 2>&1."],
        "setup": SCAN,
        "check": """
            [ -f all.log ] || fail "all.log topilmadi."
            [ "$(grep -c '^OK' all.log)" -eq 4 ] || fail "all.log da OK qatorlari toʻliq emas."
            [ "$(grep -c '^ERROR' all.log)" -eq 2 ] || fail "all.log da ERROR qatorlari yoʻq. stderr ham yoʻnaltirilishi kerak."
        """,
    },
    {
        "slug": "tee",
        "title": "tee: ham ekranga, ham faylga",
        "section": S7,
        "difficulty": "medium",
        "type": "task",
        "readme": """
            status dasturining chiqishini ekranda koʻring va bir vaqtning oʻzida
            today.txt ga yozing hamda history.log oxiriga qoʻshing.

            history.log da kechagi yozuv bor, u oʻchmasin.
        """,
        "hints": ["./status | tee today.txt | tee -a history.log", "tee -a qoʻshadi."],
        "setup": """
            printf '#!/bin/bash\\necho "disk: 41%%"\\necho "ram: 63%%"\\necho "yuk: 0.42"\\n' >"$D/status"
            chmod 755 "$D/status"
            echo "kecha: disk 40%" >"$D/history.log"
        """,
        "check": """
            [ -f today.txt ] || fail "today.txt topilmadi."
            diff -q <(asuser ./status) today.txt >/dev/null 2>&1 || fail "today.txt status chiqishi bilan mos emas."
            [ "$(head -n1 history.log)" = "kecha: disk 40%" ] || fail "history.log dagi eski yozuv oʻchib ketgan. tee -a ishlating."
            grep -q "yuk: 0.42" history.log || fail "history.log ga yangi chiqish qoʻshilmagan."
        """,
    },
    {
        "slug": "pipe-count",
        "title": "Quvur: sanash",
        "section": S7,
        "difficulty": "easy",
        "type": "keyword",
        "keyword": "17",
        "readme": """
            users.txt da foydalanuvchilar roʻyxati bor (passwd formatida). Ulardan
            nechtasining qobigʻi /bin/bash?

            grep bilan ajrating, wc -l bilan sanang. Kalit soʻz: son.
        """,
        "hints": ["grep '/bin/bash$' users.txt | wc -l"],
        "setup": """
            python3 - "$D/users.txt" <<'PY'
            import random, sys
            random.seed(17)
            shells = ["/bin/bash"] * 17 + ["/usr/sbin/nologin"] * 20 + ["/bin/zsh"] * 6 + ["/bin/sh"] * 5
            random.shuffle(shells)
            names = [f"u{i:02d}" for i in range(len(shells))]
            lines = [f"{n}:x:{1000 + i}:{1000 + i}::/home/{n}:{s}" for i, (n, s) in enumerate(zip(names, shells))]
            lines.insert(5, "bashfan:x:2001:2001:likes /bin/bash a lot:/home/bashfan:/bin/zsh")
            open(sys.argv[1], "w").write("\\n".join(lines) + "\\n")
            PY
        """,
    },
    {
        "slug": "top-ip",
        "title": "Eng faol IP manzil",
        "section": S7,
        "difficulty": "hard",
        "type": "keyword",
        "keyword": "185.220.101.42",
        "readme": """
            access.log veb server jurnali. Har bir qator IP manzil bilan boshlanadi.
            Qaysi IP eng koʻp soʻrov yuborgan?

            Quvur: birinchi ustunni ajrating, saralang, takrorlarni sanang, son
            boʻyicha teskari saralang.
        """,
        "hints": ["cut -d' ' -f1 access.log | sort | uniq -c | sort -nr | head"],
        "setup": """
            python3 - "$D/access.log" <<'PY'
            import random, sys
            random.seed(42)
            ips = [f"10.0.{random.randint(0,9)}.{random.randint(1,254)}" for _ in range(60)]
            paths = ["/", "/login", "/api/v1/items", "/static/app.js", "/admin", "/robots.txt"]
            rows = []
            for ip in ips:
                for _ in range(random.randint(5, 40)):
                    rows.append(ip)
            rows += ["185.220.101.42"] * 97
            random.shuffle(rows)
            out = [f'{ip} - - [10/Nov/2026:13:{i % 60:02d}:{i % 60:02d} +0500] "GET {random.choice(paths)} HTTP/1.1" {random.choice([200, 200, 302, 404])} {random.randint(200, 9000)}' for i, ip in enumerate(rows)]
            open(sys.argv[1], "w").write("\\n".join(out) + "\\n")
            PY
        """,
    },
    # ---------------- 08 grep and regex ----------------
    {
        "slug": "grep-basic",
        "title": "grep: soʻz boʻyicha",
        "section": S8a,
        "difficulty": "easy",
        "type": "keyword",
        "keyword": "grep_finds_needles",
        "readme": """
            dump.txt da 20000 qator bor. Faqat bittasida "password" soʻzi uchraydi.
            Kalit soʻz shu qatorda "password:" dan keyin.
        """,
        "hints": ["grep password dump.txt"],
        "setup": """
            python3 - "$D/dump.txt" <<'PY'
            import random, sys
            random.seed(3)
            w = "user session token cache request response header cookie route node".split()
            lines = [" ".join(random.choice(w) for _ in range(8)) for _ in range(20000)]
            lines[13370] = "db password: grep_finds_needles"
            open(sys.argv[1], "w").write("\\n".join(lines) + "\\n")
            PY
        """,
    },
    {
        "slug": "grep-i",
        "title": "grep -i: katta-kichik harf",
        "section": S8a,
        "difficulty": "easy",
        "type": "keyword",
        "keyword": "case_does_not_matter",
        "readme": """
            env.dump da "apikey" qidirsangiz, hech narsa topilmaydi: kimdir uni
            gʻalati yozgan (masalan ApIkEy). Katta-kichik harfga qaramasdan qidiring.
        """,
        "hints": ["grep -i apikey env.dump"],
        "setup": """
            { for i in $(seq 1 300); do echo "VAR_$i=value_$i"; done; echo "ApIkEy=case_does_not_matter"; for i in $(seq 301 500); do echo "VAR_$i=value_$i"; done; } >"$D/env.dump"
        """,
    },
    {
        "slug": "grep-v",
        "title": "grep -v: teskari tanlash",
        "section": S8a,
        "difficulty": "easy",
        "type": "keyword",
        "keyword": "invert_the_match",
        "readme": """
            health.log ning 5000 qatoridan hammasida "status=OK" bor, faqat
            bittasidan tashqari. Oʻsha qatorni toping.
        """,
        "hints": ["grep -v status=OK health.log"],
        "setup": """
            { for i in $(seq 1 3000); do echo "check $i status=OK"; done; echo "check 3001 status=FAIL note=invert_the_match"; for i in $(seq 3002 5000); do echo "check $i status=OK"; done; } >"$D/health.log"
        """,
    },
    {
        "slug": "grep-r",
        "title": "grep -r: papkalar boʻylab",
        "section": S8a,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "hardcoded_secrets_are_bad",
        "readme": """
            src/ da loyihaning manba kodi bor. Dasturchi qayerdadir maxfiy kalitni
            kod ichiga yozib qoldirgan: qatorda "SECRET_KEY" bor.

            Barcha fayllarni rekursiv qidiring. Kalit soʻz qoʻshtirnoq ichidagi qiymat.
        """,
        "hints": ["grep -rn SECRET_KEY src/"],
        "setup": """
            for d in api models utils views tests; do mkdir -p "$D/src/$d"; for i in 1 2 3 4 5 6; do printf 'def f%s():\\n    return %s\\n' "$i" "$i" >"$D/src/$d/mod$i.py"; done; done
            printf 'import os\\nSECRET_KEY = "hardcoded_secrets_are_bad"\\n' >>"$D/src/utils/mod4.py"
            echo 'SECRET_KEY = os.environ["SECRET_KEY"]' >>"$D/src/api/mod2.py"
        """,
    },
    {
        "slug": "grep-n",
        "title": "grep -n: qator raqami",
        "section": S8a,
        "difficulty": "easy",
        "type": "keyword",
        "keyword": "4096",
        "readme": """
            kernel.log da bitta FATAL xato bor. U nechanchi qatorda?
            Kalit soʻz: qator raqami.
        """,
        "hints": ["grep -n FATAL kernel.log"],
        "setup": """
            for i in $(seq 1 6000); do if [ "$i" = 4096 ]; then echo "[$i.000] FATAL: kernel panic"; else echo "[$i.000] info: ok"; fi; done >"$D/kernel.log"
        """,
    },
    {
        "slug": "regex-email",
        "title": "Regex: elektron pochta",
        "section": S8a,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "ops.lead@conos.uz",
        "readme": """
            leak.txt da tartibsiz matn va yuzlab elektron pochta manzillari bor.
            Faqat bittasi conos.uz domenida.

            grep -E -o bilan faqat pochta manzillarini chiqaring va filtrlang.
        """,
        "hints": ["grep -Eo '[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\\\\.[a-z]{2,}' leak.txt", "| grep '@conos\\\\.uz$'"],
        "setup": """
            python3 - "$D/leak.txt" <<'PY'
            import random, string, sys
            random.seed(11)
            doms = ["mail.ru", "gmail.com", "yandex.ru", "example.org", "conos.uzb.example", "uz-conos.net"]
            noise = lambda: "".join(random.choice(string.ascii_letters + "  ;,:") for _ in range(random.randint(10, 40)))
            out = []
            for i in range(600):
                u = "".join(random.choice(string.ascii_lowercase) for _ in range(random.randint(4, 9)))
                out.append(f"{noise()} {u}@{random.choice(doms)} {noise()}")
            out.insert(377, f"{noise()} contact: ops.lead@conos.uz {noise()}")
            open(sys.argv[1], "w").write("\\n".join(out) + "\\n")
            PY
        """,
    },
    {
        "slug": "regex-anchor",
        "title": "Regex: ^ va $",
        "section": S8a,
        "difficulty": "hard",
        "type": "keyword",
        "keyword": "UZB-2048",
        "readme": """
            codes.txt da 3000 qator bor. Kerakli qator butunlay quyidagi
            koʻrinishda: uchta katta harf, chiziqcha, toʻrtta raqam. Boshida ham,
            oxirida ham boshqa belgi yoʻq.

            ^ qator boshini, $ qator oxirini bildiradi. Kalit soʻz: oʻsha qator.
        """,
        "hints": ["grep -E '^[A-Z]{3}-[0-9]{4}$' codes.txt"],
        "setup": """
            python3 - "$D/codes.txt" <<'PY'
            import random, string, sys
            random.seed(2048)
            U = string.ascii_uppercase
            out = []
            for i in range(3000):
                k = random.randint(0, 3)
                a = "".join(random.choice(U) for _ in range(3)); n = "".join(random.choice(string.digits) for _ in range(4))
                out.append([f"x{a}-{n}", f"{a}-{n}5", f"{a.lower()}-{n}", f"{a}-{n} "][k])
            out[1999] = "UZB-2048"
            open(sys.argv[1], "w").write("\\n".join(out) + "\\n")
            PY
        """,
    },
    # ---------------- cut, awk, sed, tr ----------------
    {
        "slug": "cut-csv",
        "title": "cut: CSV ustuni",
        "section": S8b,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "d.karimov@radar.uz",
        "readme": """
            staff.csv: ism,boʻlim,maosh,pochta. "Security" boʻlimida faqat bitta
            xodim bor. Kalit soʻz: uning pochtasi.
        """,
        "hints": ["grep ',Security,' staff.csv | cut -d, -f4"],
        "setup": """
            {
              echo "name,dept,salary,email"
              for n in Aziz Bekzod Dilnoza Elyor Farrux Gulnora Husan Iroda Jasur Kamola Laziz Malika Nodir Oydin; do
                for dep in Sales HR Finance Support; do echo "$n,$dep,$((RANDOM % 9000 + 3000)),${n,,}.${dep,,}@radar.uz"; done
              done
              echo "Davron,Security,9900,d.karimov@radar.uz"
            } >"$D/staff.csv"
        """,
    },
    {
        "slug": "awk-sum",
        "title": "awk: ustun yigʻindisi",
        "section": S8b,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "184467",
        "readme": """
            sales.txt da har qatorda: sana, mahsulot, summa. Barcha summalar
            yigʻindisi qancha? Kalit soʻz: son.
        """,
        "hints": ["awk '{s += $3} END {print s}' sales.txt"],
        "setup": """
            python3 - "$D/sales.txt" <<'PY'
            import random, sys
            random.seed(9)
            vals = [random.randint(100, 2000) for _ in range(160)]
            vals.append(184467 - sum(vals))
            items = ["router", "switch", "kabel", "server", "disk"]
            out = [f"2026-10-{(i % 28) + 1:02d} {random.choice(items)} {v}" for i, v in enumerate(vals)]
            open(sys.argv[1], "w").write("\\n".join(out) + "\\n")
            PY
        """,
    },
    {
        "slug": "awk-filter",
        "title": "awk: shart boʻyicha",
        "section": S8b,
        "difficulty": "hard",
        "type": "keyword",
        "keyword": "shadowfox",
        "readme": """
            passwd.copy /etc/passwd formatida (ajratkich ":"). UID si 1000 dan
            katta yoki teng VA qobigʻi /bin/zsh boʻlgan yagona foydalanuvchi kim?

            awk -F: bilan 3-ustun (UID) va 7-ustun (qobiq) ni tekshiring.
        """,
        "hints": ["awk -F: '$3 >= 1000 && $7 == \"/bin/zsh\" {print $1}' passwd.copy"],
        "setup": """
            {
              echo "root:x:0:0:root:/root:/bin/zsh"
              echo "daemon:x:1:1:daemon:/usr/sbin:/usr/sbin/nologin"
              echo "svc-zsh:x:998:998::/srv:/bin/zsh"
              for i in $(seq 1000 1040); do echo "user$i:x:$i:$i::/home/user$i:/bin/bash"; done
              echo "shadowfox:x:1337:1337::/home/shadowfox:/bin/zsh"
              echo "zshlover:x:1500:1500:uses /bin/zsh sometimes:/home/z:/bin/bash"
            } >"$D/passwd.copy"
        """,
    },
    {
        "slug": "sed-replace",
        "title": "sed: almashtirish",
        "section": S8b,
        "difficulty": "medium",
        "type": "task",
        "readme": """
            links.txt dagi barcha "http://" larni "https://" ga almashtiring.
            Faylning oʻzini oʻzgartiring (sed -i). Bir qatorda bir nechta havola
            boʻlishi mumkin.
        """,
        "hints": ["sed -i 's|http://|https://|g' links.txt", "g bayrogʻisiz har qatorda faqat birinchisi almashadi."],
        "setup": """
            { for i in $(seq 1 20); do echo "sayt $i: http://site$i.uz"; done; for i in $(seq 1 5); do echo "juft: http://a$i.uz va http://b$i.uz"; done; echo "allaqachon: https://secure.uz"; } >"$D/links.txt"
        """,
        "check": """
            ! grep -q 'http://' links.txt || fail "links.txt da hali http:// bor."
            [ "$(grep -o 'https://' links.txt | wc -l)" -eq 31 ] || fail "https:// soni notoʻgʻri. Faylning boshqa qismlari oʻzgarib ketgan boʻlishi mumkin."
            [ "$(wc -l <links.txt)" -eq 26 ] || fail "Qatorlar soni oʻzgarib ketgan."
        """,
    },
    {
        "slug": "sed-delete",
        "title": "sed: izohlarni olib tashlash",
        "section": S8b,
        "difficulty": "hard",
        "type": "task",
        "readme": """
            app.conf da izohlar (# bilan boshlanadigan qatorlar) va boʻsh qatorlar
            koʻp. Ularni fayldan olib tashlang, faqat sozlama qatorlari qolsin.
        """,
        "hints": ["sed -i '/^#/d; /^$/d' app.conf", "Boʻsh joy bilan boshlanadigan izohlar ham bor: /^[[:space:]]*#/d"],
        "setup": """
            cat >"$D/app.conf" <<'CONF'
            # Radar ilovasi sozlamasi
            # Muallif: ops

            listen=0.0.0.0
            port=9090

              # ichki izoh
            workers=4
            # log sozlamasi
            log_level=info

            log_file=/var/log/radar.log
            #debug=true
            timeout=30
            CONF
        """,
        "check": """
            ! grep -Eq '^[[:space:]]*#' app.conf || fail "app.conf da hali izohlar bor."
            ! grep -Eq '^[[:space:]]*$' app.conf || fail "app.conf da hali boʻsh qatorlar bor."
            [ "$(wc -l <app.conf)" -eq 6 ] || fail "6 ta sozlama qatori qolishi kerak."
            grep -qx 'timeout=30' app.conf && grep -qx 'listen=0.0.0.0' app.conf || fail "Sozlama qatorlari ham oʻchib ketgan."
        """,
    },
    {
        "slug": "tr-rot13",
        "title": "tr: ROT13",
        "section": S8b,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "translate_characters",
        "readme": """
            note.txt ROT13 bilan shifrlangan: har bir harf alifboda 13 ta oldinga
            surilgan. tr ikki belgi toʻplamini bir-biriga almashtiradi.
        """,
        "hints": ["tr 'A-Za-z' 'N-ZA-Mn-za-m' < note.txt"],
        "setup": """
            echo "Xnyvg fbʻm: genafyngr_punenpgref" >"$D/note.txt"
        """,
    },
    # ---------------- sort, uniq, comm, diff ----------------
    {
        "slug": "uniq-u",
        "title": "Yagona qator",
        "section": S8c,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "lonely_line_42",
        "readme": """
            tokens.txt dagi har bir qator ikki marta uchraydi, faqat bittasi bir
            marta. Oʻsha qatorni toping.

            uniq faqat yonma-yon takrorlarni koʻradi: avval saralang.
        """,
        "hints": ["sort tokens.txt | uniq -u"],
        "setup": """
            python3 - "$D/tokens.txt" <<'PY'
            import random, string, sys
            random.seed(5)
            toks = ["".join(random.choice(string.ascii_lowercase) for _ in range(12)) for _ in range(800)]
            rows = toks * 2 + ["lonely_line_42"]
            random.shuffle(rows)
            open(sys.argv[1], "w").write("\\n".join(rows) + "\\n")
            PY
        """,
    },
    {
        "slug": "comm",
        "title": "comm: yangi foydalanuvchi",
        "section": S8c,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "backdoor_bob",
        "readme": """
            users-monday.txt va users-friday.txt tizimdagi foydalanuvchilar
            roʻyxati (saralangan). Hafta davomida bitta yangi foydalanuvchi paydo
            boʻlgan. Kim?

            comm ikki saralangan faylni solishtiradi: -13 faqat ikkinchisida
            borlarini koʻrsatadi.
        """,
        "hints": ["comm -13 users-monday.txt users-friday.txt"],
        "setup": """
            for n in admin alice anvar backup bekzod dilshod guest jamshid kamol lola mysql nginx olim postgres rustam sardor www-data zafar; do echo "$n"; done | sort >"$D/users-monday.txt"
            { cat "$D/users-monday.txt"; echo backdoor_bob; } | grep -v '^guest$' | sort >"$D/users-friday.txt"
        """,
    },
    {
        "slug": "diff",
        "title": "diff: nima oʻzgardi?",
        "section": S8c,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "0.0.0.0:31337",
        "readme": """
            sshd_config.old va sshd_config.new deyarli bir xil. Kimdir bitta qatorni
            oʻzgartirgan. Kalit soʻz: yangi fayldagi oʻzgargan qatorning qiymati
            (ListenAddress dan keyingi qism).
        """,
        "hints": ["diff sshd_config.old sshd_config.new"],
        "setup": """
            { echo "Port 22"; echo "ListenAddress 0.0.0.0:22"; echo "PermitRootLogin no"; echo "PasswordAuthentication yes"; for i in $(seq 1 80); do echo "# option $i"; done; echo "X11Forwarding no"; } >"$D/sshd_config.old"
            sed 's|^ListenAddress 0.0.0.0:22$|ListenAddress 0.0.0.0:31337|' "$D/sshd_config.old" >"$D/sshd_config.new"
        """,
    },
    {
        "slug": "text-quiz",
        "title": "Matn vositalari testi",
        "section": S8c,
        "difficulty": "medium",
        "type": "quiz",
        "readme": """
            Yoʻnaltirish, regex va matn vositalari haqida. Javoblar qisqa.
        """,
        "answers": [
            ("stderr oqimining raqami nechchi?", ["2"]),
            ("Regexda qator boshini qaysi belgi bildiradi?", ["^"]),
            ("Regexda istalgan bitta belgini qaysi belgi bildiradi?", ["."]),
            ("grep ga kengaytirilgan regex (ERE) ni yoqadigan variant?", ["-e", "-E"]),
            ("Faqat mos qismni chiqaradigan grep varianti?", ["-o"]),
            ("sed da faylni joyida oʻzgartiradigan variant?", ["-i"]),
            ("cut da ajratkich belgisini beradigan variant?", ["-d"]),
            ("Raqamlarni son sifatida saralaydigan sort varianti?", ["-n"]),
        ],
    },
]

SOLVES = {
    "redirect-out": "ls /etc > etc-list.txt && ./verify",
    "append": "echo 'checked by user' >> journal.log && ./verify",
    "stdin": './checker "$(./decoder < message.txt | sed "s/.*: //")"',
    "devnull": './checker "$(./noisy 2>/dev/null | sed "s/.*: //")"',
    "split-streams": "./scan > results.log 2> errors.log; ./verify",
    "merge-streams": "./scan > all.log 2>&1; ./verify",
    "tee": "./status | tee today.txt | tee -a history.log >/dev/null && ./verify",
    "pipe-count": "./checker \"$(grep '/bin/bash$' users.txt | wc -l)\"",
    "top-ip": "./checker \"$(cut -d' ' -f1 access.log | sort | uniq -c | sort -nr | head -1 | awk '{print $2}')\"",
    "grep-basic": './checker "$(grep password dump.txt | sed "s/.*password: //")"',
    "grep-i": './checker "$(grep -i apikey env.dump | cut -d= -f2)"',
    "grep-v": './checker "$(grep -v status=OK health.log | sed "s/.*note=//")"',
    "grep-r": './checker "$(grep -rh \'SECRET_KEY = "\' src/ | cut -d\'"\' -f2)"',
    "grep-n": './checker "$(grep -n FATAL kernel.log | cut -d: -f1)"',
    "regex-email": "./checker \"$(grep -Eo '[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\\.[a-z]{2,}' leak.txt | grep '@conos\\.uz$')\"",
    "regex-anchor": "./checker \"$(grep -E '^[A-Z]{3}-[0-9]{4}$' codes.txt)\"",
    "cut-csv": "./checker \"$(grep ',Security,' staff.csv | cut -d, -f4)\"",
    "awk-sum": "./checker \"$(awk '{s += $3} END {print s}' sales.txt)\"",
    "awk-filter": './checker "$(awk -F: \'$3 >= 1000 && $7 == "/bin/zsh" {print $1}\' passwd.copy)"',
    "sed-replace": "sed -i 's|http://|https://|g' links.txt && ./verify",
    "sed-delete": "sed -i '/^[[:space:]]*#/d; /^[[:space:]]*$/d' app.conf && ./verify",
    "tr-rot13": "./checker \"$(tr 'A-Za-z' 'N-ZA-Mn-za-m' < note.txt | sed 's/.*: //')\"",
    "uniq-u": './checker "$(sort tokens.txt | uniq -u)"',
    "comm": './checker "$(comm -13 users-monday.txt users-friday.txt)"',
    "diff": "./checker \"$(diff sshd_config.old sshd_config.new | grep '^>' | awk '{print $3}')\"",
}
