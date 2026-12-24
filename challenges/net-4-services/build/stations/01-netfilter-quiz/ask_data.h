#ifndef ASK_DATA_H
#define ASK_DATA_H
#define N_QUESTIONS 8
static const char *Q_TEXTS[N_QUESTIONS] = {
  "Paket filtrlash qoidalari turadigan standart jadval?",
  "Kompyuterning oʻziga kirayotgan paketlar zanjiri?",
  "Kompyuterdan chiqayotgan paketlar zanjiri?",
  "Kompyuter orqali boshqa tarmoqqa oʻtayotgan paketlar zanjiri?",
  "Hech bir qoida mos kelmasa nima qoʻllanadi? (inglizcha, bitta soʻz)",
  "Ulanish holatini eslab qoladigan fayervol qanday ataladi? (inglizcha)",
  "Paketni javobsiz tashlab yuboradigan amal?",
  "Paketni rad etib, joʻnatuvchiga xabar beradigan amal?",
};
static const char *A_HASHES[N_QUESTIONS][3] = {
  {"dfc3376b8266c66e8c24736645128a5f93ccf1df6f381286ffbda654fec8f21c", NULL},
  {"c96c6d5be8d08a12e7b5cdc1b207fa6b2430974c86803d8891675e76fd992c20", NULL},
  {"e0ee8bb50685e05fa0f47ed04203ae953fdfd055f5bd2892ea186504254f8c3a", NULL},
  {"9dc08e4033827c93f48cabc2f61e3f9817b51a7f1bcfa513a7537dcbc5d162e7", NULL},
  {"823412d1eacb67956220e532959f0104603057c88704863ca38e7cd188fda812", "cbb35812309f1ca76724316d2fb46734f93f85c2ce240bdde1bd1a1f871064f3", NULL},
  {"58bdfeb61cba4c3ca0a276b86e54c7ebadb30bded1e0de68838af234f8ffbb0a", NULL},
  {"d90ee9ccf6bea1d2942a7b21319338198dec2a746f8a0d0771621f00da2e0864", NULL},
  {"084e990a49ba65e622926853785e0ed05c63fc7fbf798a26e8242b5ee3d7ce9f", NULL},
};
#define KEY_TEXT_HASHES "dfc3376b8266c66e8c24736645128a5f93ccf1df6f381286ffbda654fec8f21c|c96c6d5be8d08a12e7b5cdc1b207fa6b2430974c86803d8891675e76fd992c20|e0ee8bb50685e05fa0f47ed04203ae953fdfd055f5bd2892ea186504254f8c3a|9dc08e4033827c93f48cabc2f61e3f9817b51a7f1bcfa513a7537dcbc5d162e7|823412d1eacb67956220e532959f0104603057c88704863ca38e7cd188fda812|58bdfeb61cba4c3ca0a276b86e54c7ebadb30bded1e0de68838af234f8ffbb0a|d90ee9ccf6bea1d2942a7b21319338198dec2a746f8a0d0771621f00da2e0864|084e990a49ba65e622926853785e0ed05c63fc7fbf798a26e8242b5ee3d7ce9f"
#define FLAG_XOR_HEX "f500a7d6de6034a03c20f055c6b57c10e23e62e7720402"
#define FLAG_LEN 23
#endif
