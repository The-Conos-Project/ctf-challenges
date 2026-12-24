#ifndef ASK_DATA_H
#define ASK_DATA_H
#define N_QUESTIONS 6
static const char *Q_TEXTS[N_QUESTIONS] = {
  "true && echo A || echo B",
  "false && echo A || echo B",
  "[ 5 -gt 3 ] && echo ha",
  "[ -z \"\" ] && echo boʻsh",
  "[ abc = abc ] || echo farq; echo tamom",
  "Testlarda 'teng emas' sonlar uchun qaysi operator? (masalan -eq)",
};
static const char *A_HASHES[N_QUESTIONS][3] = {
  {"ca978112ca1bbdcafac231b39a23dc4da786eff8147c4e72b9807785afee48bb", NULL},
  {"3e23e8160039594a33894f6564e1b1348bbd7a0088d42c4acb73eeaed59c009d", NULL},
  {"8693873cd8f8a2d9c7c596477180f851e525f4eaf55a4f637b445cb442a5e340", NULL},
  {"2a5d4d3136988375c1e2a040c883f2b6526ba5ccd5e0e8b5599660767a465fa1", "d7fe317be014b5f2a9c4e6b6d4cb5bf6192583acbcf3f410e764828da0ba095a", NULL},
  {"5f0e290ae7905506f772682fc9ce11259ee4dfb4c6942d81b691f80bf657518f", NULL},
  {"2ab65c2ce64a92c450ffe42fcdef3b1767c216e23153d2d4b0e65e4e5ba6bb09", NULL},
};
#define KEY_TEXT_HASHES "ca978112ca1bbdcafac231b39a23dc4da786eff8147c4e72b9807785afee48bb|3e23e8160039594a33894f6564e1b1348bbd7a0088d42c4acb73eeaed59c009d|8693873cd8f8a2d9c7c596477180f851e525f4eaf55a4f637b445cb442a5e340|2a5d4d3136988375c1e2a040c883f2b6526ba5ccd5e0e8b5599660767a465fa1|5f0e290ae7905506f772682fc9ce11259ee4dfb4c6942d81b691f80bf657518f|2ab65c2ce64a92c450ffe42fcdef3b1767c216e23153d2d4b0e65e4e5ba6bb09"
#define FLAG_XOR_HEX "426b57a8bf58a819f546fbedff99cf935580"
#define FLAG_LEN 18
#endif
