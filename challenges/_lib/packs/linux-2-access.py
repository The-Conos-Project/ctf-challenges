"""Linux Basics II, part 1: users, groups, sudo and file permissions (RED-0 02.01-02.02)."""

PACK = {
    "name": "linux-2-access",
    "short": "l2acc",
    "display": "Linux Basics II · 1. Foydalanuvchilar va ruxsatlar",
    "summary": "passwd, group, shadow, useradd, groupadd, sudo, chmod, umask, setuid, setgid, sticky bit: 25 ta stansiya.",
    "description": """
        Linuxda kim nima qila oladi: /etc/passwd, /etc/group va /etc/shadow
        fayllari, foydalanuvchi va guruh yaratish, sudo qoidalari, rwx
        ruxsatlari, chmod ning ramziy va sakkizlik yozuvlari, umask hamda
        setuid, setgid va sticky bit. Foydalanuvchi boshqarish stansiyalarida
        sudo faqat lab- bilan boshlanadigan hisoblar uchun ruxsat etilgan.
    """,
    "source": "Linux Basics II, 01-02 darslar",
    "tags": ["linux", "users", "groups", "sudo", "permissions", "suid"],
    "packages": [],
    "setup": r"""
        id vaultkeeper >/dev/null 2>&1 || useradd -m -s /usr/sbin/nologin vaultkeeper
        chmod 700 /home/vaultkeeper
        # Narrow sudo: lab-* accounts only (argument regexes need sudo >= 1.9.10).
        cat >/etc/sudoers.d/lab <<'SUDO'
        Defaults:user !lecture
        user ALL=(root) NOPASSWD: /usr/sbin/useradd ^(-m |-s /bin/bash |-s /bin/sh )*lab-[a-z0-9]{1,16}$, \
            /usr/sbin/groupadd ^lab-[a-z0-9]{1,16}$, \
            /usr/sbin/usermod ^(-aG|-a -G) lab-[a-z0-9]{1,16} lab-[a-z0-9]{1,16}$, \
            /usr/sbin/gpasswd ^-a lab-[a-z0-9]{1,16} lab-[a-z0-9]{1,16}$, \
            /usr/sbin/userdel ^(-r )?lab-[a-z0-9]{1,16}$
        user ALL=(vaultkeeper) NOPASSWD: /usr/local/bin/vault-read
        SUDO
        chmod 440 /etc/sudoers.d/lab
        visudo -cq
    """,
}

S1 = "01.1 · Hisob fayllari"
S2 = "01.2 · Foydalanuvchi va guruhlarni boshqarish"
S3 = "01.3 · sudo"
S4 = "02.1 · Ruxsatlar va chmod"
S5 = "02.2 · setuid, setgid, sticky bit"

