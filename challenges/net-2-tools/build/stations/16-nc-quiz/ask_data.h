#ifndef ASK_DATA_H
#define ASK_DATA_H
#define N_QUESTIONS 6
static const char *Q_TEXTS[N_QUESTIONS] = {
  "nc da tinglash rejimi varianti?",
  "nc da UDP rejimi varianti?",
  "nc da port skanerlash (maʼlumot yubormasdan) varianti?",
  "Hujumchi nishondagi portga ulanib qobiq oladigan usul? (inglizcha, ikki soʻz)",
  "Nishon hujumchiga oʻzi ulanadigan usul? (inglizcha, ikki soʻz)",
  "Firewall kiruvchi ulanishlarni toʻssa, qaysi biri koʻproq ishlaydi: bind yoki reverse?",
};
static const char *A_HASHES[N_QUESTIONS][3] = {
  {"8d29a0f35918ca625667b2858e1c366e227ecbb424c5b30d008a1b2ec709e6d2", NULL},
  {"99f14531f2599afdb9ace38c18c10740fd29ca1bdcdb7d0460fd799001d567bd", NULL},
  {"cac3c371c8f2e17e79214e0fae22255e0f1fad169bac56d2f8a10d7fd54846cb", NULL},
  {"5e68009c58fe0c80c3e6b10e833f588ff922852eb3b1c184889b40ec5e45655b", NULL},
  {"fa1d0247b2b4f48718d07ec749999a6fb6a9eddd0a065fb130fed5008e9b0df5", NULL},
  {"b2d7f24e833051d5fc296d4a747281e9d155ecfb636b983cfd70b51ed9b45a32", "fa1d0247b2b4f48718d07ec749999a6fb6a9eddd0a065fb130fed5008e9b0df5", NULL},
};
#define KEY_TEXT_HASHES "8d29a0f35918ca625667b2858e1c366e227ecbb424c5b30d008a1b2ec709e6d2|99f14531f2599afdb9ace38c18c10740fd29ca1bdcdb7d0460fd799001d567bd|cac3c371c8f2e17e79214e0fae22255e0f1fad169bac56d2f8a10d7fd54846cb|5e68009c58fe0c80c3e6b10e833f588ff922852eb3b1c184889b40ec5e45655b|fa1d0247b2b4f48718d07ec749999a6fb6a9eddd0a065fb130fed5008e9b0df5|b2d7f24e833051d5fc296d4a747281e9d155ecfb636b983cfd70b51ed9b45a32"
#define FLAG_XOR_HEX "7e0d3fc4d93444bb802fd1874eeb0fbe"
#define FLAG_LEN 16
#endif
