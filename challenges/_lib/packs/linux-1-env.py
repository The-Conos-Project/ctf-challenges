"""Linux Basics I, part 2: filesystem hierarchy and the shell environment (RED-0 01.04-01.05)."""

PACK = {
    "name": "linux-1-env",
    "short": "l1env",
    "display": "Linux Basics I · 2. Fayl tizimi va muhit",
    "summary": "FHS kataloglari, muhit oʻzgaruvchilari, PATH, taxalluslar, tarix va tizim maʼlumoti: 18 ta stansiya.",
    "description": """
        Linux fayllarni qayerda saqlaydi va qobiq qanday sozlanadi: /etc, /var,
        /opt, /srv, /tmp, /proc kataloglari, muhit oʻzgaruvchilari, export,
        ~/.bashrc, taxalluslar, PATH tartibi, buyruqlar tarixi, set -x va
        distributiv haqidagi maʼlumot.
    """,
    "source": "Linux Basics I, 04-05 darslar",
    "tags": ["linux", "fhs", "environment", "path", "bash"],
}

S4 = "04 · Linux fayl tizimi"
S5 = "05 · Linux muhiti"

STATIONS = [
    # ---------------- 04 Filesystem ----------------
    {
        "slug": "fhs-map",
        "title": "FHS xaritasi",
        "section": S4,
        "difficulty": "easy",
        "type": "quiz",
        "readme": """
            Har bir narsa qaysi katalogda saqlanadi? Javobni yoʻl koʻrinishida
            yozing, masalan /etc
        """,
        "answers": [
            ("Tizim sozlama fayllari qayerda?", ["/etc", "/etc/"]),
            ("Jurnal (log) fayllari qayerda?", ["/var/log", "/var/log/"]),
            ("Qurilma fayllari (disklar, terminallar) qayerda?", ["/dev", "/dev/"]),
            ("Qayta yuklashda tozalanadigan vaqtinchalik fayllar qayerda?", ["/tmp", "/tmp/"]),
            ("root foydalanuvchisining uy katalogi?", ["/root", "/root/"]),
            ("Yadro va yuklovchi fayllari qayerda?", ["/boot", "/boot/"]),
            ("Qoʻshimcha (uchinchi tomon) dasturlar qayerga oʻrnatiladi?", ["/opt", "/opt/"]),
            ("Jarayonlar va yadro haqidagi virtual fayl tizimi qaysi?", ["/proc", "/proc/"]),
        ],
    },
    {
        "slug": "etc-config",
        "title": "/etc dagi sozlama",
        "section": S4,
        "difficulty": "easy",
        "type": "keyword",
        "keyword": "configs_live_in_etc",
        "readme": """
            "radar" xizmati oʻrnatilgan. Uning sozlama fayli tizim sozlamalari
            saqlanadigan katalogda, "radar" nomli papkada.

            Kalit soʻz: sozlamadagi api_token qiymati.
        """,
        "hints": ["ls /etc/radar"],
        "setup": """
            mkdir -p /etc/radar
            printf '# radar sozlamasi\\nlisten = 0.0.0.0:9090\\nlog_level = info\\napi_token = configs_live_in_etc\\n' >/etc/radar/radar.conf
            chmod 644 /etc/radar/radar.conf
        """,
    },
    {
        "slug": "var-log",
        "title": "/var/log dagi jurnal",
        "section": S4,
        "difficulty": "easy",
        "type": "keyword",
        "keyword": "logs_live_in_var",
        "readme": """
            radar xizmati oʻz jurnalini jurnallar saqlanadigan standart joyga
            yozadi. Jurnaldagi yagona ERROR qatorida kalit soʻz bor.
        """,
        "hints": ["/var/log/radar/ ichiga qarang.", "grep ERROR"],
        "setup": """
            mkdir -p /var/log/radar
            { for i in $(seq 1 400); do echo "2026-11-0$((i % 9 + 1)) 10:$((i % 60)):00 INFO soʻrov qabul qilindi id=$i"; done
              echo "2026-11-09 23:59:59 ERROR token rad etildi: logs_live_in_var"
              for i in $(seq 401 600); do echo "2026-11-10 00:$((i % 60)):00 INFO soʻrov qabul qilindi id=$i"; done; } >/var/log/radar/radar.log
            chmod 755 /var/log/radar; chmod 644 /var/log/radar/radar.log
        """,
    },
    {
        "slug": "opt-app",
        "title": "/opt dagi dastur",
        "section": S4,
        "difficulty": "easy",
        "type": "keyword",
        "keyword": "radar-pro-4.2.0",
        "readme": """
            Qoʻshimcha dasturlar uchun ajratilgan katalogda "radar-pro" turibdi.
            Uning VERSION faylini toping.

            Kalit soʻz: VERSION faylidagi matn, aynan oʻzi.
        """,
        "setup": """
            mkdir -p /opt/radar-pro/bin /opt/radar-pro/share
            echo "radar-pro-4.2.0" >/opt/radar-pro/VERSION
            printf '#!/bin/sh\\necho radar-pro\\n' >/opt/radar-pro/bin/radar-pro
            chmod -R a+rX /opt/radar-pro; chmod 755 /opt/radar-pro/bin/radar-pro
        """,
    },
    {
        "slug": "srv-web",
        "title": "/srv dagi sayt",
        "section": S4,
        "difficulty": "easy",
        "type": "keyword",
        "keyword": "served_from_srv",
        "readme": """
            Server beradigan fayllar uchun alohida katalog bor. U yerda veb sayt
            fayllari turibdi. index.html ichidagi HTML izohda kalit soʻz bor.
        """,
        "hints": ["/srv/www", "HTML izoh <!-- --> koʻrinishida boʻladi."],
        "setup": """
            mkdir -p /srv/www/radar
            cat >/srv/www/radar/index.html <<'HTML'
            <!doctype html>
            <html><head><title>Radar</title></head>
            <body>
            <h1>Radar paneli</h1>
            <!-- dev eslatma: kalit soʻz served_from_srv -->
            </body></html>
            HTML
            chmod -R a+rX /srv/www
        """,
    },
    {
        "slug": "tmp-leftover",
        "title": "/tmp da qolib ketgan fayl",
        "section": S4,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "tmp_is_shared_by_all",
        "readme": """
            /tmp hamma foydalanuvchilar uchun umumiy. Kimdir u yerda yashirin papka
            qoldirib ketgan va ichida eski zaxira (backup) fayli bor.

            Kalit soʻz shu zaxira ichida.
        """,
        "hints": ["ls -la /tmp", "Nuqta bilan boshlanadigan papkaga kiring."],
        "setup": """
            mkdir -p /tmp/.cache-radar-7731
            echo "db_password=tmp_is_shared_by_all" >/tmp/.cache-radar-7731/backup.old
            chmod 755 /tmp/.cache-radar-7731; chmod 644 /tmp/.cache-radar-7731/backup.old
        """,
    },
    {
        "slug": "proc-self",
        "title": "/proc: jarayon haqida",
        "section": S4,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "proc_knows_your_shell",
        "readme": """
            /proc dagi har bir raqamli papka bitta jarayon. /proc/self esa joriy
            jarayonning oʻzi.

            Bu papkadagi "whoami-proc" dasturi bitta argument kutadi: oʻzining
            ishga tushirilgan buyruq qatori nimaligini /proc/self/cmdline dan
            oʻqib, shuni tekshiradi. Dasturni ishga tushiring va koʻrsatmaga amal qiling.
        """,
        "hints": ["cat /proc/self/cmdline | tr '\\\\0' ' '", "Dastur sizdan --proc variantini kutadi."],
        "setup": """
            cat >"$D/whoami-proc" <<'SH'
            #!/bin/bash
            args=$(tr '\\0' ' ' </proc/$$/cmdline)
            case "$args" in
              *--proc*) echo "Kalit soʻz: proc_knows_your_shell" ;;
              *) echo "Mening buyruq qatorim: $args"
                 echo "Meni --proc varianti bilan ishga tushiring." ;;
            esac
            SH
            chmod 755 "$D/whoami-proc"
        """,
    },
    # ---------------- 05 Environment ----------------
    {
        "slug": "which-shell",
        "title": "Qaysi qobiqdaman?",
        "section": S5,
        "difficulty": "easy",
        "type": "keyword",
        "keyword": "/bin/bash",
        "readme": """
            Siz hozir qaysi qobiqdan foydalanyapsiz? Buni SHELL oʻzgaruvchisi
            koʻrsatadi.

            Kalit soʻz: SHELL oʻzgaruvchisining qiymati.
        """,
        "hints": ["echo $SHELL"],
    },
    {
        "slug": "env-hunt",
        "title": "Muhit oʻzgaruvchisini qidirish",
        "section": S5,
        "difficulty": "easy",
        "type": "keyword",
        "keyword": "printenv_shows_everything",
        "readme": """
            Kirish paytida qobiqqa RADAR_ bilan boshlanadigan bir nechta oʻzgaruvchi
            yuklanadi. Ulardan faqat bittasining qiymati "key:" bilan boshlanadi.

            Kalit soʻz: "key:" dan keyingi qism.
        """,
        "hints": ["env | grep RADAR_"],
        "setup": """
            {
              echo 'export RADAR_HOST=radar.local'
              echo 'export RADAR_PORT=9090'
              echo 'export RADAR_MODE=prod'
              echo 'export RADAR_CACHE=/var/cache/radar'
              echo 'export RADAR_TOKEN=key:printenv_shows_everything'
              echo 'export RADAR_REGION=uz-tas-1'
            } >/etc/profile.d/radar.sh
            chmod 644 /etc/profile.d/radar.sh
        """,
    },
    {
        "slug": "export-persist",
        "title": "Oʻzgaruvchini doimiy qilish",
        "section": S5,
        "difficulty": "medium",
        "type": "task",
        "readme": """
            Terminalda yaratilgan oʻzgaruvchi terminal yopilishi bilan yoʻqoladi.

            Topshiriq: har bir yangi interaktiv bash ochilganda LAB_MODE nomli
            oʻzgaruvchi "training" qiymatiga ega boʻlsin va u bolalar jarayonlariga
            ham oʻtsin (export).

            Buning uchun uni bash ishga tushganda oʻqiydigan faylga yozing.
        """,
        "hints": ["~/.bashrc oxiriga export LAB_MODE=training qoʻshing.", "Tekshirish: bash -ic 'echo $LAB_MODE'"],
        "check": """
            v=$(ishell 'bash -c "echo \\$LAB_MODE"')
            [ "$v" = "training" ] || fail "Yangi bash ichida bola jarayon LAB_MODE ni koʻrmayapti."
        """,
    },
    {
        "slug": "alias",
        "title": "Taxallus yaratish",
        "section": S5,
        "difficulty": "medium",
        "type": "task",
        "readme": """
            Har safar ls -la yozish zerikarli. Topshiriq: "lsa" nomli taxallus
            (alias) yarating, u ls -la ni bajarsin va har bir yangi bash da ishlasin.
        """,
        "hints": ["alias lsa='ls -la'", "Doimiy boʻlishi uchun ~/.bashrc ga yozing."],
        "check": """
            t=$(ishell 'type -t lsa')
            [ "$t" = "alias" ] || fail "Yangi bash da lsa taxallusi topilmadi."
            a=$(ishell 'alias lsa')
            case "$a" in *"ls -la"*|*"ls -al"*) ;; *) fail "lsa taxallusi ls -la ni bajarmayapti." ;; esac
        """,
    },
    {
        "slug": "history",
        "title": "Buyruqlar tarixi",
        "section": S5,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "Hist0ry_N3ver_F0rgets",
        "readme": """
            Bu hisobdan oldin admin foydalangan. U maʼlumotlar bazasiga ulanishda
            parolni toʻgʻridan-toʻgʻri buyruq qatoriga yozib yuborgan. Qobiq esa har
            bir buyruqni tarixga saqlaydi.

            Kalit soʻz: oʻsha parol.
        """,
        "hints": ["history yoki cat ~/.bash_history", "mysql buyrugʻidagi -p dan keyingi qism."],
        "setup": """
            cat >>"$USER_HOME/.bash_history" <<'HIST'
            ls -la
            cd /var/www
            sudo systemctl status nginx
            mysql -u root -p'Hist0ry_N3ver_F0rgets' radar_db
            exit
            HIST
        """,
    },
    {
        "slug": "path-add",
        "title": "Dasturni PATH ga qoʻshish",
        "section": S5,
        "difficulty": "medium",
        "type": "task",
        "readme": """
            bin/ papkasida "scanner" dasturi bor. Hozir uni faqat toʻliq yoʻl bilan
            ishga tushirish mumkin.

            Topshiriq: shu bin/ papkani PATH ga shunday qoʻshingki, har bir yangi
            bash da faqat "scanner" deb yozish kifoya boʻlsin.
        """,
        "hints": ["export PATH=\"$PATH:$HOME/challenges/...../bin\"", "~/.bashrc ga yozing va yangi bash oching."],
        "setup": """
            mkdir -p "$D/bin"
            printf '#!/bin/bash\\necho "scanner ishladi"\\n' >"$D/bin/scanner"
            chmod 755 "$D/bin/scanner"
        """,
        "check": """
            p=$(ishell 'command -v scanner')
            [ "$p" = "$D/bin/scanner" ] || fail "Yangi bash da scanner topilmadi yoki boshqa joydan topildi."
        """,
    },
    {
        "slug": "path-order",
        "title": "PATH tartibi",
        "section": S5,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "/opt/radar-tools/bin/status",
        "readme": """
            Tizimda "status" nomli ikkita dastur bor. Qobiq PATH dagi kataloglarni
            chapdan oʻngga qidiradi va birinchi topganini ishga tushiradi.

            Kalit soʻz: "status" deb yozganda ishga tushadigan dasturning toʻliq yoʻli.
        """,
        "hints": ["echo $PATH", "which status"],
        "setup": """
            mkdir -p /opt/radar-tools/bin
            printf '#!/bin/sh\\necho radar status: OK\\n' >/opt/radar-tools/bin/status
            printf '#!/bin/sh\\necho system status: OK\\n' >/usr/local/bin/status
            chmod 755 /opt/radar-tools/bin/status /usr/local/bin/status
            echo 'export PATH="/opt/radar-tools/bin:$PATH"' >/etc/profile.d/radar-tools.sh
            chmod 644 /etc/profile.d/radar-tools.sh
        """,
    },
    {
        "slug": "set-x",
        "title": "set -x bilan disk raskadrovka",
        "section": S5,
        "difficulty": "hard",
        "type": "keyword",
        "keyword": "trace_shows_every_step",
        "readme": """
            build-key.sh kalit soʻzni bir necha qadamda yigʻadi, lekin oxirida
            uni chiqarmasdan oʻchirib yuboradi.

            Skriptni oʻzgartirmang. bash ning har bir buyruqni bajarishdan oldin
            koʻrsatadigan rejimi bilan ishga tushiring.
        """,
        "hints": ["bash -x build-key.sh"],
        "setup": """
            cat >"$D/build-key.sh" <<'SH'
            #!/bin/bash
            a="trace"
            b="shows"
            c="every_step"
            key="${a}_${b}_${c}"
            key=""
            echo "Tayyor. (Kalit soʻz chiqarilmadi.)"
            SH
            chmod 755 "$D/build-key.sh"
        """,
    },
    {
        "slug": "os-release",
        "title": "Distributiv versiyasi",
        "section": S5,
        "difficulty": "easy",
        "type": "keyword",
        "keyword": "noble",
        "readme": """
            Bu lab qaysi distributivda ishlayapti? Distributiv haqidagi maʼlumot
            /etc ichidagi bir faylda saqlanadi.

            Kalit soʻz: VERSION_CODENAME qiymati.
        """,
        "hints": ["cat /etc/os-release"],
    },
    {
        "slug": "etc-issue",
        "title": "/etc/issue",
        "section": S5,
        "difficulty": "easy",
        "type": "keyword",
        "keyword": "banner_before_login",
        "readme": """
            /etc/issue dagi matn konsolda kirishdan oldin koʻrsatiladi. Bu labda
            admin unga eslatma qoldirgan.
        """,
        "setup": """
            printf 'Ubuntu 24.04 LTS \\\\n \\\\l\\n\\nRadar serveri. Eslatma: banner_before_login\\n\\n' >/etc/issue
        """,
    },
    {
        "slug": "env-quiz",
        "title": "Muhit testi",
        "section": S5,
        "difficulty": "medium",
        "type": "quiz",
        "readme": """
            Muhit, tarix va tizim maʼlumoti haqida savollar. Javob buyruq yoki
            fayl nomi.
        """,
        "answers": [
            ("Oʻzgaruvchini bolalar jarayonlariga oʻtkazadigan buyruq?", ["export"]),
            ("Oʻzgaruvchini butunlay oʻchiradigan buyruq?", ["unset"]),
            ("Interaktiv bash har ochilganda oʻqiladigan, uy katalogidagi fayl?", ["~/.bashrc", ".bashrc", "/home/user/.bashrc"]),
            ("Faylni joriy qobiqda qayta oʻqitadigan buyruq (bashrc ni yangilash)?", ["source", "."]),
            ("Oxirgi buyruqni qayta bajaradigan tarix ifodasi?", ["!!"]),
            ("Yadro nomi, versiyasi va arxitekturasini bir qatorda chiqaradigan buyruq?", ["uname -a"]),
            ("Qobiq buyruqlarni qidiradigan kataloglar roʻyxati qaysi oʻzgaruvchida?", ["path", "$path"]),
        ],
    },
]