STATIONS = [
    # ---------------- account files ----------------
    {
        "slug": "passwd-home",
        "title": "/etc/passwd: uy katalogi",
        "section": S1,
        "difficulty": "easy",
        "type": "keyword",
        "keyword": "/srv/radar-home",
        "readme": """
            /etc/passwd da har bir hisob bitta qator, maydonlar ":" bilan ajratilgan:
              nom:x:UID:GID:izoh:uy_katalogi:qobiq

            Kalit soʻz: svc-radar hisobining uy katalogi.
        """,
        "hints": ["grep svc-radar /etc/passwd"],
        "setup": """
            id svc-radar >/dev/null 2>&1 || useradd -M -d /srv/radar-home -s /usr/sbin/nologin -c "Radar xizmati" svc-radar
        """,
    },
    {
        "slug": "uid-zero",
        "title": "Ikkinchi root",
        "section": S1,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "toor",
        "readme": """
            UID 0 boʻlgan har qanday hisob root huquqiga ega, nomi qanday boʻlishidan
            qatʼi nazar. Hujumchilar shunday orqa eshik qoldirishni yaxshi koʻradi.

            Kalit soʻz: root dan tashqari UID si 0 boʻlgan hisob nomi.
        """,
        "hints": ["awk -F: '$3 == 0' /etc/passwd"],
        "setup": """
            grep -q '^toor:' /etc/passwd || useradd -o -u 0 -g 0 -M -d /root -s /usr/sbin/nologin toor
            passwd -l toor >/dev/null
        """,
    },
    {
        "slug": "group-members",
        "title": "/etc/group: aʼzolar",
        "section": S1,
        "difficulty": "easy",
        "type": "keyword",
        "keyword": "nilufar",
        "readme": """
            /etc/group formati:  guruh:x:GID:aʼzo1,aʼzo2

            "auditors" guruhida faqat bitta aʼzo bor. Kalit soʻz: uning nomi.
        """,
        "hints": ["grep auditors /etc/group", "getent group auditors"],
        "setup": """
            id nilufar >/dev/null 2>&1 || useradd -M -s /usr/sbin/nologin nilufar
            getent group auditors >/dev/null || groupadd auditors
            usermod -aG auditors nilufar
        """,
    },
    {
        "slug": "id-groups",
        "title": "id: asosiy guruh",
        "section": S1,
        "difficulty": "easy",
        "type": "keyword",
        "keyword": "ci-runners",
        "readme": """
            id buyrugʻi foydalanuvchining UID, asosiy guruhi (gid) va qoʻshimcha
            guruhlarini koʻrsatadi.

            Kalit soʻz: builder foydalanuvchisining asosiy (primary) guruhi nomi.
        """,
        "hints": ["id builder"],
        "setup": """
            getent group ci-runners >/dev/null || groupadd ci-runners
            getent group docker-lab >/dev/null || groupadd docker-lab
            id builder >/dev/null 2>&1 || useradd -M -g ci-runners -G docker-lab -s /bin/bash builder
        """,
    },
    {
        "slug": "shadow-locked",
        "title": "/etc/shadow: qulflangan hisob",
        "section": S1,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "olddev",
        "readme": """
            /etc/shadow ni faqat root oʻqiy oladi, shuning uchun admin uning
            nusxasini shadow.copy ga qoʻydi (xeshlar oʻzgartirilgan).

            Ikkinchi maydon parol xeshi. U "!" bilan boshlansa, hisob qulflangan.
            "*" esa umuman parol qoʻyilmaganini bildiradi.

            Kalit soʻz: qulflangan, lekin ichida xesh bor yagona hisob nomi.
        """,
        "hints": ["grep ':!\\\\$' shadow.copy"],
        "setup": """
            cat >"$D/shadow.copy" <<'SH'
            root:*:20000:0:99999:7:::
            daemon:*:20000:0:99999:7:::
            www-data:*:20000:0:99999:7:::
            sshd:!:20000::::::
            aziz:$y$j9T$Qm1rW0ZDexample$Hc8m3kF0exampleHashValueAAAA:20100:0:99999:7:::
            olddev:!$6$rounds=5000$saltsalt$q8ZexampleHashValueBBBBBBBBBB:19800:0:99999:7:::
            lola:$6$abcd1234$exampleHashValueCCCCCCCCCCCCCC:20150:0:90:7:::
            SH
        """,
    },
    {
        "slug": "accounts-quiz",
        "title": "Hisob fayllari testi",
        "section": S1,
        "difficulty": "medium",
        "type": "quiz",
        "readme": """
            passwd, group va shadow fayllari haqida.
        """,
        "answers": [
            ("/etc/passwd da nechta maydon bor?", ["7", "yetti"]),
            ("Parol xeshlari qaysi faylda saqlanadi?", ["/etc/shadow", "shadow"]),
            ("Shadow da $6$ bilan boshlanadigan xesh qaysi algoritm? (masalan md5)", ["sha512", "sha-512"]),
            ("Ubuntu 24.04 dagi $y$ prefiksi qaysi algoritm?", ["yescrypt"]),
            ("Tizimga kira olmaydigan xizmat hisoblari uchun odatiy qobiq?", ["/usr/sbin/nologin", "nologin", "/sbin/nologin"]),
            ("Oddiy foydalanuvchilar UID si Ubuntu da qaysi sondan boshlanadi?", ["1000"]),
        ],
    },
    # ---------------- managing users ----------------
    {
        "slug": "useradd",
        "title": "Foydalanuvchi yaratish",
        "section": S2,
        "difficulty": "medium",
        "type": "task",
        "readme": """
            Sizga cheklangan sudo berilgan: faqat lab- bilan boshlanadigan
            hisoblar uchun. Ruxsatlarni koʻrish: sudo -l

            Topshiriq: lab-ali nomli foydalanuvchi yarating. Uning uy katalogi
            yaratilsin va qobigʻi /bin/bash boʻlsin.
        """,
        "hints": ["sudo useradd -m -s /bin/bash lab-ali", "Tekshirish: getent passwd lab-ali"],
        "check": """
            line=$(getent passwd lab-ali) || fail "lab-ali foydalanuvchisi topilmadi."
            [ "$(echo "$line" | cut -d: -f7)" = "/bin/bash" ] || fail "lab-ali ning qobigʻi /bin/bash emas."
            [ -d /home/lab-ali ] || fail "/home/lab-ali uy katalogi yaratilmagan (-m)."
        """,
    },
    {
        "slug": "groupadd",
        "title": "Guruh va aʼzolik",
        "section": S2,
        "difficulty": "medium",
        "type": "task",
        "readme": """
            Tizimda lab-dev1 va lab-dev2 foydalanuvchilari bor.

            Topshiriq: lab-devs nomli guruh yarating va ikkalasini unga qoʻshing.
            Ularning boshqa guruhlari saqlanib qolsin.
        """,
        "hints": ["sudo groupadd lab-devs", "sudo usermod -aG lab-devs lab-dev1", "-a siz -G eski guruhlarni oʻchiradi."],
        "setup": """
            getent group lab-old >/dev/null || groupadd lab-old
            for u in lab-dev1 lab-dev2; do id "$u" >/dev/null 2>&1 || useradd -M -G lab-old -s /bin/bash "$u"; done
        """,
        "check": """
            getent group lab-devs >/dev/null || fail "lab-devs guruhi yoʻq."
            for u in lab-dev1 lab-dev2; do
              id -nG "$u" | tr ' ' '\\n' | grep -qx lab-devs || fail "$u lab-devs guruhida emas."
              id -nG "$u" | tr ' ' '\\n' | grep -qx lab-old || fail "$u ning eski lab-old guruhi oʻchib ketgan. usermod -aG ishlating."
            done
        """,
    },
    {
        "slug": "userdel",
        "title": "Foydalanuvchini oʻchirish",
        "section": S2,
        "difficulty": "easy",
        "type": "task",
        "readme": """
            lab-temp vaqtinchalik ishchi uchun yaratilgan edi, endi u ketdi.

            Topshiriq: lab-temp hisobini uy katalogi bilan birga oʻchiring.
        """,
        "hints": ["sudo userdel -r lab-temp"],
        "setup": """
            id lab-temp >/dev/null 2>&1 || useradd -m -s /bin/bash lab-temp
            echo "eski fayllar" >/home/lab-temp/notes.txt
        """,
        "check": """
            ! getent passwd lab-temp >/dev/null || fail "lab-temp hisobi hali mavjud."
            [ ! -d /home/lab-temp ] || fail "Hisob oʻchgan, lekin /home/lab-temp qolib ketgan (-r)."
        """,
    },
    # ---------------- sudo ----------------
    {
        "slug": "sudo-l",
        "title": "sudo -l va boshqa foydalanuvchi",
        "section": S3,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "sudo_runs_as_anyone",
        "readme": """
            sudo faqat root uchun emas: u buyruqni istalgan foydalanuvchi nomidan
            bajarishi mumkin, agar sudoers ruxsat bersa.

            sudo -l bilan sizga nima ruxsat etilganini koʻring. vaultkeeper nomidan
            bitta dastur ishga tushira olasiz. U kalit soʻzni oʻqib beradi.
        """,
        "hints": ["sudo -l", "sudo -u vaultkeeper /usr/local/bin/vault-read"],
        "setup": """
            echo "sudo_runs_as_anyone" >/home/vaultkeeper/secret
            chown vaultkeeper:vaultkeeper /home/vaultkeeper/secret
            chmod 600 /home/vaultkeeper/secret
            printf '#!/bin/bash\\necho "Kalit soʻz: $(cat /home/vaultkeeper/secret)"\\n' >/usr/local/bin/vault-read
            chmod 755 /usr/local/bin/vault-read
        """,
    },
    {
        "slug": "sudoers-quiz",
        "title": "Sudoers qoidasini oʻqish",
        "section": S3,
        "difficulty": "hard",
        "type": "quiz",
        "readme": """
            Quyidagi qoida berilgan:

              %ops  web01=(www-data)  NOPASSWD: /usr/bin/systemctl restart nginx

            Shu qoida va sudo haqida savollarga javob bering.
        """,
        "answers": [
            ("Qoida kimga tegishli: foydalanuvchiga yoki guruhga? (foydalanuvchi/guruh)", ["guruh", "group"]),
            ("Qoida qaysi guruhga tegishli?", ["ops", "%ops"]),
            ("Qaysi xostda amal qiladi?", ["web01"]),
            ("Buyruq qaysi foydalanuvchi nomidan bajariladi?", ["www-data"]),
            ("Parol soʻraladimi? (ha/yoʻq)", ["yoʻq", "yo'q", "yoq", "no"]),
            ("sudoers ni sintaksis tekshiruvi bilan xavfsiz tahrirlaydigan buyruq?", ["visudo"]),
            ("Root sifatida toʻliq login shell ochadigan sudo varianti?", ["-i", "sudo -i"]),
        ],
    },
    # ---------------- permissions ----------------
    {
        "slug": "world-writable",
        "title": "Hamma yoza oladigan fayl",
        "section": S4,
        "difficulty": "easy",
        "type": "keyword",
        "keyword": "deploy.sh",
        "readme": """
            scripts/ dagi fayllardan bittasiga tizimdagi istalgan foydalanuvchi
            yoza oladi (others uchun w). Bu xavfli: har kim uni oʻzgartira oladi.

            Kalit soʻz: oʻsha faylning nomi.
        """,
        "hints": ["ls -l scripts", "Oxirgi uchlikda w bormi?"],
        "setup": """
            mkdir -p "$D/scripts"
            for f in backup.sh cleanup.sh deploy.sh monitor.sh rotate.sh; do printf '#!/bin/bash\\necho %s\\n' "$f" >"$D/scripts/$f"; done
        """,
        "post": """
            chmod 755 "$D"/scripts/*.sh
            chmod 750 "$D/scripts/backup.sh"
            chmod 777 "$D/scripts/deploy.sh"
        """,
    },
    {
        "slug": "chmod-symbolic",
        "title": "chmod: ramziy yozuv",
        "section": S4,
        "difficulty": "easy",
        "type": "task",
        "readme": """
            run.sh ni faqat egasi (siz) ishga tushira olsin: egaga x qoʻshing,
            guruh va boshqalarga x bermang. Qolgan ruxsatlar oʻzgarmasin.
        """,
        "hints": ["chmod u+x run.sh"],
        "setup": """
            printf '#!/bin/bash\\necho ishladi\\n' >"$D/run.sh"
        """,
        "post": """
            chmod 644 "$D/run.sh"
        """,
        "check": """
            [ "$(stat -c %a run.sh)" = "744" ] || fail "run.sh ruxsatlari 744 (rwxr--r--) boʻlishi kerak."
        """,
    },
    {
        "slug": "chmod-octal",
        "title": "chmod: sakkizlik yozuv",
        "section": S4,
        "difficulty": "medium",
        "type": "task",
        "readme": """
            Quyidagi ruxsatlarni sakkizlik (raqamli) yozuv bilan qoʻying:

              secret.key   faqat egasi oʻqiy va yoza oladi            (rw-------)
              public.txt   egasi yozadi, hamma oʻqiydi                 (rw-r--r--)
              tool         egasi hammasi, guruh oʻqish va ishga tushirish (rwxr-x---)
              private/     faqat egasi kira oladi                       (rwx------)
        """,
        "hints": ["r=4, w=2, x=1. rw- = 6", "chmod 600 secret.key"],
        "setup": """
            echo "-----BEGIN KEY-----" >"$D/secret.key"
            echo "salom" >"$D/public.txt"
            printf '#!/bin/bash\\necho tool\\n' >"$D/tool"
            mkdir -p "$D/private"
        """,
        "post": """
            chmod 666 "$D/secret.key" "$D/public.txt"; chmod 777 "$D/tool" "$D/private"
        """,
        "check": """
            [ "$(stat -c %a secret.key)" = "600" ] || fail "secret.key 600 emas."
            [ "$(stat -c %a public.txt)" = "644" ] || fail "public.txt 644 emas."
            [ "$(stat -c %a tool)" = "750" ] || fail "tool 750 emas."
            [ "$(stat -c %a private)" = "700" ] || fail "private/ 700 emas."
        """,
    },
    {
        "slug": "no-read",
        "title": "Oʻqib boʻlmaydigan fayl",
        "section": S4,
        "difficulty": "easy",
        "type": "keyword",
        "keyword": "owners_can_always_chmod",
        "readme": """
            locked.txt sizga tegishli, lekin uning ruxsatlari 000: hech kim oʻqiy
            olmaydi. Fayl egasi esa har doim ruxsatlarni oʻzgartira oladi.
        """,
        "hints": ["chmod u+r locked.txt"],
        "setup": """
            echo "owners_can_always_chmod" >"$D/locked.txt"
        """,
        "post": """
            chmod 000 "$D/locked.txt"
        """,
    },
    {
        "slug": "dir-exec",
        "title": "Papkadagi x ruxsati",
        "section": S4,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "x_lets_you_enter",
        "readme": """
            vault/ papkasidagi fayl nomlarini ls bilan koʻra olasiz, lekin ularni
            oʻqiy olmaysiz va cd bilan kira olmaysiz. Papkada r bor, x yoʻq.

            Papka uchun x "ichiga kirish" degani. Kerakli ruxsatni qoʻshing.
        """,
        "hints": ["ls -ld vault", "chmod u+x vault"],
        "setup": """
            mkdir -p "$D/vault"
            echo "x_lets_you_enter" >"$D/vault/key.txt"
        """,
        "post": """
            chmod 644 "$D/vault"
        """,
    },
    {
        "slug": "umask",
        "title": "umask",
        "section": S4,
        "difficulty": "hard",
        "type": "task",
        "readme": """
            umask yangi fayllardan qaysi ruxsatlar olib tashlanishini belgilaydi.
            Odatda 0022: yangi fayllar 644 boʻladi.

            Topshiriq: har bir yangi bash da yaratilgan fayllar faqat sizga ochiq
            boʻlsin (fayllar 600, papkalar 700). Kerakli umask ni ~/.bashrc ga yozing.
        """,
        "hints": ["666 - 600 = 066, 777 - 700 = 077", "echo 'umask 077' >> ~/.bashrc"],
        "check": """
            u=$(ishell 'umask')
            [ "$u" = "0077" ] || fail "Yangi bash da umask 0077 emas."
        """,
    },
    {
        "slug": "find-writable",
        "title": "Yoza oladigan joylar",
        "section": S4,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "/opt/radar-app/plugins/hooks",
        "readme": """
            /opt/radar-app root ga tegishli va sizga faqat oʻqish uchun ochiq.
            Lekin admin bitta ichki papkani tasodifan hamma yoza oladigan qilib
            qoʻygan. Bunday joylar imtiyozni oshirishda birinchi tekshiriladi.

            Kalit soʻz: oʻsha papkaning toʻliq yoʻli.
        """,
        "hints": ["find /opt/radar-app -writable 2>/dev/null"],
        "setup": """
            mkdir -p /opt/radar-app/{bin,lib,conf,plugins/core,plugins/hooks,plugins/extra,logs}
            chmod -R 755 /opt/radar-app
            chmod 777 /opt/radar-app/plugins/hooks
        """,
    },
    {
        "slug": "perm-quiz",
        "title": "Ruxsatlar testi",
        "section": S4,
        "difficulty": "medium",
        "type": "quiz",
        "readme": """
            Ruxsatlarni sakkizlik va ramziy koʻrinishga oʻtkazing.
        """,
        "answers": [
            ("rwxr-x--- sakkizlikda?", ["750"]),
            ("rw-r--r-- sakkizlikda?", ["644"]),
            ("rwx------ sakkizlikda?", ["700"]),
            ("640 ramziy koʻrinishda? (9 ta belgi)", ["rw-r-----"]),
            ("755 ramziy koʻrinishda? (9 ta belgi)", ["rwxr-xr-x"]),
            ("Fayl egasini oʻzgartiradigan buyruq?", ["chown"]),
            ("Guruhga yozish ruxsatini olib tashlovchi chmod ifodasi?", ["g-w"]),
        ],
    },
    # ---------------- special bits ----------------
    {
        "slug": "find-suid",
        "title": "setuid fayllarni topish",
        "section": S5,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "/usr/local/bin/radar-backup",
        "readme": """
            setuid biti qoʻyilgan dastur egasining huquqi bilan ishlaydi. passwd,
            sudo kabi standartlaridan tashqari, tizimda bitta notanish setuid fayl bor.

            Kalit soʻz: uning toʻliq yoʻli.
        """,
        "hints": ["find / -perm -4000 -type f 2>/dev/null"],
        "setup": """
            printf '#!/bin/bash\\necho "radar backup v1"\\n' >/usr/local/bin/radar-backup
            chmod 4755 /usr/local/bin/radar-backup
        """,
    },
    {
        "slug": "suid-effect",
        "title": "setuid amalda",
        "section": S5,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "euid_belongs_to_owner",
        "readme": """
            /home/vaultkeeper/diary faqat vaultkeeper ga ochiq. Siz uni cat bilan
            oʻqiy olmaysiz.

            Bu papkadagi read-diary dasturi vaultkeeper ga tegishli va unda setuid
            bor (ls -l da s harfi). Uni ishga tushiring va nega ishlashini oʻylang.
        """,
        "hints": ["ls -l read-diary", "./read-diary"],
        "setup": """
            echo "euid_belongs_to_owner" >/home/vaultkeeper/diary
            chown vaultkeeper:vaultkeeper /home/vaultkeeper/diary
            chmod 600 /home/vaultkeeper/diary
            cat >/tmp/read-diary.c <<'C'
            #include <stdio.h>
            #include <unistd.h>
            int main(void) {
              printf("real uid=%d  effective uid=%d\\n", (int)getuid(), (int)geteuid());
              FILE *f = fopen("/home/vaultkeeper/diary", "r");
              if (!f) { perror("diary"); return 1; }
              char buf[128];
              if (fgets(buf, sizeof buf, f)) printf("Kalit soʻz: %s", buf);
              fclose(f);
              return 0;
            }
            C
            gcc -O2 -s -o "$D/read-diary" /tmp/read-diary.c && rm /tmp/read-diary.c
        """,
        "post": """
            chown vaultkeeper:vaultkeeper "$D/read-diary"
            chmod 4755 "$D/read-diary"
        """,
    },
    {
        "slug": "setgid-dir",
        "title": "Papkada setgid",
        "section": S5,
        "difficulty": "medium",
        "type": "task",
        "readme": """
            team/ papkasi jamoaviy ish uchun. Unda yaratilgan har bir yangi fayl
            yaratuvchining emas, papkaning guruhini olishi kerak.

            Topshiriq: team/ ga setgid bitini qoʻying.
        """,
        "hints": ["chmod g+s team", "ls -ld team da guruh x oʻrnida s chiqadi."],
        "setup": """
            mkdir -p "$D/team"
        """,
        "check": """
            [ -g team ] || fail "team/ da setgid biti yoʻq."
            [ -d team ] || fail "team papka boʻlishi kerak."
        """,
    },
    {
        "slug": "sticky",
        "title": "Sticky bit",
        "section": S5,
        "difficulty": "medium",
        "type": "task",
        "readme": """
            drop/ hamma fayl tashlab keta oladigan umumiy papka boʻlishi kerak
            (hamma uchun rwx), lekin hech kim boshqalarning faylini oʻchira olmasin.
            /tmp aynan shunday ishlaydi.

            Topshiriq: drop/ ruxsatlarini /tmp dagidek qiling.
        """,
        "hints": ["ls -ld /tmp", "chmod 1777 drop"],
        "setup": """
            mkdir -p "$D/drop"
        """,
        "check": """
            [ "$(stat -c %a drop)" = "1777" ] || fail "drop/ ruxsatlari 1777 (drwxrwxrwt) emas."
        """,
    },
    {
        "slug": "special-quiz",
        "title": "Maxsus bitlar testi",
        "section": S5,
        "difficulty": "hard",
        "type": "quiz",
        "readme": """
            setuid, setgid va sticky bit haqida.
        """,
        "answers": [
            ("setuid ning sakkizlik qiymati? (bitta raqam)", ["4"]),
            ("setgid ning sakkizlik qiymati?", ["2"]),
            ("sticky bit ning sakkizlik qiymati?", ["1"]),
            ("ls -l da /tmp ruxsatlarining oxirgi belgisi qaysi harf?", ["t"]),
            ("rwSr--r-- dagi katta S nimani bildiradi: setuid bor, lekin egada ... yoʻq (bitta harf)", ["x"]),
            ("Oddiy foydalanuvchi oʻz parolini /etc/shadow ga yoza olishi uchun setuid qoʻyilgan dastur?", ["passwd", "/usr/bin/passwd"]),
        ],
    },
]

