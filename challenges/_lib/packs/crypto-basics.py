"""Cryptography basics: encoding, hashing, symmetric and asymmetric crypto (RED-0 16)."""

PACK = {
    "name": "crypto-basics",
    "short": "crypto",
    "display": "Kriptografiya asoslari",
    "summary": "Ikkilik, hex, Base64, Unicode, xeshlar va nazorat yigʻindilari, salt, Sezar, XOR, AES, RSA, imzolar, SSH kalitlari va sertifikatlar: 22 ta stansiya.",
    "description": """
        Kodlash, xeshlash va shifrlash orasidagi farqni amalda oʻrganing:
        bc va xxd bilan sanoq tizimlari, iconv va base64, sha256sum bilan
        fayl yaxlitligini tekshirish, Sezar va XOR shifrlari, openssl bilan
        AES shifrlash, RSA kalitlari, raqamli imzolar, SSH kalitlari va
        X.509 sertifikatlari.
    """,
    "source": "Cryptography moduli, 01-07 darslar",
    "category": "crypto",
    "tags": ["crypto", "encoding", "base64", "hashing", "aes", "rsa", "openssl"],
    "packages": ["bc"],
}

S1 = "01 · Atamalar"
S2 = "02 · Kodlash: ikkilik va hex"
S3 = "03 · Kodlash: Unicode va Base64"
S4 = "04 · Xeshlash"
S5 = "05 · Parollarni saqlash"
S6 = "06 · Simmetrik shifrlash"
S7 = "07 · Asimmetrik shifrlash"

