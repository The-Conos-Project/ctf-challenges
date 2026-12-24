#ifndef ASK_DATA_H
#define ASK_DATA_H
#define N_QUESTIONS 7
static const char *Q_TEXTS[N_QUESTIONS] = {
  "Paketlar roʻyxatini (indeksni) yangilaydigan buyruq?",
  "Oʻrnatilgan paketlarni yangi versiyaga oʻtkazadigan buyruq?",
  "Nomi yoki tavsifi boʻyicha paket qidiradigan buyruq?",
  "Paket haqida batafsil maʼlumot chiqaradigan buyruq?",
  "Paketni sozlama fayllari bilan birga oʻchiradigan buyruq?",
  "Endi kerak boʻlmagan bogʻliqliklarni oʻchiradigan buyruq?",
  "Yetishmayotgan bogʻliqliklarni tuzatadigan apt buyrugʻi?",
};
static const char *A_HASHES[N_QUESTIONS][4] = {
  {"b3f70d1b1c9cab5524d00a5c658ebd69e63cf592ffbbf1e7ea456604846747fc", NULL},
  {"d3d60ccdce084ef87d7c889e748623464d8229022acf6c91896b38c0aaddc563", NULL},
  {"63293046b0ebf08e14c7d7a05f1ec02aa98a8871fbfceebfe1c08e997cf464fd", "e380f357e1c258a94973465c50447aeab9efc74253216f07632727dd9c00d4d2", NULL},
  {"a91468f1ae58265ca0e6d5019592cb4b3ca4c6e5832066af73ba78c666354774", "cc78eaccf7850aff82e9f170cf0b0bc2cec2cbb9043bb11eabae296b32996322", NULL},
  {"814da01c77cd948899d900daccf81e4905deb2d8f7130ac197411531bd6e61d5", "ca07dddbe4a512687f6ec29255a1f0960375825076bb6b66aaab26242e0d82ea", NULL},
  {"30ee059b1dd86e732cd316788b580a463b5956a5f22c2ac25a2c3f0cb8f18845", NULL},
  {"a843d0d7e2428f2530a153e54d4ef281afa8867e07526aa0ec371548230cab36", "10901a965b4443916e9ed8e03a467b6316f23e42aacb194f10ab690112a5d60c", "346b3b3c6266e577872e9b6eb99ec9b0b3088f547570681642dbf07f28dc4ce2", NULL},
};
#define KEY_TEXT_HASHES "b3f70d1b1c9cab5524d00a5c658ebd69e63cf592ffbbf1e7ea456604846747fc|d3d60ccdce084ef87d7c889e748623464d8229022acf6c91896b38c0aaddc563|63293046b0ebf08e14c7d7a05f1ec02aa98a8871fbfceebfe1c08e997cf464fd|a91468f1ae58265ca0e6d5019592cb4b3ca4c6e5832066af73ba78c666354774|814da01c77cd948899d900daccf81e4905deb2d8f7130ac197411531bd6e61d5|30ee059b1dd86e732cd316788b580a463b5956a5f22c2ac25a2c3f0cb8f18845|a843d0d7e2428f2530a153e54d4ef281afa8867e07526aa0ec371548230cab36"
#define FLAG_XOR_HEX "721f36217ee871bdd0c8b0cbfadb30c0f362"
#define FLAG_LEN 18
#endif
