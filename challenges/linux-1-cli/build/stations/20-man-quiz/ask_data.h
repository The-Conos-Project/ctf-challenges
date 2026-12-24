#ifndef ASK_DATA_H
#define ASK_DATA_H
#define N_QUESTIONS 6
static const char *Q_TEXTS[N_QUESTIONS] = {
  "Foydalanuvchi buyruqlari man sahifalarning nechanchi boʻlimida?",
  "Tizim chaqiruvlari (system calls) nechanchi boʻlimda?",
  "Sozlama fayllari formati nechanchi boʻlimda?",
  "Tizim maʼmuriyati buyruqlari nechanchi boʻlimda?",
  "Qoʻllanmalarni kalit soʻz boʻyicha qidiradigan man varianti?",
  "man ichida pastga qarab qidirish uchun qaysi belgi bosiladi?",
};
static const char *A_HASHES[N_QUESTIONS][3] = {
  {"6b86b273ff34fce19d6b804eff5a3f5747ada4eaa22f1d49c01e52ddb7875b4b", NULL},
  {"d4735e3a265e16eee03f59718b9b5d03019c07d8b6c51f90da3a666eec13ab35", NULL},
  {"ef2d127de37b942baad06145e54b0c619a1f22327b2ebbcfbec78f5564afe39d", NULL},
  {"2c624232cdd221771294dfbb310aca000a0df6ac8b66b696d90ef06fdefb64a3", NULL},
  {"2491456786e2f980156bb6d6932d5f25deea5b8b234c1a89766ff9280ab1f280", "1262230358a2ca01cb0ddb745a30e4690f7e5cdb301a3f877d2412ecd32846f2", NULL},
  {"8a5edab282632443219e051e4ade2d1d5bbc671c781051bf1437897cbdfea0f1", NULL},
};
#define KEY_TEXT_HASHES "6b86b273ff34fce19d6b804eff5a3f5747ada4eaa22f1d49c01e52ddb7875b4b|d4735e3a265e16eee03f59718b9b5d03019c07d8b6c51f90da3a666eec13ab35|ef2d127de37b942baad06145e54b0c619a1f22327b2ebbcfbec78f5564afe39d|2c624232cdd221771294dfbb310aca000a0df6ac8b66b696d90ef06fdefb64a3|2491456786e2f980156bb6d6932d5f25deea5b8b234c1a89766ff9280ab1f280|8a5edab282632443219e051e4ade2d1d5bbc671c781051bf1437897cbdfea0f1"
#define FLAG_XOR_HEX "da65b0df8087ae863aea1adda1124e0c62b0"
#define FLAG_LEN 18
#endif
