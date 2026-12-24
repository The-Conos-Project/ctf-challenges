"""Linux Basics I, part 3: file management, links, wildcards, finding files (RED-0 01.06)."""

PACK = {
    "name": "linux-1-files",
    "short": "l1files",
    "display": "Linux Basics I · 3. Fayllar bilan ishlash",
    "summary": "touch, mkdir, rm, mv, cp, simvolik va qattiq havolalar, joker belgilar, find, locate, which: 23 ta stansiya.",
    "description": """
        Fayl va papkalarni yaratish, koʻchirish, nusxalash va oʻchirish;
        yumshoq va qattiq havolalar; * ? [] {} joker belgilari; fayllarni
        nomi, hajmi, egasi va vaqti boʻyicha find, locate va which bilan topish.
        Koʻp stansiyalar amaliy: ishni bajarasiz, ./verify tekshiradi.
    """,
    "source": "Linux Basics I, 06-dars",
    "tags": ["linux", "files", "links", "glob", "find"],
    "packages": [],
}

S1 = "06.1 · Yaratish va oʻchirish"
S2 = "06.2 · Havolalar"
S3 = "06.3 · Joker belgilar"
S4 = "06.4 · Fayllarni topish"

STATIONS = [
    # ---------------- create / delete ----------------
    {
        "slug": "touch-mkdir",
        "title": "Loyiha skeleti",
        "section": S1,
        "difficulty": "easy",
        "type": "task",
        "readme": """
            Shu papka ichida quyidagi tuzilmani yarating:

              project/
                src/main.py      (boʻsh fayl)
                docs/README.md   (boʻsh fayl)
                tests/unit/      (papka)

            Kerakli buyruqlar: mkdir -p va touch.
        """,
        "hints": ["mkdir -p project/src project/docs project/tests/unit", "touch project/src/main.py project/docs/README.md"],
        "check": """
            [ -d project/tests/unit ] || fail "project/tests/unit papkasi yoʻq."
            [ -f project/src/main.py ] || fail "project/src/main.py fayli yoʻq."
            [ -f project/docs/README.md ] || fail "project/docs/README.md fayli yoʻq."
        """,
    },
    {
        "slug": "rm-tmp",
        "title": "Keraksiz fayllarni oʻchirish",
        "section": S1,
        "difficulty": "easy",
        "type": "task",
        "readme": """
            junk/ papkasida 60 ta .tmp fayl va 5 ta muhim .txt fayl aralashib ketgan.

            Topshiriq: barcha .tmp fayllarni bitta buyruq bilan oʻchiring, .txt
            fayllarga tegmang.
        """,
        "hints": ["rm junk/*.tmp"],
        "setup": """
            mkdir -p "$D/junk"
            for i in $(seq 1 60); do echo tmp >"$D/junk/cache-$i.tmp"; done
            for n in budget plan notes contacts todo; do echo "muhim" >"$D/junk/$n.txt"; done
        """,
        "check": """
            n=$(find junk -name '*.tmp' | wc -l)
            [ "$n" -eq 0 ] || fail "junk/ da hali $n ta .tmp fayl bor."
            for f in budget plan notes contacts todo; do [ -f "junk/$f.txt" ] || fail "junk/$f.txt oʻchib ketgan. Uni oʻchirmaslik kerak edi."; done
        """,
    },
    {
        "slug": "rmdir",
        "title": "Boʻsh papkalarni tozalash",
        "section": S1,
        "difficulty": "medium",
        "type": "task",
        "readme": """
            cleanup/ ichida 8 ta papka bor. Ulardan baʼzilari boʻsh, baʼzilarida
            fayl bor. Faqat boʻsh papkalarni oʻchiring.

            rmdir boʻsh boʻlmagan papkani oʻchirishdan bosh tortadi: bu sizni
            xatodan saqlaydi.
        """,
        "hints": ["rmdir cleanup/* (boʻsh boʻlmaganlari uchun xato chiqadi, bu normal)."],
        "setup": """
            for d in a b c d e f g h; do mkdir -p "$D/cleanup/$d"; done
            for d in b e g; do echo data >"$D/cleanup/$d/keep.txt"; done
        """,
        "check": """
            for d in a c d f h; do [ ! -e "cleanup/$d" ] || fail "cleanup/$d boʻsh, uni oʻchirish kerak."; done
            for d in b e g; do [ -f "cleanup/$d/keep.txt" ] || fail "cleanup/$d boʻsh emas edi, unga tegmaslik kerak."; done
        """,
    },
    {
        "slug": "mv-rename",
        "title": "Qayta nomlash va koʻchirish",
        "section": S1,
        "difficulty": "easy",
        "type": "task",
        "readme": """
            draft_final_v2_REAL_final.txt degan fayl bor. Uni done/ papkasiga
            report.txt nomi bilan koʻchiring. Joyida eski nom qolmasin.
        """,
        "hints": ["mv draft_final_v2_REAL_final.txt done/report.txt"],
        "setup": """
            mkdir -p "$D/done"
            echo "Choraklik hisobot" >"$D/draft_final_v2_REAL_final.txt"
        """,
        "check": """
            [ ! -e draft_final_v2_REAL_final.txt ] || fail "Eski fayl hali joyida. mv ishlating, cp emas."
            [ -f done/report.txt ] || fail "done/report.txt topilmadi."
            grep -q "Choraklik hisobot" done/report.txt || fail "done/report.txt ichidagi matn oʻzgarib ketgan."
        """,
    },
    {
        "slug": "cp-recursive",
        "title": "Papkaning zaxira nusxasi",
        "section": S1,
        "difficulty": "medium",
        "type": "task",
        "readme": """
            config/ papkasida ichma-ich sozlama fayllari bor. Undan config.bak/
            nomli toʻliq nusxa oling. Asl papka joyida qolsin.
        """,
        "hints": ["cp oddiy holda papkani nusxalamaydi: -r kerak."],
        "setup": """
            mkdir -p "$D/config/nginx/sites" "$D/config/app"
            echo "worker_processes 4;" >"$D/config/nginx/nginx.conf"
            echo "server { listen 80; }" >"$D/config/nginx/sites/default"
            echo "debug=false" >"$D/config/app/app.ini"
        """,
        "check": """
            [ -d config ] || fail "Asl config/ papkasi yoʻqolgan."
            [ -d config.bak ] || fail "config.bak/ topilmadi."
            [ -d config.bak/config ] && fail "config.bak ichida yana config/ bor. Nusxani config.bak ning oʻzi qiling."
            diff -rq config config.bak >/dev/null 2>&1 || fail "config.bak config bilan bir xil emas."
        """,
    },
    {
        "slug": "cp-preserve",
        "title": "Vaqtni saqlab nusxalash",
        "section": S1,
        "difficulty": "medium",
        "type": "task",
        "readme": """
            evidence.log 2024-yilda oʻzgartirilgan. Tergovda bu sana muhim. Undan
            evidence.copy nomli nusxa oling, lekin nusxaning oʻzgartirilgan vaqti
            asl fayl bilan bir xil boʻlsin.

            Oddiy cp yangi vaqt qoʻyadi. cp ning atributlarni saqlaydigan
            variantini man cp dan toping.
        """,
        "hints": ["cp -p"],
        "setup": """
            echo "2024-03-14 02:11 login root from 10.0.0.66" >"$D/evidence.log"
            touch -d "2024-03-14 02:12" "$D/evidence.log"
        """,
        "check": """
            [ -f evidence.copy ] || fail "evidence.copy topilmadi."
            [ "$(stat -c %Y evidence.copy)" = "$(stat -c %Y evidence.log)" ] || fail "Nusxaning vaqti asl fayldan farq qiladi."
            cmp -s evidence.copy evidence.log || fail "Nusxa ichidagi matn asl fayl bilan bir xil emas."
        """,
    },
    # ---------------- links ----------------
    {
        "slug": "symlink-follow",
        "title": "Havola zanjiri",
        "section": S2,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "build-7f3a9c",
        "readme": """
            "current" bu simvolik havola. U boshqa havolaga, u yana boshqasiga
            ishora qiladi. Zanjir oxirida haqiqiy papka bor.

            Kalit soʻz: zanjir oxiridagi haqiqiy papkaning nomi (yoʻlsiz).
        """,
        "hints": ["ls -l current", "readlink -f current"],
        "setup": """
            mkdir -p "$D/releases/build-7f3a9c" "$D/releases/build-1d2e3f"
            ln -s releases/build-7f3a9c "$D/stable"
            ln -s stable "$D/latest"
            ln -s latest "$D/current"
        """,
    },
    {
        "slug": "symlink-create",
        "title": "Yumshoq havola yaratish",
        "section": S2,
        "difficulty": "easy",
        "type": "task",
        "readme": """
            releases/ ichida v1, v2, v3 papkalari bor. "live" nomli simvolik
            havola yarating, u releases/v3 ga ishora qilsin.
        """,
        "hints": ["ln -s releases/v3 live"],
        "setup": """
            mkdir -p "$D/releases/v1" "$D/releases/v2" "$D/releases/v3"
            echo "v3" >"$D/releases/v3/VERSION"
        """,
        "check": """
            [ -L live ] || fail "live simvolik havola emas (yoki yoʻq)."
            [ "$(readlink -f live)" = "$D/releases/v3" ] || fail "live releases/v3 ga ishora qilmayapti."
        """,
    },
    {
        "slug": "hardlink-create",
        "title": "Qattiq havola yaratish",
        "section": S2,
        "difficulty": "medium",
        "type": "task",
        "readme": """
            data.db uchun backup.db nomli qattiq havola (hard link) yarating.
            Qattiq havola nusxa emas: ikkala nom bitta inode ga ishora qiladi.
        """,
        "hints": ["ln data.db backup.db (-s siz)", "ls -li bilan inode raqamlarini solishtiring."],
        "setup": """
            echo "users: 1042" >"$D/data.db"
        """,
        "check": """
            [ -f backup.db ] || fail "backup.db topilmadi."
            [ -L backup.db ] && fail "backup.db simvolik havola. Qattiq havola kerak."
            [ "$(stat -c %i backup.db)" = "$(stat -c %i data.db)" ] || fail "backup.db va data.db ning inode raqami har xil: bu nusxa, havola emas."
        """,
    },
    {
        "slug": "link-count",
        "title": "Uchta nomli fayl",
        "section": S2,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "ledger.dat",
        "readme": """
            files/ ichida bir nechta fayl bor. Ulardan bittasining tizimda jami
            uchta nomi (qattiq havolasi) bor: biri shu yerda, ikkitasi boshqa joyda.

            Kalit soʻz: files/ ichidagi oʻsha faylning nomi. ls -l ning ikkinchi
            ustuni havolalar sonini koʻrsatadi.
        """,
        "hints": ["ls -l files"],
        "setup": """
            mkdir -p "$D/files" "$D/.mirror/a" "$D/.mirror/b"
            for n in alpha.dat beta.dat gamma.dat delta.dat ledger.dat; do echo "$n" >"$D/files/$n"; done
            ln "$D/files/ledger.dat" "$D/.mirror/a/l1"
            ln "$D/files/ledger.dat" "$D/.mirror/b/l2"
            ln "$D/files/beta.dat" "$D/.mirror/a/b1"
        """,
    },
    {
        "slug": "broken-link",
        "title": "Uzilgan havola",
        "section": S2,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "plugin-geoip",
        "readme": """
            plugins/ ichida 20 ta simvolik havola bor. Ulardan bittasi mavjud
            boʻlmagan faylga ishora qiladi (uzilgan havola).

            Kalit soʻz: uzilgan havolaning nomi.
        """,
        "hints": ["ls -l plugins da qizil rangdagisi.", "find plugins -xtype l"],
        "setup": """
            mkdir -p "$D/plugins" "$D/.store"
            for n in auth cache cors csrf gzip jwt logger metrics oauth proxy queue ratelimit redis search session sso static tls upload; do
              echo "$n" >"$D/.store/$n.so"; ln -s "../.store/$n.so" "$D/plugins/plugin-$n"
            done
            ln -s "../.store/geoip.so" "$D/plugins/plugin-geoip"
        """,
    },
    {
        "slug": "links-quiz",
        "title": "Havolalar testi",
        "section": S2,
        "difficulty": "medium",
        "type": "quiz",
        "readme": """
            Yumshoq va qattiq havolalar haqida. Javoblar qisqa: "yumshoq",
            "qattiq", "ha", "yoʻq" yoki buyruq.
        """,
        "answers": [
            ("Asl fayl oʻchirilsa, qaysi havola ishlamay qoladi: yumshoq yoki qattiq?", ["yumshoq", "soft", "symlink"]),
            ("Boshqa fayl tizimidagi (diskdagi) faylga qaysi havola yaratish mumkin?", ["yumshoq", "soft", "symlink"]),
            ("Papkaga qattiq havola yaratish mumkinmi? (ha/yoʻq)", ["yoʻq", "yo'q", "yoq", "no"]),
            ("Qattiq havola asl fayl bilan bir xil nimani boʻlishadi? (bitta soʻz)", ["inode"]),
            ("Simvolik havola yaratish buyrugʻi (variant bilan)?", ["ln -s"]),
            ("Havola qayerga ishora qilishini chiqaradigan buyruq?", ["readlink", "readlink -f"]),
        ],
    },
    # ---------------- wildcards ----------------
    {
        "slug": "glob-count",
        "title": "Nechta fayl mos keladi?",
        "section": S3,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "42",
        "readme": """
            logs/ ichida 2025-yilning barcha oylari uchun jurnallar bor:
            app-2025-MM-DD.log

            Yilning birinchi yarmidagi (01 dan 06 gacha oylar) jurnallar nechta?
            Kalit soʻz: shu son.
        """,
        "hints": ["ls logs/app-2025-0[1-6]-*.log | wc -l"],
        "setup": """
            mkdir -p "$D/logs"
            for m in 01 02 03 04 05 06 07 08 09 10 11 12; do for d in 01 05 09 13 17 21 25; do echo x >"$D/logs/app-2025-$m-$d.log"; done; done
            for d in 02 03; do echo x >"$D/logs/app-2024-0$d-01.log"; done
        """,
    },
    {
        "slug": "glob-question",
        "title": "Savol belgisi",
        "section": S3,
        "difficulty": "medium",
        "type": "task",
        "readme": """
            photos/ ichida photo-1.jpg dan photo-120.jpg gacha fayllar bor.

            Topshiriq: faqat raqami aynan ikki xonali (photo-10.jpg ... photo-99.jpg)
            boʻlgan fayllarni selected/ papkasiga nusxalang. Boshqalarini emas.

            ? aynan bitta istalgan belgiga mos keladi.
        """,
        "hints": ["cp photos/photo-??.jpg selected/"],
        "setup": """
            mkdir -p "$D/photos" "$D/selected"
            for i in $(seq 1 120); do echo "$i" >"$D/photos/photo-$i.jpg"; done
        """,
        "check": """
            n=$(find selected -maxdepth 1 -type f | wc -l)
            m=$(find selected -maxdepth 1 -type f -name 'photo-[0-9][0-9].jpg' | wc -l)
            [ "$m" -eq 90 ] || fail "selected/ da ikki xonali fotolar soni 90 emas ($m)."
            [ "$n" -eq 90 ] || fail "selected/ da ortiqcha fayllar bor."
        """,
    },
    {
        "slug": "glob-class",
        "title": "Belgilar sinfi",
        "section": S3,
        "difficulty": "medium",
        "type": "task",
        "readme": """
            inbox/ ichida turli fayllar bor. Raqam bilan boshlanadigan barcha
            fayllarni (masalan 7-invoice.pdf) archive/ papkasiga koʻchiring.
            Harf bilan boshlanadiganlar joyida qolsin.

            [0-9] bitta raqamga mos keladi.
        """,
        "hints": ["mv inbox/[0-9]* archive/"],
        "setup": """
            mkdir -p "$D/inbox" "$D/archive"
            for f in 1-invoice.pdf 2-invoice.pdf 7-receipt.pdf 42-contract.pdf 9-scan.png; do echo x >"$D/inbox/$f"; done
            for f in invoice-3.pdf notes.txt readme.md x1-draft.doc; do echo x >"$D/inbox/$f"; done
        """,
        "check": """
            [ -z "$(find inbox -maxdepth 1 -name '[0-9]*')" ] || fail "inbox/ da hali raqam bilan boshlanadigan fayllar bor."
            [ "$(find archive -maxdepth 1 -type f -name '[0-9]*' | wc -l)" -eq 5 ] || fail "archive/ da 5 ta fayl boʻlishi kerak."
            for f in invoice-3.pdf notes.txt readme.md x1-draft.doc; do [ -f "inbox/$f" ] || fail "inbox/$f koʻchib ketgan: u harf bilan boshlanadi."; done
        """,
    },
    {
        "slug": "brace",
        "title": "Figurali qavslar",
        "section": S3,
        "difficulty": "easy",
        "type": "task",
        "readme": """
            months/ papkasi ichida 12 ta boʻsh fayl yarating: report-01.txt,
            report-02.txt ... report-12.txt. Bitta buyruq bilan.

            Bash {01..12} ni 01 02 03 ... 12 ga ochadi.
        """,
        "hints": ["touch months/report-{01..12}.txt"],
        "setup": """
            mkdir -p "$D/months"
        """,
        "check": """
            for m in 01 02 03 04 05 06 07 08 09 10 11 12; do [ -f "months/report-$m.txt" ] || fail "months/report-$m.txt yoʻq."; done
        """,
    },
    # ---------------- finding files ----------------
    {
        "slug": "which",
        "title": "which: dastur qayerda?",
        "section": S4,
        "difficulty": "easy",
        "type": "keyword",
        "keyword": "/usr/local/sbin/zeta-scan",
        "readme": """
            Tizimda "zeta-scan" dasturi oʻrnatilgan va PATH orqali ishga tushadi.

            Kalit soʻz: uning toʻliq yoʻli.
        """,
        "hints": ["which zeta-scan"],
        "setup": """
            printf '#!/bin/sh\\necho zeta-scan v0.1\\n' >/usr/local/sbin/zeta-scan
            chmod 755 /usr/local/sbin/zeta-scan
        """,
    },
    {
        "slug": "find-name",
        "title": "find: nomi boʻyicha",
        "section": S4,
        "difficulty": "easy",
        "type": "keyword",
        "keyword": "find_walks_the_tree",
        "readme": """
            Tizimning qayeridadir "wallet.backup" nomli fayl bor. Kalit soʻz uning
            ichida. Butun tizimni qidiring. Ruxsat yoʻq papkalar haqidagi xatolarni
            2>/dev/null bilan yashiring.
        """,
        "hints": ["find / -name wallet.backup 2>/dev/null"],
        "setup": """
            mkdir -p /usr/share/doc/libradar/examples/old
            echo "find_walks_the_tree" >/usr/share/doc/libradar/examples/old/wallet.backup
            chmod -R a+rX /usr/share/doc/libradar
        """,
    },
    {
        "slug": "find-size",
        "title": "find: hajmi boʻyicha",
        "section": S4,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "exactly_1337_bytes",
        "readme": """
            haystack/ ichida 500 ta fayl bor. Kerakligi aynan 1337 bayt.
            Kalit soʻz uning birinchi qatorida.
        """,
        "hints": ["find haystack -size 1337c", "c bayt degani."],
        "setup": """
            mkdir -p "$D/haystack/a" "$D/haystack/b" "$D/haystack/c"
            python3 - "$D/haystack" <<'PY'
            import os, random, sys
            random.seed(1337)
            root = sys.argv[1]
            sizes = [s for s in range(200, 3000) if s != 1337]
            for i in range(500):
                sub = "abc"[i % 3]
                with open(os.path.join(root, sub, f"f{i:03d}.bin"), "w") as fh:
                    fh.write("x" * random.choice(sizes))
            head = "exactly_1337_bytes\\n"
            with open(os.path.join(root, "b", "f777.bin"), "w") as fh:
                fh.write(head + "y" * (1337 - len(head)))
            PY
        """,
    },
    {
        "slug": "find-owner",
        "title": "find: egasi boʻyicha",
        "section": S4,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "deploy_left_a_note",
        "readme": """
            Tizimda "deploy" nomli foydalanuvchi bor. U /var ichida oʻziga tegishli
            bitta fayl qoldirgan. Kalit soʻz oʻsha faylda.
        """,
        "hints": ["find /var -user deploy 2>/dev/null"],
        "setup": """
            id deploy >/dev/null 2>&1 || useradd -M -s /usr/sbin/nologin deploy
            mkdir -p /var/lib/radar/cache
            echo "deploy_left_a_note" >/var/lib/radar/cache/.k
            for i in 1 2 3 4 5; do echo "cache $i" >/var/lib/radar/cache/c$i; done
            chown deploy:deploy /var/lib/radar/cache/.k
            chmod 644 /var/lib/radar/cache/.k
            chmod -R a+rX /var/lib/radar
        """,
    },
    {
        "slug": "find-mtime",
        "title": "find: vaqti boʻyicha",
        "section": S4,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "changed_this_week",
        "readme": """
            reports/ ichidagi 200 ta fayl bir necha oy oldin oʻzgartirilgan. Faqat
            bittasi soʻnggi 7 kun ichida oʻzgartirilgan. Kalit soʻz oʻshanda.
        """,
        "hints": ["find reports -mtime -7"],
        "setup": """
            mkdir -p "$D/reports"
            for i in $(seq -w 1 200); do echo "hisobot $i" >"$D/reports/r$i.txt"; done
            touch -d "2025-01-15" "$D"/reports/*.txt
        """,
        "boot": """
            f="$D/reports/r137.txt"
            echo "changed_this_week" >"$f"; touch "$f"; chown user:user "$f"
            touch -d "2025-01-15" "$D/reports"
        """,
    },
    {
        "slug": "find-exec",
        "title": "find -exec",
        "section": S4,
        "difficulty": "hard",
        "type": "keyword",
        "keyword": "exec_runs_per_file",
        "readme": """
            etc-copy/ ichida 80 ta .conf fayl bor, ichma-ich papkalarda. Ulardan
            faqat bittasida "secret=" degan qator bor.

            find ning -exec varianti har bir topilgan fayl uchun buyruq bajaradi.
            find ... -name '*.conf' -exec grep ... {} \\; bilan oʻsha qatorni toping.

            Kalit soʻz: "secret=" dan keyingi qiymat.
        """,
        "hints": ["find etc-copy -name '*.conf' -exec grep -H secret= {} \\\\;"],
        "setup": """
            for d in nginx apache ssh mysql redis php postfix cron; do mkdir -p "$D/etc-copy/$d/conf.d"; done
            i=0
            for d in nginx apache ssh mysql redis php postfix cron; do for n in $(seq 1 10); do i=$((i+1)); echo "option_$n = value_$i" >"$D/etc-copy/$d/conf.d/$n.conf"; done; done
            echo "secret=exec_runs_per_file" >>"$D/etc-copy/redis/conf.d/7.conf"
        """,
    },
    {
        "slug": "locate",
        "title": "locate: tez qidiruv",
        "section": S4,
        "difficulty": "easy",
        "type": "keyword",
        "keyword": "locate_reads_a_database",
        "readme": """
            locate butun diskni emas, oldindan tuzilgan maʼlumotlar bazasini
            qidiradi, shuning uchun juda tez.

            Tizimda nomi "orbital-notes" bilan boshlanadigan fayl bor. locate bilan
            uni toping va oʻqing.
        """,
        "hints": ["locate orbital-notes"],
        "setup": """
            mkdir -p /usr/share/radar/legacy/2019
            echo "locate_reads_a_database" >/usr/share/radar/legacy/2019/orbital-notes.txt
            chmod -R a+rX /usr/share/radar
        """,
    },
]

