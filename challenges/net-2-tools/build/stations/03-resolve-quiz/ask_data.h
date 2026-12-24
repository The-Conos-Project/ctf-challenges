#ifndef ASK_DATA_H
#define ASK_DATA_H
#define N_QUESTIONS 5
static const char *Q_TEXTS[N_QUESTIONS] = {
  "DNS serverlar manzili yoziladigan fayl?",
  "Qoʻlda nom-IP juftliklari yoziladigan fayl?",
  "Qaysi manba birinchi tekshirilishini belgilovchi fayl?",
  "nsswitch.conf dagi hosts qatorida /etc/hosts ni bildiruvchi soʻz?",
  "Tizim kutubxonasi orqali nom yechadigan buyruq (getent ...)?",
};
static const char *A_HASHES[N_QUESTIONS][3] = {
  {"95f03ffa45a7d998216b9e8338782aff0bc5793a5fc051549c62696540724d5e", "4619031467337fd042a42521a188476ea31c339587bc0219b4f2fa931dc40e89", NULL},
  {"4a666ea3a3b04a24f574974df10592d51bd191614ee41b02d09f6d13c0c2f52a", "4f8a2cc398d8664277a96a7843ab4958ab1d0a347cbe7c071fde0fcb58230793", NULL},
  {"a42629617a16e4fea0486435eb0d4924ee109613684cf5c5e6674fc6a65370d9", "218f84f59fbb1c5abdaf35ceba6f60faad769ec3a552b6c8a0b04fb773e70017", NULL},
  {"3d7db37d08f9140fd09f12b9621cd0954b6d56a9d2f357fb2c7f5d62636d2fd1", NULL},
  {"b8254fc2ede9ca9eaea3f1b8b2d69a3a6f074281bfbe788b95d367ce22346cf4", "7cb158d7a60e1f39d37dadfa9c3ff6528458644bdcca680dc256e3dd0e5f7fe1", NULL},
};
#define KEY_TEXT_HASHES "95f03ffa45a7d998216b9e8338782aff0bc5793a5fc051549c62696540724d5e|4a666ea3a3b04a24f574974df10592d51bd191614ee41b02d09f6d13c0c2f52a|a42629617a16e4fea0486435eb0d4924ee109613684cf5c5e6674fc6a65370d9|3d7db37d08f9140fd09f12b9621cd0954b6d56a9d2f357fb2c7f5d62636d2fd1|b8254fc2ede9ca9eaea3f1b8b2d69a3a6f074281bfbe788b95d367ce22346cf4"
#define FLAG_XOR_HEX "955516bf2c677dda1622240d8f895cb1fe528d5cde"
#define FLAG_LEN 21
#endif
