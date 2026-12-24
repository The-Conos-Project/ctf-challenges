#ifndef ASK_DATA_H
#define ASK_DATA_H
#define N_QUESTIONS 7
static const char *Q_TEXTS[N_QUESTIONS] = {
  "Muvaffaqiyatli javob kodi?",
  "Sahifa topilmadi kodi?",
  "Login kerak (autentifikatsiya) kodi?",
  "Ruxsat yoʻq (taqiqlangan) kodi?",
  "Vaqtinchalik yoʻnaltirish kodi? (302 yoki 301)",
  "curl da faqat sarlavhalarni oladigan variant?",
  "curl da proksi beradigan variant?",
};
static const char *A_HASHES[N_QUESTIONS][4] = {
  {"27badc983df1780b60c2b3fa9d3a19a00e46aac798451f0febdca52920faaddf", NULL},
  {"6b3c238ebcf1f3c07cf0e556faa82c6b8fe96840ff4b6b7e9962a2d855843a0b", NULL},
  {"dcaadad1cfce437735b81ab025f776e5857e48558c47f6960e6a5f2595664a85", NULL},
  {"d26eae87829adde551bf4b852f9da6b8c3c2db9b65b8b68870632a2db5f53e00", NULL},
  {"f32828acecb4282c87eaa554d2e1db74e418cd6845843012463a3324028bdd9d", NULL},
  {"444c8974fcf3d4d990db382d0a6ed1d69ffc4caa10da28afd7ab561fd7f27ced", "444c8974fcf3d4d990db382d0a6ed1d69ffc4caa10da28afd7ab561fd7f27ced", "26655b723f3bfee11ca708295bd699fdedc8f358b85fe70b20b594f45904d836", NULL},
  {"a420962426d711880258b007d6767792992f6700fa93f127dafe1f7333e50466", "ee947882987d5137b3bff452cbde8f8fdf102fb27570717a1e20584c2a0c4168", NULL},
};
#define KEY_TEXT_HASHES "27badc983df1780b60c2b3fa9d3a19a00e46aac798451f0febdca52920faaddf|6b3c238ebcf1f3c07cf0e556faa82c6b8fe96840ff4b6b7e9962a2d855843a0b|dcaadad1cfce437735b81ab025f776e5857e48558c47f6960e6a5f2595664a85|d26eae87829adde551bf4b852f9da6b8c3c2db9b65b8b68870632a2db5f53e00|f32828acecb4282c87eaa554d2e1db74e418cd6845843012463a3324028bdd9d|444c8974fcf3d4d990db382d0a6ed1d69ffc4caa10da28afd7ab561fd7f27ced|a420962426d711880258b007d6767792992f6700fa93f127dafe1f7333e50466"
#define FLAG_XOR_HEX "b7b533e932470d811e03284d4da5834cb1ae"
#define FLAG_LEN 18
#endif
