"""Linux Basics I, part 1: introduction, command line, manuals (RED-0 01.01-01.03)."""

PACK = {
    "name": "linux-1-cli",
    "short": "l1cli",
    "display": "Linux Basics I · 1. Buyruqlar qatori",
    "summary": "Linuxga kirish, navigatsiya, ls, fayl oʻqish va man sahifalari: 17 ta stansiya.",
    "description": """
        Terminalda birinchi qadamlar: Linux tarixi, pwd va cd, mutlaq va nisbiy
        yoʻllar, ls variantlari, yashirin fayllar, cat, less, head, tail hamda
        man sahifalari, ularning boʻlimlari va --help.
    """,
    "source": "Linux Basics I, 01-03 darslar",
    "tags": ["linux", "cli", "navigation", "man"],
    "packages": [],
}

S1 = "01 · Linuxga kirish"
S2 = "02 · Buyruqlar qatori asoslari"
S3 = "03 · Qoʻllanmalar va yordam"

STATIONS = [
    # ---------------- 01 Introduction ----------------
    {
        "slug": "linux-history",
        "title": "Linux tarixi",
        "section": S1,
        "difficulty": "easy",
        "type": "quiz",
        "readme": """
            Linux qayerdan paydo boʻlgan? Darsdagi tarixni eslang va ./ask savollariga
            javob bering. Javoblar bitta soʻz yoki ism.
        """,
        "answers": [
            ("Linux yadrosini 1991 yilda kim yozishni boshlagan? (ism va familiya)", ["linus torvalds", "torvalds"]),
            ("Linux yadrosi qaysi turdagi yadro: monolit yoki mikroyadro?", ["monolit", "monolithic"]),
            ("Linux ilhom olgan, Andrew Tanenbaum yaratgan oʻquv tizimi qaysi?", ["minix"]),
            ("Bepul dasturlar toʻplamini yaratgan, Richard Stallman boshlagan loyiha?", ["gnu"]),
            ("Yadro, dasturlar va paket menejeridan iborat tayyor Linux nima deb ataladi?", ["distributiv", "distribution", "distro"]),
            ("Kali Linux qaysi distributiv asosida qurilgan?", ["debian"]),
        ],
    },
    # ---------------- 02 Command line basics ----------------
    {
        "slug": "where-am-i",
        "title": "Men qayerdaman?",
        "section": S2,
        "difficulty": "easy",
        "type": "keyword",
        "keyword": "{D}/tunnels/north/deep/vault",
        "readme": """
            tunnels/ ichida koʻp papka bor. Ulardan birida "you-are-here" degan fayl
            yotibdi. Oʻsha papkaga cd bilan kiring.

            Kalit soʻz: shu papkaning toʻliq (mutlaq) yoʻli. Uni pwd chiqarib beradi.
        """,
        "hints": ["cd bilan papkalarga kiring, ls bilan qarang.", "Kerakli papkada pwd ni ishga tushiring."],
        "setup": """
            mkdir -p "$D"/tunnels/{north/deep/vault,north/shallow,south/deep,south/cave,east,west/old}
            echo "Shu papkaning toʻliq yoʻli kalit soʻz. pwd ni ishga tushiring." >"$D/tunnels/north/deep/vault/you-are-here"
            for d in north/shallow south/deep south/cave east west/old; do echo "bu yerda emas" >"$D/tunnels/$d/empty.txt"; done
        """,
    },
    {
        "slug": "dot-slash",
        "title": "Dasturni ./ bilan ishga tushirish",
        "section": S2,
        "difficulty": "easy",
        "type": "keyword",
        "keyword": "dot_slash_runs_local",
        "readme": """
            Bu papkada "opener" degan dastur bor. Uni shunchaki "opener" deb yozsangiz,
            qobiq topa olmaydi, chunki Linux joriy papkani PATH da qidirmaydi.

            Joriy papkadagi dasturni toʻgʻri ishga tushiring: u kalit soʻzni chiqaradi.
        """,
        "hints": ["Joriy papkadagi dastur oldiga ./ qoʻyiladi."],
        "setup": """
            printf '#!/bin/bash\\necho "Kalit soʻz: dot_slash_runs_local"\\n' >"$D/opener"
            chmod 755 "$D/opener"
        """,
    },
    {
        "slug": "absolute-path",
        "title": "Mutlaq yoʻl",
        "section": S2,
        "difficulty": "easy",
        "type": "keyword",
        "keyword": "root_slash_starts_here",
        "readme": """
            Kalit soʻz shu fayl ichida:  /opt/lab-data/absolute/KEY

            Bu yoʻl / bilan boshlanadi, demak qayerda turganingizdan qatʼi nazar
            ishlaydi. Faylni oʻqing.
        """,
        "setup": """
            mkdir -p /opt/lab-data/absolute
            echo "root_slash_starts_here" >/opt/lab-data/absolute/KEY
            chmod -R a+rX /opt/lab-data
        """,
    },
    {
        "slug": "relative-path",
        "title": "Nisbiy yoʻl",
        "section": S2,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "two_dots_go_up",
        "readme": """
            cd start/a/b/c ga kiring va u yerdagi NOTE ni oʻqing. Unda faylga nisbiy
            yoʻl yozilgan. Oʻsha yoʻlni aynan c papkasidan turib ishlating.

            Har bir .. bir daraja yuqoriga olib chiqadi.
        """,
        "hints": ["../.. ikki daraja yuqori degani."],
        "setup": """
            mkdir -p "$D"/start/a/b/c "$D"/start/a/x/y "$D"/start/x/y
            echo "Kerakli fayl: ../../x/y/key.txt" >"$D/start/a/b/c/NOTE"
            echo "two_dots_go_up" >"$D/start/a/x/y/key.txt"
            echo "Bu notoʻgʻri joy." >"$D/start/x/y/key.txt"
        """,
    },
    {
        "slug": "path-math",
        "title": "Yoʻllarni hisoblash",
        "section": S2,
        "difficulty": "medium",
        "type": "quiz",
        "readme": """
            Kompyutersiz, faqat oʻylab hisoblang: berilgan nisbiy yoʻl qaysi mutlaq
            yoʻlga olib boradi? Javobni / bilan boshlab yozing.
        """,
        "answers": [
            ("Siz /home/user dasiz. ../file.txt qaysi mutlaq yoʻl?", ["/home/file.txt"]),
            ("Siz /var/log/apt dasiz. ../../lib qaysi mutlaq yoʻl?", ["/var/lib"]),
            ("Siz /etc dasiz. ./ssh/sshd_config qaysi mutlaq yoʻl?", ["/etc/ssh/sshd_config"]),
            ("Foydalanuvchi user uchun ~/Documents qaysi mutlaq yoʻl?", ["/home/user/documents"]),
            ("Siz /usr/share/man dasiz. ../../../tmp qaysi mutlaq yoʻl?", ["/tmp"]),
        ],
    },
    {
        "slug": "hidden-files",
        "title": "Yashirin fayllar",
        "section": S2,
        "difficulty": "easy",
        "type": "keyword",
        "keyword": "dotfiles_hide_from_ls",
        "readme": """
            Oddiy ls bu papkada faqat bitta faylni koʻrsatadi. Aslida bu yerda
            nuqta bilan boshlanadigan yashirin narsalar ham bor.

            Hammasini koʻring va kalit soʻzni toping.
        """,
        "hints": ["ls ga barcha fayllarni koʻrsatadigan variant bering."],
        "setup": """
            echo "Bu yerda hech narsa yoʻq. Yaxshiroq qarang." >"$D/nothing-here.txt"
            mkdir -p "$D/.secret"
            echo "dotfiles_hide_from_ls" >"$D/.secret/.key"
            echo "bu emas" >"$D/.decoy"
        """,
    },
    {
        "slug": "long-listing",
        "title": "Uzun roʻyxat: egasi",
        "section": S2,
        "difficulty": "easy",
        "type": "keyword",
        "keyword": "owned-by-root",
        "readme": """
            files/ ichida 30 ta fayl bor. Ularning hammasi sizga (user) tegishli,
            faqat bittasi root ga tegishli.

            Kalit soʻz: oʻsha faylning nomi. Fayl egasini koʻrsatadigan roʻyxat kerak.
        """,
        "hints": ["ls -l har bir faylning egasini koʻrsatadi."],
        "setup": """
            mkdir -p "$D/files"
            for i in $(seq -w 1 30); do echo "fayl $i" >"$D/files/report-$i.txt"; done
            echo "root fayli" >"$D/files/owned-by-root"
        """,
        "post": """
            chown root:root "$D/files/owned-by-root"
            chmod 644 "$D/files/owned-by-root"
        """,
    },
    {
        "slug": "sizes",
        "title": "Eng katta fayl",
        "section": S2,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "heavy_one_wins",
        "readme": """
            logs/ ichidagi fayllardan eng kattasini toping va uni oʻqing.
            Kalit soʻz oʻsha faylning birinchi qatorida.

            ls ning hajmni odam oʻqiy oladigan koʻrinishda chiqaradigan va hajm
            boʻyicha saralaydigan variantlari bor.
        """,
        "hints": ["ls -lhS"],
        "setup": """
            mkdir -p "$D/logs"
            for i in $(seq 1 12); do head -c $((i * 700)) /dev/zero | tr '\\0' 'x' >"$D/logs/app-$i.log"; done
            { echo "heavy_one_wins"; head -c 40000 /dev/zero | tr '\\0' 'y'; } >"$D/logs/app-old.log"
        """,
    },
    {
        "slug": "newest-file",
        "title": "Eng yangi fayl",
        "section": S2,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "fresh_off_the_press",
        "readme": """
            inbox/ ichida 20 ta xat bor. Eng oxirgi oʻzgartirilganini oʻqing:
            kalit soʻz oʻsha yerda.

            ls vaqt boʻyicha saralashni ham biladi.
        """,
        "hints": ["ls -lt eng yangisini birinchi qoʻyadi."],
        "setup": """
            mkdir -p "$D/inbox"
            for i in $(seq 1 20); do echo "eski xat $i" >"$D/inbox/mail-$(printf %02d $((21 - i))).txt"; touch -d "2025-0$(( (i % 9) + 1 ))-1$((i % 9)) 10:00" "$D/inbox/mail-$(printf %02d $((21 - i))).txt"; done
            echo "fresh_off_the_press" >"$D/inbox/mail-07.txt"
            touch -d "2026-12-01 09:00" "$D/inbox/mail-07.txt"
        """,
    },
    {
        "slug": "recursive-list",
        "title": "Ichma-ich papkalar",
        "section": S2,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "recursion_finds_all",
        "readme": """
            archive/ ichida papkalar papkalar ichida. Qayerdadir "key" degan fayl bor.

            Har bir papkaga birma-bir kirmang: ls hamma ichki papkalarni bir yoʻla
            koʻrsata oladi.
        """,
        "hints": ["ls -R"],
        "setup": """
            for a in 2019 2020 2021 2022; do for b in q1 q2 q3 q4; do mkdir -p "$D/archive/$a/$b"; echo "hisobot" >"$D/archive/$a/$b/report.txt"; done; done
            echo "recursion_finds_all" >"$D/archive/2021/q3/key"
        """,
    },
    {
        "slug": "cat-parts",
        "title": "Boʻlaklarni birlashtirish",
        "section": S2,
        "difficulty": "easy",
        "type": "keyword",
        "keyword": "cat_joins_files",
        "readme": """
            Kalit soʻz uch boʻlakka boʻlingan: part1, part2, part3. cat bir nechta
            faylni ketma-ket chiqara oladi. Uchalasini birga chiqaring va boʻlaklarni
            qoʻshib yozing (boʻshliqsiz).
        """,
        "setup": """
            printf 'cat_'   >"$D/part1"
            printf 'joins_' >"$D/part2"
            printf 'files'  >"$D/part3"
        """,
    },
    {
        "slug": "head-start",
        "title": "Fayl boshi",
        "section": S2,
        "difficulty": "easy",
        "type": "keyword",
        "keyword": "head_reads_first",
        "readme": """
            big.log da 5000 qator bor. Kalit soʻz 3-qatorda. Butun faylni ekranga
            toʻkmasdan faqat boshini koʻring.
        """,
        "hints": ["head -n 5 big.log"],
        "setup": """
            { echo "log boshlanishi"; echo "versiya 2.1"; echo "KEY=head_reads_first"; for i in $(seq 4 5000); do echo "qator $i: hammasi joyida"; done; } >"$D/big.log"
        """,
    },
    {
        "slug": "tail-end",
        "title": "Fayl oxiri",
        "section": S2,
        "difficulty": "easy",
        "type": "keyword",
        "keyword": "tail_reads_last",
        "readme": """
            server.log ning eng oxirgi qatori kerak. Fayl juda uzun.
        """,
        "hints": ["tail -n 1"],
        "setup": """
            { for i in $(seq 1 8000); do echo "soʻrov $i: 200 OK"; done; echo "KEY=tail_reads_last"; } >"$D/server.log"
        """,
    },
    {
        "slug": "line-number",
        "title": "1337-qator",
        "section": S2,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "exact_line_1337",
        "readme": """
            numbers.txt dagi aynan 1337-qatorda kalit soʻz turibdi.

            head va tail ni birga ishlatib, faqat shu qatorni chiqaring.
        """,
        "hints": ["head -n 1337 numbers.txt | tail -n 1"],
        "setup": """
            for i in $(seq 1 3000); do if [ "$i" = 1337 ]; then echo "exact_line_1337"; else echo "qator-$i-$RANDOM"; fi; done >"$D/numbers.txt"
        """,
    },
    {
        "slug": "less-search",
        "title": "less ichida qidirish",
        "section": S2,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "slash_searches_in_less",
        "readme": """
            manual.txt ni less bilan oching. Qayerdadir "MARKER" soʻzi bor, kalit
            soʻz uning yonida.

            less ichida / bosib soʻz yozsangiz, qidiradi. n keyingisiga oʻtadi, q chiqadi.
        """,
        "hints": ["less manual.txt, keyin /MARKER va Enter."],
        "setup": """
            python3 - "$D/manual.txt" <<'PY'
            import random, sys
            random.seed(7)
            words = "tizim fayl papka buyruq qobiq jarayon tarmoq foydalanuvchi ruxsat jurnal".split()
            lines = [" ".join(random.choice(words) for _ in range(10)) for _ in range(4000)]
            lines[2718] = "MARKER: slash_searches_in_less"
            open(sys.argv[1], "w").write("\\n".join(lines) + "\\n")
            PY
        """,
    },
    # ---------------- 03 Manuals and help ----------------
    {
        "slug": "man-sections",
        "title": "Man sahifa boʻlimlari",
        "section": S3,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "section_five_is_config",
        "readme": """
            Tizimda "cnlab" uchun ikkita qoʻllanma sahifasi bor: biri buyruq haqida
            (1-boʻlim), ikkinchisi uning sozlama fayli haqida (5-boʻlim).

            man cnlab faqat birinchisini ochadi. Kalit soʻz sozlama fayli sahifasida.
        """,
        "hints": ["man 5 cnlab"],
        "setup": """
            mkdir -p /usr/local/share/man/man1 /usr/local/share/man/man5
            cat >/usr/local/share/man/man1/cnlab.1 <<'MAN'
            .TH CNLAB 1 "2026" "Conos" "Conos Lab"
            .SH NAME
            cnlab \\- Conos oʻquv dasturi
            .SH DESCRIPTION
            Bu buyruq sahifasi. Sozlama fayli haqidagi sahifa boshqa boʻlimda.
            .SH SEE ALSO
            .BR cnlab (5)
            MAN
            cat >/usr/local/share/man/man5/cnlab.5 <<'MAN'
            .TH CNLAB 5 "2026" "Conos" "Conos Lab"
            .SH NAME
            cnlab.conf \\- cnlab sozlama fayli
            .SH DESCRIPTION
            Kalit soʻz: section_five_is_config
            MAN
        """,
    },
    {
        "slug": "man-k",
        "title": "Kalit soʻz boʻyicha qoʻllanma qidirish",
        "section": S3,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "apropos_knows_everything",
        "readme": """
            Tizimda nomini bilmaydigan bitta buyruqning qoʻllanmasi bor. Faqat
            tavsifida "xazina" (treasure) soʻzi borligi maʼlum.

            Qoʻllanmalarni kalit soʻz boʻyicha qidiring, sahifani toping va oching.
        """,
        "hints": ["man -k treasure", "Topilgan sahifani man <nom> bilan oching."],
        "setup": """
            cat >/usr/local/share/man/man1/zvault.1 <<'MAN'
            .TH ZVAULT 1 "2026" "Conos" "Conos Lab"
            .SH NAME
            zvault \\- treasure keeper for the Conos lab (xazina saqlovchi)
            .SH DESCRIPTION
            Kalit soʻz: apropos_knows_everything
            MAN
        """,
    },
    {
        "slug": "help-flag",
        "title": "--help orqali yashirin variant",
        "section": S3,
        "difficulty": "easy",
        "type": "keyword",
        "keyword": "help_lists_options",
        "readme": """
            lab-tool buyrugʻi oddiy ishga tushirilsa, hech narsa demaydi. Uning
            qanday variantlari borligini --help yoki -h bilan bilib oling, keyin
            kerakli variant bilan ishga tushiring.
        """,
        "hints": ["lab-tool --help"],
        "setup": """
            cat >/usr/local/bin/lab-tool <<'SH'
            #!/bin/bash
            case "${1:-}" in
              -h|--help) printf 'Foydalanish: lab-tool [VARIANT]\\n  -h, --help     shu yordamni chiqarish\\n  -v, --version  versiyani chiqarish\\n      --reveal   kalit soʻzni chiqarish\\n' ;;
              -v|--version) echo "lab-tool 1.0" ;;
              --reveal) echo "Kalit soʻz: help_lists_options" ;;
              *) ;;
            esac
            SH
            chmod 755 /usr/local/bin/lab-tool
        """,
    },
    {
        "slug": "man-quiz",
        "title": "Qoʻllanmalar testi",
        "section": S3,
        "difficulty": "easy",
        "type": "quiz",
        "readme": """
            Man sahifalari va yordam haqida savollar. Kerak boʻlsa, boshqa terminalda
            man man ni oching.
        """,
        "answers": [
            ("Foydalanuvchi buyruqlari man sahifalarning nechanchi boʻlimida?", ["1"]),
            ("Tizim chaqiruvlari (system calls) nechanchi boʻlimda?", ["2"]),
            ("Sozlama fayllari formati nechanchi boʻlimda?", ["5"]),
            ("Tizim maʼmuriyati buyruqlari nechanchi boʻlimda?", ["8"]),
            ("Qoʻllanmalarni kalit soʻz boʻyicha qidiradigan man varianti?", ["-k", "man -k"]),
            ("man ichida pastga qarab qidirish uchun qaysi belgi bosiladi?", ["/"]),
        ],
    },
]

