#ifndef ASK_DATA_H
#define ASK_DATA_H
#define N_QUESTIONS 6
static const char *Q_TEXTS[N_QUESTIONS] = {
  "Argumentlar soni qaysi oʻzgaruvchida?",
  "Barcha argumentlar (alohida-alohida) qaysi oʻzgaruvchida?",
  "Oxirgi buyruqning chiqish kodi qaysi oʻzgaruvchida?",
  "Skriptning oʻz nomi qaysi oʻzgaruvchida?",
  "Joriy qobiq jarayonining PID si qaysi oʻzgaruvchida?",
  "Muvaffaqiyatli tugagan buyruqning chiqish kodi?",
};
static const char *A_HASHES[N_QUESTIONS][3] = {
  {"984bfec110aa9aa54e64d0bec35a3fa2a0e4d7a98a6d3aafa15e3fce3eb63d74", NULL},
  {"c3b845abdaedebf19beec1e7b9835edb0f825fa316b02035caf86e01a592937b", "d9f1781d56654d36ea1091469a044ca6f327851731f59cb3653efc2bc75db6b4", NULL},
  {"3a7494a25ddba0825f3b329bd0f3c370086396e2ede4204819e1d223f85a2468", NULL},
  {"ce66470e18f3579ac7665d2a660da03089cd89698b57c5e900e8ba608bb394ee", NULL},
  {"523ff5b67fd322021659211b7d2ac1dec73e61168c15d4b3a6ef1102f95f2206", NULL},
  {"5feceb66ffc86f38d952786c6d696c79c2dbc239dd4e91b46729d73a27fb57e9", NULL},
};
#define KEY_TEXT_HASHES "984bfec110aa9aa54e64d0bec35a3fa2a0e4d7a98a6d3aafa15e3fce3eb63d74|c3b845abdaedebf19beec1e7b9835edb0f825fa316b02035caf86e01a592937b|3a7494a25ddba0825f3b329bd0f3c370086396e2ede4204819e1d223f85a2468|ce66470e18f3579ac7665d2a660da03089cd89698b57c5e900e8ba608bb394ee|523ff5b67fd322021659211b7d2ac1dec73e61168c15d4b3a6ef1102f95f2206|5feceb66ffc86f38d952786c6d696c79c2dbc239dd4e91b46729d73a27fb57e9"
#define FLAG_XOR_HEX "f732e4181f40f5e0b2838d76f9708e6af3593e916f"
#define FLAG_LEN 21
#endif