STATIONS = [
    {
        "slug": "jargon",
        "title": "Kriptografiya lugʻati",
        "section": S1,
        "difficulty": "easy",
        "type": "quiz",
        "readme": """
            Asosiy atamalar. Javoblar bitta soʻz.
        """,
        "answers": [
            ("Shifrlanmagan, oʻqiladigan matn nima deb ataladi? (inglizcha)", ["plaintext"]),
            ("Shifrlangan matn nima deb ataladi? (inglizcha)", ["ciphertext"]),
            ("Kalitsiz ham orqaga qaytariladigan oʻzgartirish: kodlash, xeshlash yoki shifrlash?", ["kodlash", "encoding"]),
            ("Bir tomonlama, orqaga qaytarib boʻlmaydigan oʻzgartirish?", ["xeshlash", "hashing", "xesh"]),
            ("Bitta kalit bilan shifrlab, oʻsha kalit bilan ochiladigan model?", ["simmetrik", "symmetric"]),
            ("1 bayt necha bit?", ["8"]),
        ],
    },
    # ---------------- binary / hex ----------------
    {
        "slug": "binary",
        "title": "Ikkilik sonlar",
        "section": S2,
        "difficulty": "easy",
        "type": "keyword",
        "keyword": "binary_is_base_two",
        "readme": """
            message.bin da har bir belgi 8 bitli ikkilik son bilan yozilgan.
            Uni matnga aylantiring. bc, python3 yoki perl dan foydalanishingiz mumkin.
        """,
        "hints": ["echo 'ibase=2; 01100010' | bc  (98 = 'b')", "python3 -c \"print(''.join(chr(int(b,2)) for b in open('message.bin').read().split()))\""],
        "setup": """
            python3 -c "print(' '.join(format(ord(c), '08b') for c in 'binary_is_base_two'))" >"$D/message.bin"
        """,
    },
    {
        "slug": "bases-quiz",
        "title": "Sanoq tizimlari",
        "section": S2,
        "difficulty": "easy",
        "type": "quiz",
        "readme": """
            Kerak boʻlsa bc dan foydalaning:  echo 'obase=16; 255' | bc
        """,
        "answers": [
            ("Ikkilik 111 oʻnlikda?", ["7"]),
            ("Oʻnlik 255 hex da? (prefikssiz)", ["ff"]),
            ("Hex 0x41 oʻnlikda?", ["65"]),
            ("Hex 0x41 qaysi ASCII belgi?", ["a"]),
            ("Bitta hex raqam necha bitni ifodalaydi?", ["4"]),
            ("Oʻnlik 10 ikkilikda?", ["1010"]),
        ],
    },
    {
        "slug": "hex-decode",
        "title": "Hex ni matnga",
        "section": S2,
        "difficulty": "easy",
        "type": "keyword",
        "keyword": "xxd_reverses_hex",
        "readme": """
            dump.hex da matn oddiy hex koʻrinishida yozilgan. xxd uni orqaga
            aylantira oladi.
        """,
        "hints": ["xxd -r -p dump.hex"],
        "setup": """
            printf 'Kalit soʻz: xxd_reverses_hex\\n' | xxd -p >"$D/dump.hex"
        """,
    },
    {
        "slug": "magic-bytes",
        "title": "Fayl imzosi",
        "section": S2,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "png",
        "readme": """
            mystery.dat ning kengaytmasi yolgʻon. Fayl turini birinchi baytlari
            (magic bytes) aytib beradi.

            xxd bilan fayl boshini koʻring. Kalit soʻz: haqiqiy fayl turi, kichik
            harflarda, 3 harf (masalan: pdf, zip, jpg).
        """,
        "hints": ["xxd mystery.dat | head -2", "89 50 4E 47 ..."],
        "setup": """
            python3 - "$D/mystery.dat" <<'PY'
            import struct, sys, zlib
            def chunk(t, d): return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d))
            raw = b"".join(b"\\x00" + b"\\xff\\x00\\x00" * 4 for _ in range(4))
            png = b"\\x89PNG\\r\\n\\x1a\\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", 4, 4, 8, 2, 0, 0, 0)) + chunk(b"IDAT", zlib.compress(raw)) + chunk(b"IEND", b"")
            open(sys.argv[1], "wb").write(png)
            PY
        """,
    },
    {
        "slug": "hex-patch",
        "title": "Baytni tuzatish",
        "section": S2,
        "difficulty": "hard",
        "type": "task",
        "readme": """
            config.bin da sozlama bayti bor: 0x10 manzildagi bayt 00 (oʻchiq).
            Uni 01 (yoqilgan) ga oʻzgartiring. Fayl hajmi va boshqa baytlar
            oʻzgarmasin.

            Yoʻl: xxd bilan hex ga aylantiring, tahrirlang, xxd -r bilan qaytaring.
        """,
        "hints": ["xxd config.bin > c.hex; nano c.hex; xxd -r c.hex > config.bin", "printf '\\\\x01' | dd of=config.bin bs=1 seek=16 conv=notrunc"],
        "setup": """
            python3 -c "import sys; open(sys.argv[1],'wb').write(b'RADARCFG\\x01\\x02\\x00\\x00\\xaa\\xbb\\xcc\\xdd' + b'\\x00' + b'\\x7f' * 15)" "$D/config.bin"
        """,
        "check": """
            [ "$(stat -c %s config.bin)" -eq 32 ] || fail "config.bin hajmi oʻzgarib ketgan (32 bayt boʻlishi kerak)."
            got=$(xxd -p -c 64 config.bin)
            [ "${got:32:2}" = "01" ] || fail "0x10 manzildagi bayt 01 emas."
            [ "${got:0:32}" = "524144415243464701020000aabbccdd" ] || fail "0x10 dan oldingi baytlar oʻzgarib ketgan."
            [ "${got:34}" = "7f7f7f7f7f7f7f7f7f7f7f7f7f7f7f" ] || fail "0x10 dan keyingi baytlar oʻzgarib ketgan."
        """,
    },
    # ---------------- unicode / base64 ----------------
    {
        "slug": "iconv",
        "title": "Kodirovkani oʻzgartirish",
        "section": S3,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "utf16_has_two_bytes",
        "readme": """
            note.txt ni cat qilsangiz, harflar orasida gʻalati boʻshliqlar
            chiqadi: fayl UTF-16 da saqlangan (Windows shunday qilishni yaxshi
            koʻradi). file buyrugʻi buni aytadi.

            iconv bilan UTF-8 ga oʻtkazing va oʻqing.
        """,
        "hints": ["file note.txt", "iconv -f UTF-16 -t UTF-8 note.txt"],
        "setup": """
            printf 'Kalit soʻz: utf16_has_two_bytes\\n' | iconv -f UTF-8 -t UTF-16 >"$D/note.txt"
        """,
    },
    {
        "slug": "base64",
        "title": "Base64",
        "section": S3,
        "difficulty": "easy",
        "type": "keyword",
        "keyword": "base64_is_not_encryption",
        "readme": """
            Kimdir parolni "shifrlab" qoʻydi: secret.txt. Aslida bu Base64,
            ya'ni kodlash: kalit kerak emas.
        """,
        "hints": ["base64 -d secret.txt"],
        "setup": """
            printf 'Kalit soʻz: base64_is_not_encryption\\n' | base64 >"$D/secret.txt"
        """,
    },
    {
        "slug": "base64-layers",
        "title": "Qatlamma-qatlam",
        "section": S3,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "peel_every_layer",
        "readme": """
            onion.txt bir necha marta ketma-ket kodlangan: Base64, hex va yana
            Base64. Har bir qatlamni toʻgʻri vosita bilan oching, toki oʻqiladigan
            matn chiqmaguncha.
        """,
        "hints": ["base64 -d | xxd -r -p | base64 -d ...", "Har qadamda natijaga qarang: qaysi belgilar bor?"],
        "setup": """
            printf 'Kalit soʻz: peel_every_layer' | base64 -w0 | xxd -p | tr -d '\\n' | base64 -w0 | xxd -p | tr -d '\\n' | base64 -w0 >"$D/onion.txt"
            echo >>"$D/onion.txt"
        """,
    },
    {
        "slug": "base64-encode",
        "title": "Base64 ga kodlash",
        "section": S3,
        "difficulty": "easy",
        "type": "task",
        "readme": """
            API Basic autentifikatsiya sarlavhasi uchun "radar:Tashkent2026"
            satrini Base64 ga kodlang va natijani auth.txt ga yozing.

            Diqqat: echo oxiriga yangi qator qoʻshadi, u ham kodlanib ketadi.
        """,
        "hints": ["echo -n 'radar:Tashkent2026' | base64 > auth.txt"],
        "check": """
            [ -f auth.txt ] || fail "auth.txt topilmadi."
            [ "$(tr -d ' \\n' <auth.txt)" = "cmFkYXI6VGFzaGtlbnQyMDI2" ] || fail "auth.txt dagi qiymat notoʻgʻri. Yangi qator ham kodlanib ketmadimi? (echo -n)"
        """,
    },
    # ---------------- hashing ----------------
    {
        "slug": "sha256",
        "title": "SHA-256 xeshi",
        "section": S4,
        "difficulty": "easy",
        "type": "task",
        "readme": """
            release.tar.gz ning SHA-256 xeshini hisoblang va faqat xeshning
            oʻzini (64 ta hex belgi) hash.txt ga yozing.
        """,
        "hints": ["sha256sum release.tar.gz", "| cut -d' ' -f1 > hash.txt"],
        "setup": """
            head -c 50000 /dev/urandom >"$D/release.tar.gz"
        """,
        "check": """
            [ -f hash.txt ] || fail "hash.txt topilmadi."
            [ "$(tr -d ' \\n' <hash.txt)" = "$(sha256sum release.tar.gz | cut -d' ' -f1)" ] || fail "hash.txt dagi xesh release.tar.gz ga mos emas."
        """,
    },
    {
        "slug": "checksum-verify",
        "title": "Buzilgan yuklama",
        "section": S4,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "tool-v3.bin",
        "readme": """
            downloads/ da 6 ta fayl va SHA256SUMS fayli bor. Fayllardan biri
            yuklab olishda buzilgan (yoki almashtirilgan): uning xeshi mos kelmaydi.

            Kalit soʻz: oʻsha faylning nomi.
        """,
        "hints": ["cd downloads && sha256sum -c SHA256SUMS"],
        "setup": """
            mkdir -p "$D/downloads"
            for f in tool-v1.bin tool-v2.bin tool-v3.bin tool-v4.bin docs.pdf install.sh; do head -c 4096 /dev/urandom >"$D/downloads/$f"; done
            (cd "$D/downloads" && sha256sum tool-v1.bin tool-v2.bin tool-v3.bin tool-v4.bin docs.pdf install.sh >SHA256SUMS)
            printf 'X' | dd of="$D/downloads/tool-v3.bin" bs=1 seek=100 conv=notrunc 2>/dev/null
        """,
    },
    {
        "slug": "avalanche",
        "title": "Bitta belgi farqi",
        "section": S4,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "contract-B.txt",
        "readme": """
            Ikki hujjat bor: contract-A.txt va contract-B.txt. Ular koʻzga bir xil
            koʻrinadi, faqat bittasi imzolangan asl nusxa. Asl nusxaning MD5 xeshi:

              ORIGINAL.md5 faylida

            Xeshni hisoblab, qaysi fayl asl ekanini aniqlang. Bitta belgi farqi
            ham xeshni butunlay oʻzgartiradi.
        """,
        "hints": ["md5sum contract-*.txt", "cat ORIGINAL.md5"],
        "setup": """
            printf 'Shartnoma: Radar MChJ 1 000 000 soʻm toʻlaydi.\\n' >"$D/contract-B.txt"
            printf 'Shartnoma: Radar MChJ 7 000 000 soʻm toʻlaydi.\\n' >"$D/contract-A.txt"
            md5sum "$D/contract-B.txt" | cut -d' ' -f1 >"$D/ORIGINAL.md5"
        """,
    },
    {
        "slug": "hash-quiz",
        "title": "Xesh algoritmlari",
        "section": S4,
        "difficulty": "medium",
        "type": "quiz",
        "readme": """
            Xesh uzunliklari va xususiyatlari. Kerak boʻlsa, sinab koʻring:
            echo -n a | md5sum
        """,
        "answers": [
            ("MD5 xeshi necha hex belgidan iborat?", ["32"]),
            ("SHA-1 xeshi necha hex belgi?", ["40"]),
            ("SHA-256 xeshi necha hex belgi?", ["64"]),
            ("SHA-256 xeshi necha bit?", ["256"]),
            ("Ikki xil maʼlumot bir xil xesh bersa, bu nima deb ataladi? (inglizcha)", ["collision", "kolliziya"]),
            ("Yangi tizimlarda yaxlitlik uchun MD5 va SHA-1 tavsiya etiladimi? (ha/yoʻq)", ["yoʻq", "yo'q", "yoq", "no"]),
        ],
    },
    # ---------------- password storage (concepts) ----------------
    {
        "slug": "hash-format",
        "title": "Parol xeshi formati",
        "section": S5,
        "difficulty": "medium",
        "type": "quiz",
        "readme": """
            Tizimlar parolni oʻzi emas, uning xeshini saqlaydi. /etc/shadow dagi
            format:  $id$salt$xesh

            Quyidagi yozuvga qarab javob bering:
              $6$Zq8xT2pL$k3J...(xesh)...
        """,
        "answers": [
            ("$6$ qaysi algoritmni bildiradi?", ["sha512", "sha-512", "sha512crypt"]),
            ("Ushbu yozuvdagi salt qiymati qanday?", ["zq8xt2pl"]),
            ("$1$ prefiksi qaysi eski algoritm?", ["md5", "md5crypt"]),
            ("$2b$ prefiksi qaysi algoritm?", ["bcrypt"]),
            ("Ubuntu 24.04 dagi standart $y$ algoritmi?", ["yescrypt"]),
        ],
    },
    {
        "slug": "salt",
        "title": "Salt nima uchun kerak?",
        "section": S5,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "4",
        "readme": """
            users.db da 10 ta foydalanuvchining parol xeshlari bor. Bu tizim
            salt ishlatmagan: bir xil parol har doim bir xil xesh beradi.
            Shuning uchun bir xil parolli hisoblar darhol koʻzga tashlanadi.

            Eng koʻp takrorlangan xesh nechta hisobda uchraydi? Kalit soʻz: son.
            (Salt boʻlganda bu tahlil ishlamas edi.)
        """,
        "hints": ["cut -d: -f2 users.db | sort | uniq -c | sort -nr"],
        "setup": """
            python3 - "$D/users.db" <<'PY'
            import hashlib, sys
            pw = ["Qwerty123", "Toshkent2024", "Qwerty123", "s3cure!Pass", "Qwerty123", "Toshkent2024", "Bahor#77", "Qwerty123", "Lola_2001", "Zafar99"]
            names = ["aziz", "bekzod", "dilnoza", "elyor", "farrux", "gulnora", "husan", "iroda", "jasur", "kamola"]
            open(sys.argv[1], "w").write("".join(f"{n}:{hashlib.sha256(p.encode()).hexdigest()}\\n" for n, p in zip(names, pw)))
            PY
        """,
    },
    {
        "slug": "password-quiz",
        "title": "Parol xavfsizligi",
        "section": S5,
        "difficulty": "easy",
        "type": "quiz",
        "readme": """
            Parollarni saqlash va mustahkamligi haqida.
        """,
        "answers": [
            ("Har bir parolga qoʻshiladigan tasodifiy qiymat nima deb ataladi? (inglizcha)", ["salt"]),
            ("Parol uzunligi oshsa, uni terib topish qiyinlashadimi? (ha/yoʻq)", ["ha", "yes"]),
            ("Parollarni saqlash uchun ataylab sekin ishlaydigan algoritmlardan biri? (bcrypt, scrypt, argon2 yoki yescrypt)", ["bcrypt", "scrypt", "argon2", "yescrypt", "argon2id"]),
            ("Parollarni ochiq matnda saqlash mumkinmi? (ha/yoʻq)", ["yoʻq", "yo'q", "yoq", "no"]),
            ("Parol bilan birga ikkinchi omil talab qilish qisqacha qanday ataladi? (3 harf)", ["2fa", "mfa"]),
        ],
    },
    # ---------------- symmetric ----------------
    {
        "slug": "caesar",
        "title": "Sezar shifri",
        "section": S6,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "shift_by_seven",
        "readme": """
            caesar.txt Sezar shifri bilan shifrlangan: har bir harf alifboda bir
            xil miqdorda surilgan, lekin ROT13 emas. Bor-yoʻgʻi 25 ta variant bor:
            hammasini sinab koʻring.

            Shifrlangan matn "Kalit soz:" bilan boshlanadi.
        """,
        "hints": ["for n in $(seq 1 25); do ...; done", "tr 'A-Za-z' 'T-ZA-St-za-s' (7 ga orqaga)"],
        "setup": """
            echo "Kalit soz: shift_by_seven" | tr 'A-Za-z' 'H-ZA-Gh-za-g' >"$D/caesar.txt"
        """,
    },
    {
        "slug": "xor",
        "title": "XOR shifri",
        "section": S6,
        "difficulty": "hard",
        "type": "keyword",
        "keyword": "xor_twice_is_identity",
        "readme": """
            secret.xor bitta baytli kalit bilan XOR qilingan. XOR ning xususiyati:
            (A xor K) xor K = A. Shuning uchun xuddi shu kalit bilan yana XOR
            qilish matnni qaytaradi.

            Kalit 1 dan 255 gacha. Ochiq matn "Kalit" soʻzi bilan boshlanadi.
        """,
        "hints": ["python3 -c \"d=open('secret.xor','rb').read(); [print(k, bytes(b^k for b in d)) for k in range(256)]\" | grep Kalit"],
        "setup": """
            python3 -c "import sys; open(sys.argv[1],'wb').write(bytes(b ^ 0x5a for b in b'Kalit: xor_twice_is_identity'))" "$D/secret.xor"
        """,
    },
    {
        "slug": "aes-decrypt",
        "title": "AES bilan ochish",
        "section": S6,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "aes_needs_the_key",
        "readme": """
            vault.enc AES-256-CBC bilan shifrlangan. Kalit paroldan PBKDF2 orqali
            hosil qilingan. Parol: passphrase.txt da (haqiqiy hayotda u alohida
            uzatiladi).

            openssl enc bilan oching.
        """,
        "hints": ["openssl enc -d -aes-256-cbc -pbkdf2 -in vault.enc -pass file:passphrase.txt"],
        "setup": """
            echo "Radar-Vault-2026" >"$D/passphrase.txt"
            printf 'Kalit soʻz: aes_needs_the_key\\n' | openssl enc -aes-256-cbc -pbkdf2 -salt -pass file:"$D/passphrase.txt" -out "$D/vault.enc"
        """,
    },
    {
        "slug": "aes-encrypt",
        "title": "AES bilan shifrlash",
        "section": S6,
        "difficulty": "medium",
        "type": "task",
        "readme": """
            report.txt ni AES-256-CBC bilan shifrlang (PBKDF2 bilan), parol
            "Conos2026". Natijani report.enc ga yozing. Asl fayl qolsin.

            Tekshiruv faylni shu parol bilan ochib, asl nusxa bilan solishtiradi.
        """,
        "hints": ["openssl enc -aes-256-cbc -pbkdf2 -salt -in report.txt -out report.enc -pass pass:Conos2026"],
        "setup": """
            printf 'Choraklik hisobot: daromad 12%% oshdi.\\n' >"$D/report.txt"
        """,
        "check": """
            [ -f report.enc ] || fail "report.enc topilmadi."
            [ -f report.txt ] || fail "Asl report.txt oʻchib ketgan."
            head -c 8 report.enc | grep -q "Salted__" || fail "report.enc openssl enc -salt formatida emas."
            out=$(openssl enc -d -aes-256-cbc -pbkdf2 -in report.enc -pass pass:Conos2026 2>/dev/null | sha256sum)
            [ "$out" = "$(sha256sum <report.txt)" ] || fail "report.enc Conos2026 paroli va -aes-256-cbc -pbkdf2 bilan ochilmadi yoki ichi report.txt ga teng emas."
        """,
    },
    # ---------------- asymmetric ----------------
    {
        "slug": "rsa-decrypt",
        "title": "Yopiq kalit bilan ochish",
        "section": S7,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "only_private_key_opens",
        "readme": """
            Kimdir sizning ochiq kalitingiz (public.pem) bilan xabar shifrlab
            yubordi: message.enc. Uni faqat yopiq kalit (private.pem) ochadi.
        """,
        "hints": ["openssl pkeyutl -decrypt -inkey private.pem -in message.enc"],
        "setup": """
            openssl genpkey -algorithm RSA -pkeyopt rsa_keygen_bits:2048 -out "$D/private.pem" 2>/dev/null
            openssl pkey -in "$D/private.pem" -pubout -out "$D/public.pem"
            printf 'Kalit soʻz: only_private_key_opens\\n' | openssl pkeyutl -encrypt -pubin -inkey "$D/public.pem" -out "$D/message.enc"
        """,
    },
    {
        "slug": "signature",
        "title": "Imzoni tekshirish",
        "section": S7,
        "difficulty": "hard",
        "type": "keyword",
        "keyword": "update-2.sh",
        "readme": """
            Radar kompaniyasi yangilanish skriptlarini oʻz yopiq kaliti bilan
            imzolaydi. updates/ da uchta skript va ularning imzolari (.sig) bor,
            hamda kompaniyaning ochiq kaliti vendor.pub.

            Faqat bitta skriptning imzosi haqiqiy. Qolganlari soxta. Kalit soʻz:
            haqiqiy imzoli skript nomi.
        """,
        "hints": ["openssl dgst -sha256 -verify vendor.pub -signature update-1.sh.sig update-1.sh"],
        "setup": """
            mkdir -p "$D/updates"; cd "$D/updates"
            openssl genpkey -algorithm RSA -pkeyopt rsa_keygen_bits:2048 -out /tmp/vendor.key 2>/dev/null
            openssl genpkey -algorithm RSA -pkeyopt rsa_keygen_bits:2048 -out /tmp/fake.key 2>/dev/null
            openssl pkey -in /tmp/vendor.key -pubout -out vendor.pub
            for n in 1 2 3; do printf '#!/bin/sh\\necho "yangilanish %s"\\n' "$n" >"update-$n.sh"; done
            openssl dgst -sha256 -sign /tmp/fake.key -out update-1.sh.sig update-1.sh
            openssl dgst -sha256 -sign /tmp/vendor.key -out update-2.sh.sig update-2.sh
            openssl dgst -sha256 -sign /tmp/vendor.key -out update-3.sh.sig update-2.sh
            rm -f /tmp/vendor.key /tmp/fake.key
            cd - >/dev/null
        """,
    },
    {
        "slug": "ssh-keygen",
        "title": "SSH kalit juftligi",
        "section": S7,
        "difficulty": "medium",
        "type": "task",
        "readme": """
            Parol oʻrniga kalit bilan kirish uchun kalit juftligi kerak.

            Topshiriq: shu papkada ed25519 turidagi kalit juftligi yarating:
              mykey      (yopiq kalit)
              mykey.pub  (ochiq kalit)
            Izoh (comment) sifatida "user@conos" yozilsin. Parolsiz boʻlishi mumkin.
        """,
        "hints": ["ssh-keygen -t ed25519 -f mykey -C user@conos -N ''"],
        "check": """
            [ -f mykey ] && [ -f mykey.pub ] || fail "mykey va mykey.pub topilmadi."
            read -r t _ c <mykey.pub
            [ "$t" = "ssh-ed25519" ] || fail "Kalit turi ed25519 emas."
            [ "$c" = "user@conos" ] || fail "Ochiq kalit izohi user@conos emas."
            a=$(ssh-keygen -l -f mykey.pub 2>/dev/null | cut -d' ' -f2)
            b=$(asuser ssh-keygen -y -P '' -f "$D/mykey" 2>/dev/null | ssh-keygen -l -f - 2>/dev/null | cut -d' ' -f2)
            [ -n "$a" ] && [ "$a" = "$b" ] || fail "mykey va mykey.pub bir juftlik emas (yoki yopiq kalit parol bilan himoyalangan)."
        """,
    },
    {
        "slug": "certificate",
        "title": "Sertifikatni oʻqish",
        "section": S7,
        "difficulty": "medium",
        "type": "keyword",
        "keyword": "Radar Issuing CA",
        "readme": """
            server.crt radar.uz saytining X.509 sertifikati. HTTPS da brauzer aynan
            shu sertifikatni tekshiradi.

            Kalit soʻz: sertifikatni bergan markaz (Issuer) ning CN qiymati,
            masalan:  My CA Name
        """,
        "hints": ["openssl x509 -in server.crt -noout -issuer -subject -dates"],
        "setup": """
            cd /tmp
            openssl req -x509 -newkey rsa:2048 -nodes -keyout ca.key -out ca.crt -days 3650 -subj "/C=UZ/O=Radar/CN=Radar Issuing CA" 2>/dev/null
            openssl req -newkey rsa:2048 -nodes -keyout srv.key -out srv.csr -subj "/C=UZ/O=Radar/CN=radar.uz" 2>/dev/null
            openssl x509 -req -in srv.csr -CA ca.crt -CAkey ca.key -CAcreateserial -out "$D/server.crt" -days 365 2>/dev/null
            rm -f ca.key ca.crt ca.srl srv.key srv.csr
            cd - >/dev/null
        """,
    },
    {
        "slug": "asym-quiz",
        "title": "Asimmetrik kriptografiya testi",
        "section": S7,
        "difficulty": "medium",
        "type": "quiz",
        "readme": """
            Ochiq va yopiq kalitlar, imzolar va TLS haqida. Javoblar: "ochiq" yoki
            "yopiq", yoki qisqa atama.
        """,
        "answers": [
            ("Sizga xabar yubormoqchi boʻlgan odam qaysi kalitingiz bilan shifrlaydi?", ["ochiq", "public"]),
            ("Raqamli imzo qaysi kalit bilan yaratiladi?", ["yopiq", "private"]),
            ("Imzo qaysi kalit bilan tekshiriladi?", ["ochiq", "public"]),
            ("SSH da serverga qaysi kalit nusxalanadi (authorized_keys)?", ["ochiq", "public"]),
            ("HTTPS ning shifrlash protokoli qisqacha? (3 harf)", ["tls"]),
            ("RSA xavfsizligi katta sonni nimaga ajratish qiyinligiga asoslangan? (bitta soʻz)", ["tub", "primes", "faktorlar", "koʻpaytuvchilar", "ko'paytuvchilar"]),
        ],
    },
]

