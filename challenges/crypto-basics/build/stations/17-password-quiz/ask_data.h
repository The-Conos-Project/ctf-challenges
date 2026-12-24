#ifndef ASK_DATA_H
#define ASK_DATA_H
#define N_QUESTIONS 5
static const char *Q_TEXTS[N_QUESTIONS] = {
  "Har bir parolga qoʻshiladigan tasodifiy qiymat nima deb ataladi? (inglizcha)",
  "Parol uzunligi oshsa, uni terib topish qiyinlashadimi? (ha/yoʻq)",
  "Parollarni saqlash uchun ataylab sekin ishlaydigan algoritmlardan biri? (bcrypt, scrypt, argon2 yoki yescrypt)",
  "Parollarni ochiq matnda saqlash mumkinmi? (ha/yoʻq)",
  "Parol bilan birga ikkinchi omil talab qilish qisqacha qanday ataladi? (3 harf)",
};
static const char *A_HASHES[N_QUESTIONS][6] = {
  {"63479ad69a090b258277ec8fba6f99419a2ffb248981510657c944ccd1148e97", NULL},
  {"8693873cd8f8a2d9c7c596477180f851e525f4eaf55a4f637b445cb442a5e340", "8a798890fe93817163b10b5f7bd2ca4d25d84c52739a645a889c173eee7d9d3d", NULL},
  {"d8123d5b5a500ed872e3cbfa04d84186d6b1b6fedd279fc65fc32747c7d249d6", "03373a27fdef93697c1e2834b4a6dfcd82887262f5c66cb10cff0419c0d21b8f", "0ce753eaacf78542192b0639c61868a79e4221f7914c7b6c69fc0f639612d419", "0400c7995fa7e98bf2edeba4c50692e1aa5d386f1dbb7874ec897142d49ce088", "752130b27b0023d1296c0b2f3bb2c5518e1eaa41a4e788f931b4105d7a82e205", NULL},
  {"bc6217ea64dd30f0157752de7212c971b14502bd06bd913cb09b90205440fa5c", "95d242ce5aa15175568b58281a7a87694088ca233f5ffd76161b18caf7de171b", "af5beb46acec4b4c897745a7401eb187b7e681d43659c7699cc86fa349fba3f8", "9390298f3fb0c5b160498935d79cb139aef28e1c47358b4bbba61862b9c26e59", NULL},
  {"46897518ceceb41fe40300a8e4f77478cf8a64bb9166d6a26ded8aac21415918", "cb0356a0532e824bd17b1ad6f24af01a2d9bbdda8891918ab6b91d9835f7c3ec", NULL},
};
#define KEY_TEXT_HASHES "63479ad69a090b258277ec8fba6f99419a2ffb248981510657c944ccd1148e97|8693873cd8f8a2d9c7c596477180f851e525f4eaf55a4f637b445cb442a5e340|d8123d5b5a500ed872e3cbfa04d84186d6b1b6fedd279fc65fc32747c7d249d6|bc6217ea64dd30f0157752de7212c971b14502bd06bd913cb09b90205440fa5c|46897518ceceb41fe40300a8e4f77478cf8a64bb9166d6a26ded8aac21415918"
#define FLAG_XOR_HEX "1d7446248e11a923043ed54a34262ef40b4a3ee04eb3e2f6"
#define FLAG_LEN 24
#endif