SOLVES = {
    "etc-config": './checker "$(grep api_token /etc/radar/radar.conf | cut -d= -f2 | tr -d " ")"',
    "var-log": './checker "$(grep ERROR /var/log/radar/radar.log | sed "s/.*: //")"',
    "opt-app": './checker "$(cat /opt/radar-pro/VERSION)"',
    "srv-web": './checker "$(grep -o "served_[a-z_]*" /srv/www/radar/index.html)"',
    "tmp-leftover": './checker "$(cut -d= -f2 /tmp/.cache-radar-*/backup.old)"',
    "proc-self": './checker "$(./whoami-proc --proc | sed "s/.*: //")"',
    "which-shell": './checker "$SHELL"',
    "env-hunt": './checker "$(env | grep "^RADAR_.*=key:" | sed "s/.*=key://")"',
    "export-persist": "echo 'export LAB_MODE=training' >> ~/.bashrc && ./verify",
    "alias": "echo \"alias lsa='ls -la'\" >> ~/.bashrc && ./verify",
    "history": './checker "$(grep -o "\\-p\'[^\']*" ~/.bash_history | cut -c4-)"',
    "path-add": 'echo "export PATH=\\"\\$PATH:$PWD/bin\\"" >> ~/.bashrc && ./verify',
    "path-order": './checker "$(which status)"',
    "set-x": './checker "$(bash -x build-key.sh 2>&1 | grep "key=" | head -1 | sed "s/.*key=//")"',
    "os-release": './checker "$(. /etc/os-release; echo $VERSION_CODENAME)"',
    "etc-issue": './checker "$(grep -o "banner_[a-z_]*" /etc/issue)"',
}