SOLVES = {
    "binary": 'for b in $(cat message.bin); do printf "\\\\x$(printf %x $((2#$b)))"; done > /tmp/b.txt; ./checker "$(cat /tmp/b.txt)"',
    "hex-decode": './checker "$(xxd -r -p dump.hex | sed "s/.*: //")"',
    "magic-bytes": './checker png',
    "hex-patch": "printf '\\x01' | dd of=config.bin bs=1 seek=16 conv=notrunc 2>/dev/null && ./verify",
    "iconv": './checker "$(iconv -f UTF-16 -t UTF-8 note.txt | sed "s/.*: //")"',
    "base64": './checker "$(base64 -d secret.txt | sed "s/.*: //")"',
    "base64-layers": './checker "$(base64 -d onion.txt | xxd -r -p | base64 -d | xxd -r -p | base64 -d | sed "s/.*: //")"',
    "base64-encode": "echo -n 'radar:Tashkent2026' | base64 > auth.txt && ./verify",
    "sha256": "sha256sum release.tar.gz | cut -d' ' -f1 > hash.txt && ./verify",
    "checksum-verify": "cd downloads && n=$(sha256sum -c SHA256SUMS 2>/dev/null | grep FAILED | cut -d: -f1) && cd .. && ./checker \"$n\"",
    "avalanche": "./checker \"$(md5sum contract-*.txt | grep \"$(cat ORIGINAL.md5)\" | awk '{print $2}')\"",
    "salt": "./checker \"$(cut -d: -f2 users.db | sort | uniq -c | sort -nr | head -1 | awk '{print $1}')\"",
    "caesar": "./checker \"$(tr 'A-Za-z' 'T-ZA-St-za-s' < caesar.txt | sed 's/.*: //')\"",
    "xor": 'python3 -c "import sys; d=open(sys.argv[1],\'rb\').read(); print(bytes(b ^ 90 for b in d).decode())" secret.xor > /tmp/x.txt; ./checker "$(cut -d" " -f2 /tmp/x.txt)"',
    "aes-decrypt": './checker "$(openssl enc -d -aes-256-cbc -pbkdf2 -in vault.enc -pass file:passphrase.txt | sed "s/.*: //")"',
    "aes-encrypt": "openssl enc -aes-256-cbc -pbkdf2 -salt -in report.txt -out report.enc -pass pass:Conos2026 && ./verify",
    "rsa-decrypt": './checker "$(openssl pkeyutl -decrypt -inkey private.pem -in message.enc | sed "s/.*: //")"',
    "signature": "cd updates && for n in 1 2 3; do openssl dgst -sha256 -verify vendor.pub -signature update-$n.sh.sig update-$n.sh >/dev/null 2>&1 && ok=update-$n.sh; done; cd .. && ./checker \"$ok\"",
    "ssh-keygen": "ssh-keygen -q -t ed25519 -f mykey -C user@conos -N '' && ./verify",
    "certificate": "./checker \"$(openssl x509 -in server.crt -noout -issuer | sed 's/.*CN *= *//')\"",
}
