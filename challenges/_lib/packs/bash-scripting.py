"""Bash scripting basics: write real scripts, ./verify tests them (RED-0 06)."""

PACK = {
    "name": "bash-scripting",
    "short": "bash",
    "display": "Bash skriptlash asoslari",
    "summary": "Oʻzgaruvchilar, argumentlar, read, if, case, && ||, for, while, funksiyalar: 24 ta stansiya, koʻpi haqiqiy skript yozish.",
    "description": """
        Bu toʻplamda siz skript yozasiz, ./verify esa uni turli kirishlar
        bilan ishga tushirib tekshiradi va xato boʻlsa kutilgan hamda olingan
        natijani koʻrsatadi. Oddiy salomlashishdan boshlab argumentlar,
        shartlar, sikllar, funksiyalar, zaxira skripti, parol generatori va
        disk nazoratchisigacha.
    """,
    "source": "Bash Scripting Basics moduli, 01-11 darslar",
    "category": "scripting",
    "tags": ["bash", "scripting", "automation"],
}

S1 = "01 · Bash skripti"
S2 = "02 · Oʻzgaruvchilar"
S3 = "03 · Argumentlar va chiqish holati"
S4 = "04 · Kirish va chiqish"
S5 = "05 · Shartlar"
S6 = "06 · Mantiqiy amallar"
S7 = "07 · Sikllar"
S8 = "08 · Funksiyalar va yakuniy loyihalar"

TMP = 'T=$(mktemp -d /tmp/lab-XXXXXX); trap \'rm -rf "$T"\' EXIT'