PACK["post"] = """
    mandb -q 2>/dev/null || true
"""

# How a student solves each station (used by test_pack.py, never shipped).
SOLVES = {
    "where-am-i": 'cd "$(dirname "$(find tunnels -name you-are-here)")" && k=$(pwd) && cd - >/dev/null && ./checker "$k"',
    "dot-slash": './checker "$(./opener | sed "s/.*: //")"',
    "absolute-path": './checker "$(cat /opt/lab-data/absolute/KEY)"',
    "relative-path": 'cd start/a/b/c && k=$(cat ../../x/y/key.txt) && cd - >/dev/null && ./checker "$k"',
    "hidden-files": './checker "$(cat .secret/.key)"',
    "long-listing": './checker "$(ls -l files | awk \'$3=="root"{print $NF}\')"',
    "sizes": './checker "$(head -1 "logs/$(ls -S logs | head -1)")"',
    "newest-file": './checker "$(cat "inbox/$(ls -t inbox | head -1)")"',
    "recursive-list": './checker "$(cat "$(find archive -name key)")"',
    "cat-parts": './checker "$(cat part1 part2 part3)"',
    "head-start": './checker "$(head -n 3 big.log | tail -1 | cut -d= -f2)"',
    "tail-end": './checker "$(tail -n 1 server.log | cut -d= -f2)"',
    "line-number": './checker "$(head -n 1337 numbers.txt | tail -n 1)"',
    "less-search": './checker "$(grep MARKER manual.txt | sed "s/MARKER: //")"',
    "man-sections": './checker "$(man 5 cnlab 2>/dev/null | grep -o "section_five[a-z_]*")"',
    "man-k": 'p=$(man -k treasure | awk \'{print $1}\' | head -1) && ./checker "$(man "$p" 2>/dev/null | grep -o "apropos_[a-z_]*")"',
    "help-flag": './checker "$(lab-tool --reveal | sed "s/.*: //")"',
}