SOLVES = {
    "passwd-home": './checker "$(getent passwd svc-radar | cut -d: -f6)"',
    "uid-zero": './checker "$(awk -F: \'$3 == 0 && $1 != "root" {print $1}\' /etc/passwd)"',
    "group-members": './checker "$(getent group auditors | cut -d: -f4)"',
    "id-groups": './checker "$(id -gn builder)"',
    "shadow-locked": "./checker \"$(grep ':!\\$' shadow.copy | cut -d: -f1)\"",
    "useradd": "sudo useradd -m -s /bin/bash lab-ali && ./verify",
    "groupadd": "sudo groupadd lab-devs && sudo usermod -aG lab-devs lab-dev1 && sudo usermod -aG lab-devs lab-dev2 && ./verify",
    "userdel": "sudo userdel -r lab-temp 2>/dev/null; ./verify",
    "sudo-l": './checker "$(sudo -u vaultkeeper /usr/local/bin/vault-read | sed "s/.*: //")"',
    "world-writable": "./checker \"$(ls -l scripts | awk '$1 ~ /w.$/ {print $NF}')\"",
    "chmod-symbolic": "chmod u+x run.sh && ./verify",
    "chmod-octal": "chmod 600 secret.key && chmod 644 public.txt && chmod 750 tool && chmod 700 private && ./verify",
    "no-read": 'chmod u+r locked.txt && ./checker "$(cat locked.txt)"',
    "dir-exec": 'chmod u+x vault && ./checker "$(cat vault/key.txt)"',
    "umask": "echo 'umask 077' >> ~/.bashrc && ./verify",
    "find-writable": './checker "$(find /opt/radar-app -writable 2>/dev/null)"',
    "find-suid": "./checker \"$(find / -perm -4000 -type f 2>/dev/null | grep radar)\"",
    "suid-effect": './checker "$(./read-diary | sed -n "s/.*: //p")"',
    "setgid-dir": "chmod g+s team && ./verify",
    "sticky": "chmod 1777 drop && ./verify",
}
