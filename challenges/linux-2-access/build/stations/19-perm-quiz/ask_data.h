#ifndef ASK_DATA_H
#define ASK_DATA_H
#define N_QUESTIONS 7
static const char *Q_TEXTS[N_QUESTIONS] = {
  "rwxr-x--- sakkizlikda?",
  "rw-r--r-- sakkizlikda?",
  "rwx------ sakkizlikda?",
  "640 ramziy koʻrinishda? (9 ta belgi)",
  "755 ramziy koʻrinishda? (9 ta belgi)",
  "Fayl egasini oʻzgartiradigan buyruq?",
  "Guruhga yozish ruxsatini olib tashlovchi chmod ifodasi?",
};
static const char *A_HASHES[N_QUESTIONS][2] = {
  {"64d095f2fecfdeb907dae5403b10966c4ae755b7598aa078cb932e345bd0b5d0", NULL},
  {"87e50b28705900bb064d1e9df1bd6cf55a7efa01cc16c6cf0703f491a1f13d44", NULL},
  {"99ee50221221864d50c60baea6f14d8ac2e235cc6e78be6088cd40cc97fca394", NULL},
  {"bbd90b7c0ea30f09a2a0265124914d24a93065552474fb152c58d9aa3c526470", NULL},
  {"f233735b02684037e3cf83c768929b81401b06df7325829a64297c58166e37a2", NULL},
  {"f92b5215aa322cc1e02f2d805b390d62d5ff942c8fa66e53f417a10abbb959cd", NULL},
  {"14a351e54a7ee6ad346f0151a62ab53d670cc80a02a9d656cad2be5fdf49447a", NULL},
};
#define KEY_TEXT_HASHES "64d095f2fecfdeb907dae5403b10966c4ae755b7598aa078cb932e345bd0b5d0|87e50b28705900bb064d1e9df1bd6cf55a7efa01cc16c6cf0703f491a1f13d44|99ee50221221864d50c60baea6f14d8ac2e235cc6e78be6088cd40cc97fca394|bbd90b7c0ea30f09a2a0265124914d24a93065552474fb152c58d9aa3c526470|f233735b02684037e3cf83c768929b81401b06df7325829a64297c58166e37a2|f92b5215aa322cc1e02f2d805b390d62d5ff942c8fa66e53f417a10abbb959cd|14a351e54a7ee6ad346f0151a62ab53d670cc80a02a9d656cad2be5fdf49447a"
#define FLAG_XOR_HEX "f83c0ea79d1698415ab7ee8e6bcaaa350fe79b"
#define FLAG_LEN 19
#endif