STATIONS = [
    # ---------------- 01 ----------------
    {
        "slug": "hello",
        "title": "Birinchi skript",
        "section": S1,
        "difficulty": "easy",
        "type": "task",
        "readme": """
            Shu papkada hello.sh yarating:
              birinchi qatori shebang:  #!/bin/bash
              ishga tushganda aynan shuni chiqarsin:  Salom, Conos!

            Uni bajariladigan qiling, shunda ./hello.sh deb ishga tushadi.
        """,
        "hints": ["nano hello.sh", "chmod +x hello.sh", "./hello.sh"],
        "check": """
            [ -f hello.sh ] || fail "hello.sh topilmadi."
            head -n1 hello.sh | grep -Eq '^#!(/usr)?/bin/(env )?bash' || fail "Birinchi qator #!/bin/bash emas."
            [ -x hello.sh ] || fail "hello.sh bajariladigan emas (chmod +x)."
            got=$(asuser "$D/hello.sh" 2>&1)
            [ "$got" = "Salom, Conos!" ] || fail "Chiqish 'Salom, Conos!' emas, olingan: $got"
        """,
    },
    {
        "slug": "run-quiz",
        "title": "Skriptni ishga tushirish",
        "section": S1,
        "difficulty": "easy",
        "type": "quiz",
        "readme": """
            Skriptlarni ishga tushirish usullari haqida.
        """,
        "answers": [
            ("Skriptning birinchi qatoridagi #!/bin/bash nima deb ataladi? (inglizcha)", ["shebang", "hashbang"]),
            ("./script.sh ishlashi uchun faylga qaysi ruxsat kerak? (bitta harf)", ["x"]),
            ("Bajarish ruxsatisiz ham skriptni qaysi buyruq orqali ishga tushirish mumkin?", ["bash", "bash script.sh", "sh"]),
            ("Skriptni joriy qobiqning oʻzida bajaradigan buyruq?", ["source", "."]),
            ("Bash da izoh qaysi belgi bilan boshlanadi?", ["#"]),
        ],
    },
    # ---------------- 02 ----------------
    {
        "slug": "quotes-quiz",
        "title": "Qoʻshtirnoqlar",
        "section": S2,
        "difficulty": "medium",
        "type": "quiz",
        "readme": """
            Avval  name=Ali  deb oʻzgaruvchi yaratilgan. Har bir buyruq nima
            chiqaradi? Terminalda sinab koʻring.
        """,
        "answers": [
            ("echo \"Salom $name\"", ["salom ali"]),
            ("echo 'Salom $name'", ["salom $name"]),
            ("echo \"${name}jon\"", ["alijon"]),
            ("echo \"$namejon\"  (boʻsh qator chiqsa: boʻsh deb yozing)", ["boʻsh", "bo'sh", "bosh", ""]),
            ("echo ${#name}", ["3"]),
            ("echo \"${name/A/Va}\"", ["vali"]),
        ],
    },
    {
        "slug": "subst",
        "title": "Buyruq almashtirish",
        "section": S2,
        "difficulty": "easy",
        "type": "task",
        "readme": """
            count.sh yozing: u /etc/radar-files papkasidagi fayllar sonini $( )
            bilan oʻzgaruvchiga oladi va aynan shu koʻrinishda chiqaradi:

              Fayllar soni: 7

            (Son haqiqiy holatga qarab chiqishi kerak, qoʻlda yozmang: tekshiruv
            papkaga fayl qoʻshib koʻradi.)
        """,
        "hints": ["n=$(ls /etc/radar-files | wc -l)", "echo \"Fayllar soni: $n\""],
        "setup": """
            mkdir -p /etc/radar-files
            for i in 1 2 3 4 5 6 7; do echo "$i" >/etc/radar-files/f$i.conf; done
            chmod 755 /etc/radar-files; chmod 644 /etc/radar-files/*
        """,
        "check": """
            expect "Fayllar soni: 7" count.sh
            grep -q '\\$(' count.sh || grep -q '`' count.sh || fail "count.sh da buyruq almashtirish ( \\$( ) ) ishlatilmagan."
            grep -q '7' count.sh && ! grep -q 'radar-files' count.sh && fail "Son qoʻlda yozilganga oʻxshaydi."
        """,
    },
    {
        "slug": "calc",
        "title": "Kalkulyator",
        "section": S2,
        "difficulty": "medium",
        "type": "task",
        "readme": """
            calc.sh A B yozing. U ikki butun son oladi va 4 qator chiqaradi:

              ./calc.sh 17 5
              yigʻindi: 22
              ayirma: 12
              koʻpaytma: 85
              boʻlinma: 3

            Arifmetika uchun $(( )) dan foydalaning. Boʻlinma butun qism.
        """,
        "hints": ["echo \"yigʻindi: $(( $1 + $2 ))\""],
        "check": """
            for p in "17 5" "100 7" "-6 4" "0 3"; do
              set -- $p
              want=$(printf 'yigʻindi: %s\\nayirma: %s\\nkoʻpaytma: %s\\nboʻlinma: %s' $(( $1 + $2 )) $(( $1 - $2 )) $(( $1 * $2 )) $(( $1 / $2 )))
              expect "$want" calc.sh "$1" "$2"
            done
        """,
    },
    # ---------------- 03 ----------------
    {
        "slug": "args",
        "title": "Argumentlar",
        "section": S3,
        "difficulty": "easy",
        "type": "task",
        "readme": """
            args.sh yozing. U argumentlar soni, birinchi va oxirgi argumentni
            chiqarsin:

              ./args.sh olma nok gilos
              soni: 3
              birinchi: olma
              oxirgi: gilos

            Argument berilmasa, faqat "argument yoʻq" deb chiqarsin va 1 kodi
            bilan tugasin.
        """,
        "hints": ["$# soni, $1 birinchi, ${!#} oxirgi", "[ $# -eq 0 ] && { echo 'argument yoʻq'; exit 1; }"],
        "check": """
            expect $'soni: 3\\nbirinchi: olma\\noxirgi: gilos' args.sh olma nok gilos
            expect $'soni: 1\\nbirinchi: yolgʻiz\\noxirgi: yolgʻiz' args.sh yolgʻiz
            expect $'soni: 2\\nbirinchi: ikki soʻz\\noxirgi: uch' args.sh "ikki soʻz" uch
            expect "argument yoʻq" args.sh
            [ "$(status args.sh)" = 1 ] || fail "Argumentsiz ishga tushganda chiqish kodi 1 boʻlishi kerak."
        """,
    },
    {
        "slug": "exit-code",
        "title": "Chiqish kodi",
        "section": S3,
        "difficulty": "medium",
        "type": "task",
        "readme": """
            user-exists.sh NOM yozing. Hech narsa chiqarmasin, faqat chiqish kodi
            bilan javob bersin:
              foydalanuvchi mavjud boʻlsa 0
              mavjud boʻlmasa 1

            Tekshirish:  ./user-exists.sh root; echo $?
        """,
        "hints": ["id \"$1\" &>/dev/null", "if ...; then exit 0; else exit 1; fi"],
        "check": """
            [ "$(status user-exists.sh root)" = 0 ] || fail "root mavjud, lekin kod 0 emas."
            [ "$(status user-exists.sh user)" = 0 ] || fail "user mavjud, lekin kod 0 emas."
            [ "$(status user-exists.sh no-such-user-42)" = 1 ] || fail "no-such-user-42 mavjud emas, kod 1 boʻlishi kerak."
            expect "" user-exists.sh root
            expect "" user-exists.sh no-such-user-42
        """,
    },
    {
        "slug": "special-vars",
        "title": "Maxsus oʻzgaruvchilar",
        "section": S3,
        "difficulty": "easy",
        "type": "quiz",
        "readme": """
            Bash ning maxsus oʻzgaruvchilari.
        """,
        "answers": [
            ("Argumentlar soni qaysi oʻzgaruvchida?", ["$#"]),
            ("Barcha argumentlar (alohida-alohida) qaysi oʻzgaruvchida?", ["$@", "\"$@\""]),
            ("Oxirgi buyruqning chiqish kodi qaysi oʻzgaruvchida?", ["$?"]),
            ("Skriptning oʻz nomi qaysi oʻzgaruvchida?", ["$0"]),
            ("Joriy qobiq jarayonining PID si qaysi oʻzgaruvchida?", ["$$"]),
            ("Muvaffaqiyatli tugagan buyruqning chiqish kodi?", ["0"]),
        ],
    },
    # ---------------- 04 ----------------
    {
        "slug": "read",
        "title": "Foydalanuvchidan soʻrash",
        "section": S4,
        "difficulty": "easy",
        "type": "task",
        "readme": """
            greet.sh yozing. U read bilan ism oʻqisin va chiqarsin:

              Salom, Dilnoza!

            Taklif matni (prompt) kerak emas: faqat bitta qator chiqsin.
        """,
        "hints": ["read name", "echo \"Salom, $name!\""],
        "check": """
            expect_in $'Dilnoza\\n' "Salom, Dilnoza!" greet.sh
            expect_in $'Aziz Karimov\\n' "Salom, Aziz Karimov!" greet.sh
        """,
    },
    {
        "slug": "backup",
        "title": "Zaxira skripti",
        "section": S4,
        "difficulty": "hard",
        "type": "task",
        "readme": """
            backup.sh PAPKA yozing. U papkaning siqilgan arxivini joriy papkadagi
            backups/ ichiga yaratsin:

              backups/<papka_nomi>_YYYYMMDD_HHMMSS.tar.gz

            Talablar:
            - backups/ yoʻq boʻlsa, yaratsin
            - arxivda toʻliq yoʻl emas, papka nomidan boshlanadigan yoʻl boʻlsin
              (tar -C <ota papka> <nom>)
            - argument papka boʻlmasa: "Xato: papka topilmadi" chiqarib, kod 1
        """,
        "hints": ["ts=$(date +%Y%m%d_%H%M%S)", "tar -czf \"backups/$(basename \"$1\")_$ts.tar.gz\" -C \"$(dirname \"$1\")\" \"$(basename \"$1\")\""],
        "check": """
            _need backup.sh
            """ + TMP + """
            mkdir -p "$T/work" "$T/src/project/sub"; echo a >"$T/src/project/a.txt"; echo b >"$T/src/project/sub/b.txt"
            asuser bash -c "cd '$T/work' && bash '$D/backup.sh' '$T/src/project'" >/dev/null 2>&1 || fail "backup.sh papka bilan xato kod qaytardi."
            f=$(ls "$T/work/backups/" 2>/dev/null | head -1)
            [ -n "$f" ] || fail "backups/ papkasida arxiv yaratilmadi."
            echo "$f" | grep -Eq '^project_[0-9]{8}_[0-9]{6}\\.tar\\.gz$' || fail "Arxiv nomi project_YYYYMMDD_HHMMSS.tar.gz koʻrinishida emas: $f"
            tar -tzf "$T/work/backups/$f" 2>/dev/null | grep -qx 'project/sub/b.txt' || fail "Arxiv ichida project/sub/b.txt yoʻq (toʻliq yoʻl saqlanib qolmadimi?)."
            got=$(asuser bash -c "cd '$T/work' && bash '$D/backup.sh' '$T/nope'" 2>&1); rc=$?
            [ "$rc" = 1 ] || fail "Mavjud boʻlmagan papka uchun kod 1 boʻlishi kerak."
            [ "$got" = "Xato: papka topilmadi" ] || fail "Mavjud boʻlmagan papka uchun xabar 'Xato: papka topilmadi' emas."
        """,
    },
    # ---------------- 05 ----------------
    {
        "slug": "what-is",
        "title": "Fayl yoki papka?",
        "section": S5,
        "difficulty": "easy",
        "type": "task",
        "readme": """
            what.sh YOʻL yozing. U chiqarsin:
              oddiy fayl boʻlsa:  fayl
              papka boʻlsa:       papka
              mavjud boʻlmasa:    yoʻq
        """,
        "hints": ["if [ -f \"$1\" ]; then ... elif [ -d \"$1\" ]; then ... else ... fi"],
        "check": """
            expect "fayl" what.sh /etc/passwd
            expect "papka" what.sh /etc
            expect "yoʻq" what.sh /no/such/path
            expect "papka" what.sh "$D"
        """,
    },
    {
        "slug": "sign",
        "title": "Musbat, manfiy, nol",
        "section": S5,
        "difficulty": "easy",
        "type": "task",
        "readme": """
            sign.sh SON yozing. Birinchi qatorda: musbat, manfiy yoki nol.
            Ikkinchi qatorda: juft yoki toq.

              ./sign.sh -7
              manfiy
              toq
        """,
        "hints": ["[ \"$1\" -gt 0 ]", "$(( $1 % 2 ))"],
        "check": """
            expect $'musbat\\njuft' sign.sh 10
            expect $'manfiy\\ntoq' sign.sh -7
            expect $'nol\\njuft' sign.sh 0
            expect $'musbat\\ntoq' sign.sh 1
            expect $'manfiy\\njuft' sign.sh -2
        """,
    },
    {
        "slug": "grade",
        "title": "Baho (elif)",
        "section": S5,
        "difficulty": "medium",
        "type": "task",
        "readme": """
            grade.sh BALL yozing:
              90-100  A
              80-89   B
              70-79   C
              0-69    F
            0 dan kichik yoki 100 dan katta boʻlsa: "xato" chiqarib, kod 1.
        """,
        "hints": ["if ...; elif ...; elif ...; else ...; fi", "Avval chegaradan tashqarini tekshiring."],
        "check": """
            expect A grade.sh 100; expect A grade.sh 90; expect B grade.sh 89; expect B grade.sh 80
            expect C grade.sh 79; expect C grade.sh 70; expect F grade.sh 69; expect F grade.sh 0
            expect xato grade.sh 101; expect xato grade.sh -1
            [ "$(status grade.sh 150)" = 1 ] || fail "150 uchun kod 1 boʻlishi kerak."
            [ "$(status grade.sh 95)" = 0 ] || fail "95 uchun kod 0 boʻlishi kerak."
        """,
    },
    # ---------------- 06 ----------------
    {
        "slug": "and-or",
        "title": "&& va ||",
        "section": S6,
        "difficulty": "medium",
        "type": "task",
        "readme": """
            first-line.sh FAYL yozing:
              fayl mavjud VA oʻqish mumkin boʻlsa: uning birinchi qatorini chiqarsin
              aks holda: "oʻqib boʻlmaydi" chiqarib, kod 1

            Testlarni && bilan birlashtiring.
        """,
        "hints": ["[ -f \"$1\" ] && [ -r \"$1\" ]", "head -n1 \"$1\""],
        "check": """
            """ + TMP + """
            printf 'birinchi\\nikkinchi\\n' >"$T/ok.txt"; chmod 644 "$T/ok.txt"
            echo yashirin >"$T/no.txt"; chmod 000 "$T/no.txt"
            chmod 755 "$T"
            expect "birinchi" first-line.sh "$T/ok.txt"
            expect "oʻqib boʻlmaydi" first-line.sh "$T/no.txt"
            expect "oʻqib boʻlmaydi" first-line.sh "$T/missing.txt"
            expect "oʻqib boʻlmaydi" first-line.sh "$T"
            [ "$(status first-line.sh "$T/missing.txt")" = 1 ] || fail "Oʻqib boʻlmaganda kod 1 boʻlishi kerak."
        """,
    },
    {
        "slug": "has-tool",
        "title": "Buyruq bormi?",
        "section": S6,
        "difficulty": "easy",
        "type": "task",
        "readme": """
            has.sh BUYRUQ yozing. Buyruq tizimda boʻlsa "bor", boʻlmasa "yoʻq"
            chiqarsin. if ishlatmang: bitta qator && va || bilan.
        """,
        "hints": ["command -v \"$1\" &>/dev/null && echo bor || echo yoʻq"],
        "check": """
            expect bor has.sh ls
            expect bor has.sh openssl
            expect yoʻq has.sh no-such-tool-42
            ! grep -Eq '^[[:space:]]*if[[:space:]]' has.sh || fail "has.sh da if ishlatilmasin: && va || bilan yozing."
        """,
    },
    {
        "slug": "bool-quiz",
        "title": "Mantiqiy amallar testi",
        "section": S6,
        "difficulty": "medium",
        "type": "quiz",
        "readme": """
            Har bir buyruq nima chiqaradi? (Sinab koʻring.)
        """,
        "answers": [
            ("true && echo A || echo B", ["a"]),
            ("false && echo A || echo B", ["b"]),
            ("[ 5 -gt 3 ] && echo ha", ["ha"]),
            ("[ -z \"\" ] && echo boʻsh", ["boʻsh", "bo'sh"]),
            ("[ abc = abc ] || echo farq; echo tamom", ["tamom"]),
            ("Testlarda 'teng emas' sonlar uchun qaysi operator? (masalan -eq)", ["-ne"]),
        ],
    },
    # ---------------- 07 ----------------
    {
        "slug": "for-files",
        "title": "for: fayllar boʻylab",
        "section": S7,
        "difficulty": "medium",
        "type": "task",
        "readme": """
            lines.sh PAPKA yozing. U papkadagi har bir .txt fayl uchun nomini va
            qatorlar sonini alifbo tartibida chiqarsin:

              a.txt: 3
              notes.txt: 10

            .txt boʻlmagan fayllarni oʻtkazib yuboring.
        """,
        "hints": ["for f in \"$1\"/*.txt; do ...; done", "echo \"$(basename \"$f\"): $(wc -l < \"$f\")\""],
        "check": """
            """ + TMP + """
            printf '1\\n2\\n3\\n' >"$T/a.txt"; seq 10 >"$T/notes.txt"; printf 'x\\n' >"$T/b c.txt"; seq 5 >"$T/skip.log"
            chmod -R a+rX "$T"
            expect $'a.txt: 3\\nb c.txt: 1\\nnotes.txt: 10' lines.sh "$T"
        """,
    },
    {
        "slug": "while-read",
        "title": "while read: fayl qatorlari",
        "section": S7,
        "difficulty": "medium",
        "type": "task",
        "readme": """
            bash-users.sh FAYL yozing. FAYL /etc/passwd formatida. Qobigʻi
            /bin/bash boʻlgan foydalanuvchilar nomini fayldagi tartibda, har birini
            alohida qatorda chiqarsin.

            while IFS=: read -r ... ishlating.
        """,
        "hints": ["while IFS=: read -r name _ _ _ _ _ shell; do ...; done < \"$1\""],
        "check": """
            expect "$(awk -F: '$7 == "/bin/bash" {print $1}' /etc/passwd)" bash-users.sh /etc/passwd
            """ + TMP + """
            printf 'a:x:1:1::/h:/bin/bash\\nb:x:2:2::/h:/bin/zsh\\nc d:x:3:3:izoh bor:/h:/bin/bash\\ne:x:4:4::/h:/usr/sbin/nologin\\n' >"$T/p"; chmod -R a+rX "$T"
            expect $'a\\nc d' bash-users.sh "$T/p"
        """,
    },
    {
        "slug": "range",
        "title": "Sonlar oraligʻi",
        "section": S7,
        "difficulty": "medium",
        "type": "task",
        "readme": """
            range.sh BOSH OXIR [QADAM] yozing. BOSH dan OXIR gacha (ikkalasi ham
            kiradi) QADAM bilan sonlarni bitta qatorda, boʻshliq bilan ajratib
            chiqarsin. QADAM berilmasa 1.

              ./range.sh 1 10 3
              1 4 7 10

            BOSH OXIR dan katta boʻlsa: "xato" chiqarib, kod 1.
        """,
        "hints": ["step=${3:-1}", "for ((i=$1; i<=$2; i+=step)); do ...; done"],
        "check": """
            expect "1 4 7 10" range.sh 1 10 3
            expect "1 2 3 4 5" range.sh 1 5
            expect "5" range.sh 5 5
            expect "0 5 10 15" range.sh 0 17 5
            expect "xato" range.sh 9 2
            [ "$(status range.sh 9 2)" = 1 ] || fail "BOSH > OXIR boʻlsa kod 1 boʻlishi kerak."
        """,
    },
    {
        "slug": "menu",
        "title": "case, break, continue",
        "section": S7,
        "difficulty": "hard",
        "type": "task",
        "readme": """
            total.sh yozing. U stdin dan buyruqlarni qatorma-qator oʻqisin:
              add N    jami ga N ni qoʻshadi
              skip     hech narsa qilmaydi (continue)
              stop     oʻqishni toʻxtatadi (break)
              boshqa   "nomaʼlum: <qator>" chiqaradi
            Oxirida (stop yoki kirish tugaganda) chiqarsin:  jami: T

              printf 'add 5\\nfoo\\nadd 7\\nstop\\nadd 100\\n' | ./total.sh
              nomaʼlum: foo
              jami: 12
        """,
        "hints": ["while read -r cmd arg; do case \"$cmd\" in add) ... ;; skip) continue ;; stop) break ;; *) ... ;; esac; done"],
        "check": """
            expect_in $'add 5\\nfoo\\nadd 7\\nstop\\nadd 100\\n' $'nomaʼlum: foo\\njami: 12' total.sh
            expect_in $'add 1\\nskip\\nadd 2\\n' "jami: 3" total.sh
            expect_in "" "jami: 0" total.sh
            expect_in $'stop\\nadd 9\\n' "jami: 0" total.sh
        """,
    },
    # ---------------- 08 ----------------
    {
        "slug": "functions",
        "title": "Funksiyalar",
        "section": S8,
        "difficulty": "medium",
        "type": "task",
        "readme": """
            num.sh SON yozing. Unda ikkita funksiya boʻlsin:
              square   argumentning kvadratini echo qiladi
              parity   "juft" yoki "toq" echo qiladi
            Natijalarni $(...) bilan olib, chiqarsin:

              ./num.sh 7
              7 ning kvadrati 49, toq
        """,
        "hints": ["square() { echo $(( $1 * $1 )); }", "sq=$(square \"$1\")"],
        "check": """
            expect "7 ning kvadrati 49, toq" num.sh 7
            expect "12 ning kvadrati 144, juft" num.sh 12
            expect "0 ning kvadrati 0, juft" num.sh 0
            grep -Eq '(^|[[:space:]])(function[[:space:]]+)?square[[:space:]]*(\\(\\))?[[:space:]]*\\{?' num.sh && grep -q 'parity' num.sh || fail "num.sh da square va parity funksiyalari topilmadi."
        """,
    },
    {
        "slug": "dispatcher",
        "title": "Kichik CLI: notes.sh",
        "section": S8,
        "difficulty": "hard",
        "type": "task",
        "readme": """
            notes.sh yozing. U joriy papkadagi notes.txt bilan ishlaydi:

              ./notes.sh add "non olish"   qator qoʻshadi, hech narsa chiqarmaydi
              ./notes.sh list               raqamlab chiqaradi:  1. non olish
              ./notes.sh count              qaydlar sonini chiqaradi
              boshqa holat                  "Foydalanish: notes.sh {add|list|count}" va kod 1

            Har bir buyruqni alohida funksiyaga ajrating va case bilan tanlang.
            notes.txt yoʻq boʻlsa, list hech narsa chiqarmaydi, count esa 0.
        """,
        "hints": ["case \"$1\" in add) add_note \"$2\" ;; list) ... ;; *) usage ;; esac", "list uchun: nl -w1 -s'. ' yoki while read bilan hisoblagich"],
        "check": """
            _need notes.sh
            """ + TMP + """
            r() { asuser bash -c "cd '$T' && bash '$D/notes.sh' \\"\\$@\\"" _ "$@" 2>&1; }
            [ "$(r count)" = "0" ] || fail "notes.txt yoʻq paytda count 0 chiqarishi kerak."
            [ -z "$(r list)" ] || fail "notes.txt yoʻq paytda list hech narsa chiqarmasligi kerak."
            [ -z "$(r add 'non olish')" ] || fail "add hech narsa chiqarmasligi kerak."
            r add "sut va tuxum" >/dev/null; r add "kod yozish" >/dev/null
            [ "$(r count)" = "3" ] || fail "3 ta qayd qoʻshilgandan keyin count 3 emas."
            want=$'1. non olish\\n2. sut va tuxum\\n3. kod yozish'
            [ "$(r list)" = "$want" ] || fail "$(printf 'list kutilgan:\\n%s\\nolingan:\\n%s' "$want" "$(r list)")"
            [ "$(r foo)" = "Foydalanish: notes.sh {add|list|count}" ] || fail "Nomaʼlum buyruq uchun foydalanish xabari notoʻgʻri."
            asuser bash -c "cd '$T' && bash '$D/notes.sh'" >/dev/null 2>&1; [ $? = 1 ] || fail "Argumentsiz kod 1 boʻlishi kerak."
        """,
    },
    {
        "slug": "passgen",
        "title": "Parol generatori",
        "section": S8,
        "difficulty": "hard",
        "type": "task",
        "readme": """
            passgen.sh [UZUNLIK] yozing. U /dev/urandom dan foydalanib faqat
            A-Z, a-z, 0-9 belgilaridan iborat tasodifiy parol chiqarsin.
              UZUNLIK berilmasa 16
              UZUNLIK 8 dan kichik boʻlsa: "Xato: kamida 8 belgi" va kod 1
        """,
        "hints": ["tr -dc 'A-Za-z0-9' < /dev/urandom | head -c \"$len\"", "[ \"$len\" -lt 8 ]"],
        "check": """
            _need passgen.sh
            a=$(asuser bash "$D/passgen.sh" 20 2>&1); b=$(asuser bash "$D/passgen.sh" 20 2>&1)
            [ ${#a} -eq 20 ] || fail "passgen.sh 20 uzunligi 20 emas (olingan: ${#a})."
            echo "$a" | grep -Eq '^[A-Za-z0-9]+$' || fail "Parolda ruxsat etilmagan belgilar bor."
            [ "$a" != "$b" ] || fail "Ikki marta ishga tushganda bir xil parol chiqdi: u tasodifiy emas."
            d=$(asuser bash "$D/passgen.sh" 2>&1); [ ${#d} -eq 16 ] || fail "Uzunlik berilmasa 16 boʻlishi kerak."
            expect "Xato: kamida 8 belgi" passgen.sh 5
            [ "$(status passgen.sh 7)" = 1 ] || fail "7 uchun kod 1 boʻlishi kerak."
        """,
    },
    {
        "slug": "disk-guard",
        "title": "Papka hajmi nazoratchisi",
        "section": S8,
        "difficulty": "hard",
        "type": "task",
        "readme": """
            guard.sh PAPKA LIMIT yozing. LIMIT baytlarda. Papkaning umumiy hajmini
            du -sb bilan oling va:
              hajm LIMIT dan katta boʻlsa:  OGOHLANTIRISH: <hajm> > <limit>   (kod 2)
              aks holda:                    OK: <hajm>                        (kod 0)
              papka yoʻq boʻlsa:            Xato: papka topilmadi             (kod 1)
        """,
        "hints": ["size=$(du -sb \"$1\" | awk '{print $1}')", "[ \"$size\" -gt \"$2\" ]"],
        "check": """
            """ + TMP + """
            mkdir -p "$T/d"; head -c 50000 /dev/zero >"$T/d/big"; chmod -R a+rX "$T"
            s=$(du -sb "$T/d" | awk '{print $1}')
            expect "OK: $s" guard.sh "$T/d" 1000000
            expect "OGOHLANTIRISH: $s > 1000" guard.sh "$T/d" 1000
            [ "$(status guard.sh "$T/d" 1000)" = 2 ] || fail "Limitdan oshganda kod 2 boʻlishi kerak."
            [ "$(status guard.sh "$T/d" 1000000)" = 0 ] || fail "Limit ichida kod 0 boʻlishi kerak."
            expect "Xato: papka topilmadi" guard.sh "$T/nope" 10
            [ "$(status guard.sh "$T/nope" 10)" = 1 ] || fail "Papka yoʻq boʻlsa kod 1 boʻlishi kerak."
        """,
    },
]

