#ifndef ASK_DATA_H
#define ASK_DATA_H
#define N_QUESTIONS 7
static const char *Q_TEXTS[N_QUESTIONS] = {
  "Oʻzgaruvchini bolalar jarayonlariga oʻtkazadigan buyruq?",
  "Oʻzgaruvchini butunlay oʻchiradigan buyruq?",
  "Interaktiv bash har ochilganda oʻqiladigan, uy katalogidagi fayl?",
  "Faylni joriy qobiqda qayta oʻqitadigan buyruq (bashrc ni yangilash)?",
  "Oxirgi buyruqni qayta bajaradigan tarix ifodasi?",
  "Yadro nomi, versiyasi va arxitekturasini bir qatorda chiqaradigan buyruq?",
  "Qobiq buyruqlarni qidiradigan kataloglar roʻyxati qaysi oʻzgaruvchida?",
};
static const char *A_HASHES[N_QUESTIONS][4] = {
  {"d46aee08cc49f6d1eb41800c1d6bab4506c960c700cff0efffe490d7cb1de5e3", NULL},
  {"6cbf83e080936a8f15fc9acf8777b21dd8ed68c88be41e29f33ed5b5e1adbe52", NULL},
  {"47e4d9c40c4c556785013534c987df9eeaed40029d4c90ebe00058c864de953f", "b7cf3e96e1f74fc148d130e98db1c65c7b8eb4f5b668668fa71f26768796a5b0", "be1a7d245581ad5438149bf3e9e87037f0d20622ed912fc50dcad03febae074c", NULL},
  {"41cf6794ba4200b839c53531555f0f3998df4cbb01a4d5cb0b94e3ca5e23947d", "cdb4ee2aea69cc6a83331bbe96dc2caa9a299d21329efb0336fc02a82e1839a8", NULL},
  {"233d26e97f6469a0a7e0369bfb9ff2504cc5e0037df310c7600d18d62deebce4", NULL},
  {"28ba533b0f3c4df63d6b4a5ead73860697bdf735bb353e4ca928474889eb8a15", NULL},
  {"a0af9f865bf637e6736817f4ce552e4cdf7b8c36ea75bc254c1d1f0af744b5bf", "78ad0d4dec8f077f1e5f3926d066c4e0ea9764e57449ee7f3ead9e22daf39b38", NULL},
};
#define KEY_TEXT_HASHES "d46aee08cc49f6d1eb41800c1d6bab4506c960c700cff0efffe490d7cb1de5e3|6cbf83e080936a8f15fc9acf8777b21dd8ed68c88be41e29f33ed5b5e1adbe52|47e4d9c40c4c556785013534c987df9eeaed40029d4c90ebe00058c864de953f|41cf6794ba4200b839c53531555f0f3998df4cbb01a4d5cb0b94e3ca5e23947d|233d26e97f6469a0a7e0369bfb9ff2504cc5e0037df310c7600d18d62deebce4|28ba533b0f3c4df63d6b4a5ead73860697bdf735bb353e4ca928474889eb8a15|a0af9f865bf637e6736817f4ce552e4cdf7b8c36ea75bc254c1d1f0af744b5bf"
#define FLAG_XOR_HEX "7fd015e9acc76ba32a983547b63cdfa93919"
#define FLAG_LEN 18
#endif
