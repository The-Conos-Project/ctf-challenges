#ifndef ASK_DATA_H
#define ASK_DATA_H
#define N_QUESTIONS 6
static const char *Q_TEXTS[N_QUESTIONS] = {
  "/etc/passwd da nechta maydon bor?",
  "Parol xeshlari qaysi faylda saqlanadi?",
  "Shadow da $6$ bilan boshlanadigan xesh qaysi algoritm? (masalan md5)",
  "Ubuntu 24.04 dagi $y$ prefiksi qaysi algoritm?",
  "Tizimga kira olmaydigan xizmat hisoblari uchun odatiy qobiq?",
  "Oddiy foydalanuvchilar UID si Ubuntu da qaysi sondan boshlanadi?",
};
static const char *A_HASHES[N_QUESTIONS][4] = {
  {"7902699be42c8a8e46fbbb4501726517e86b22c56a189f7625a6da49081b2451", "d0d0367fcfb096447c09db33215b32dfbb953d6ccc2678a3cd6081a1fe13cc30", NULL},
  {"7b5ddf499844cf05866927513cf62fee9af8c281812def040b964146b0ea87d6", "0bb09d80600eec3eb9d7793a6f859bedde2a2d83899b70bd78e961ed674b32f4", NULL},
  {"a396244643b56de4a1642b5acae5947024650bb00b9785d9671046c247e71404", "57dcc5e77891e589e232475c0183279e40a066f370ccfbad482f5375056fa8c4", NULL},
  {"0400c7995fa7e98bf2edeba4c50692e1aa5d386f1dbb7874ec897142d49ce088", NULL},
  {"67ca178f05a97b220a5e04afa4dea962d5eac054ef16facd99b4d0f2f583b71c", "ba9abeca6d1f9283ee52aaa4db2114df4374a5ae9c2af490824be02fb27e0d0f", "f7d5620f53ca236468d1fbd95af3c4f289eea25b4c264c882720a6b3bd7aeee0", NULL},
  {"40510175845988f13f6162ed8526f0b09f73384467fa855e1e79b44a56562a58", NULL},
};
#define KEY_TEXT_HASHES "7902699be42c8a8e46fbbb4501726517e86b22c56a189f7625a6da49081b2451|7b5ddf499844cf05866927513cf62fee9af8c281812def040b964146b0ea87d6|a396244643b56de4a1642b5acae5947024650bb00b9785d9671046c247e71404|0400c7995fa7e98bf2edeba4c50692e1aa5d386f1dbb7874ec897142d49ce088|67ca178f05a97b220a5e04afa4dea962d5eac054ef16facd99b4d0f2f583b71c|40510175845988f13f6162ed8526f0b09f73384467fa855e1e79b44a56562a58"
#define FLAG_XOR_HEX "7cd0da8de8b3aeab22cc1a0caaf614456f252aff92bcef"
#define FLAG_LEN 23
#endif