SOLVES = {
    "hello": "printf '#!/bin/bash\\necho \"Salom, Conos!\"\\n' > hello.sh && chmod +x hello.sh && ./verify",
    "subst": "printf '#!/bin/bash\\nn=$(ls /etc/radar-files | wc -l)\\necho \"Fayllar soni: $n\"\\n' > count.sh && ./verify",
    "calc": r"""cat > calc.sh <<'EOF'
echo "yigʻindi: $(( $1 + $2 ))"
echo "ayirma: $(( $1 - $2 ))"
echo "koʻpaytma: $(( $1 * $2 ))"
echo "boʻlinma: $(( $1 / $2 ))"
EOF
./verify""",
    "args": r"""cat > args.sh <<'EOF'
[ $# -eq 0 ] && { echo "argument yoʻq"; exit 1; }
echo "soni: $#"; echo "birinchi: $1"; echo "oxirgi: ${!#}"
EOF
./verify""",
    "exit-code": "printf 'id \"$1\" &>/dev/null && exit 0 || exit 1\\n' > user-exists.sh && ./verify",
    "read": "printf 'read -r name\\necho \"Salom, $name!\"\\n' > greet.sh && ./verify",
    "backup": r"""cat > backup.sh <<'EOF'
#!/bin/bash
[ -d "$1" ] || { echo "Xato: papka topilmadi"; exit 1; }
mkdir -p backups
ts=$(date +%Y%m%d_%H%M%S)
n=$(basename "$1")
tar -czf "backups/${n}_$ts.tar.gz" -C "$(dirname "$1")" "$n"
EOF
./verify""",
    "what-is": r"""cat > what.sh <<'EOF'
if [ -f "$1" ]; then echo fayl; elif [ -d "$1" ]; then echo papka; else echo yoʻq; fi
EOF
./verify""",
    "sign": r"""cat > sign.sh <<'EOF'
if [ "$1" -gt 0 ]; then echo musbat; elif [ "$1" -lt 0 ]; then echo manfiy; else echo nol; fi
[ $(( $1 % 2 )) -eq 0 ] && echo juft || echo toq
EOF
./verify""",
    "grade": r"""cat > grade.sh <<'EOF'
s=$1
if [ "$s" -lt 0 ] || [ "$s" -gt 100 ]; then echo xato; exit 1
elif [ "$s" -ge 90 ]; then echo A
elif [ "$s" -ge 80 ]; then echo B
elif [ "$s" -ge 70 ]; then echo C
else echo F; fi
EOF
./verify""",
    "and-or": r"""cat > first-line.sh <<'EOF'
if [ -f "$1" ] && [ -r "$1" ]; then head -n1 "$1"; else echo "oʻqib boʻlmaydi"; exit 1; fi
EOF
./verify""",
    "has-tool": "printf 'command -v \"$1\" &>/dev/null && echo bor || echo yoʻq\\n' > has.sh && ./verify",
    "for-files": r"""cat > lines.sh <<'EOF'
for f in "$1"/*.txt; do echo "$(basename "$f"): $(wc -l < "$f")"; done
EOF
./verify""",
    "while-read": r"""cat > bash-users.sh <<'EOF'
while IFS=: read -r name _ _ _ _ _ shell; do [ "$shell" = /bin/bash ] && echo "$name"; done < "$1"
EOF
./verify""",
    "range": r"""cat > range.sh <<'EOF'
[ "$1" -gt "$2" ] && { echo xato; exit 1; }
step=${3:-1}; out=""
for ((i=$1; i<=$2; i+=step)); do out="$out $i"; done
echo ${out# }
EOF
./verify""",
    "menu": r"""cat > total.sh <<'EOF'
t=0
while read -r cmd arg; do
  case "$cmd" in
    add) t=$((t + arg)) ;;
    skip) continue ;;
    stop) break ;;
    *) echo "nomaʼlum: $cmd${arg:+ $arg}" ;;
  esac
done
echo "jami: $t"
EOF
./verify""",
    "functions": r"""cat > num.sh <<'EOF'
square() { echo $(( $1 * $1 )); }
parity() { [ $(( $1 % 2 )) -eq 0 ] && echo juft || echo toq; }
echo "$1 ning kvadrati $(square "$1"), $(parity "$1")"
EOF
./verify""",
    "dispatcher": r"""cat > notes.sh <<'EOF'
add_note() { echo "$1" >> notes.txt; }
list_notes() { [ -f notes.txt ] || return 0; n=0; while IFS= read -r l; do n=$((n+1)); echo "$n. $l"; done < notes.txt; }
count_notes() { [ -f notes.txt ] && wc -l < notes.txt || echo 0; }
usage() { echo "Foydalanish: notes.sh {add|list|count}"; exit 1; }
case "$1" in add) add_note "$2" ;; list) list_notes ;; count) count_notes ;; *) usage ;; esac
EOF
./verify""",
    "passgen": r"""cat > passgen.sh <<'EOF'
len=${1:-16}
[ "$len" -lt 8 ] && { echo "Xato: kamida 8 belgi"; exit 1; }
tr -dc 'A-Za-z0-9' < /dev/urandom | head -c "$len"; echo
EOF
./verify""",
    "disk-guard": r"""cat > guard.sh <<'EOF'
[ -d "$1" ] || { echo "Xato: papka topilmadi"; exit 1; }
size=$(du -sb "$1" | awk '{print $1}')
if [ "$size" -gt "$2" ]; then echo "OGOHLANTIRISH: $size > $2"; exit 2; fi
echo "OK: $size"
EOF
./verify""",
}