PACK["post"] = """
    updatedb
"""

SOLVES = {
    "touch-mkdir": "mkdir -p project/src project/docs project/tests/unit && touch project/src/main.py project/docs/README.md && ./verify",
    "rm-tmp": "rm junk/*.tmp && ./verify",
    "rmdir": "rmdir cleanup/* 2>/dev/null; ./verify",
    "mv-rename": "mv draft_final_v2_REAL_final.txt done/report.txt && ./verify",
    "cp-recursive": "cp -r config config.bak && ./verify",
    "cp-preserve": "cp -p evidence.log evidence.copy && ./verify",
    "symlink-follow": './checker "$(basename "$(readlink -f current)")"',
    "symlink-create": "ln -s releases/v3 live && ./verify",
    "hardlink-create": "ln data.db backup.db && ./verify",
    "link-count": './checker "$(ls -l files | awk \'$2==3{print $NF}\')"',
    "broken-link": './checker "$(basename "$(find plugins -xtype l)")"',
    "glob-count": './checker "$(ls logs/app-2025-0[1-6]-*.log | wc -l)"',
    "glob-question": "cp photos/photo-??.jpg selected/ && ./verify",
    "glob-class": "mv inbox/[0-9]* archive/ && ./verify",
    "brace": "touch months/report-{01..12}.txt && ./verify",
    "which": './checker "$(which zeta-scan)"',
    "find-name": './checker "$(cat "$(find / -name wallet.backup 2>/dev/null)")"',
    "find-size": './checker "$(head -1 "$(find haystack -size 1337c)")"',
    "find-owner": './checker "$(cat "$(find /var -user deploy -type f 2>/dev/null)")"',
    "find-mtime": './checker "$(cat "$(find reports -mtime -7)")"',
    "find-exec": './checker "$(find etc-copy -name "*.conf" -exec grep -h secret= {} \\; | cut -d= -f2)"',
    "locate": './checker "$(cat "$(locate orbital-notes | head -1)")"',
}
