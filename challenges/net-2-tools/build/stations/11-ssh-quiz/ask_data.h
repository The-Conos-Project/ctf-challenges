#ifndef ASK_DATA_H
#define ASK_DATA_H
#define N_QUESTIONS 7
static const char *Q_TEXTS[N_QUESTIONS] = {
  "SSH server sozlama fayli? (toʻliq yoʻl)",
  "Serverga kirishga ruxsat berilgan ochiq kalitlar fayli? (~/.ssh/...)",
  "Tanish serverlar xost kalitlari saqlanadigan fayl? (~/.ssh/...)",
  "ssh da boshqa portni beradigan variant?",
  "ssh da yopiq kalit faylini beradigan variant?",
  "scp da papkani nusxalash varianti?",
  "scp da port qaysi variant bilan beriladi? (ssh dan farqli)",
};
static const char *A_HASHES[N_QUESTIONS][3] = {
  {"83ca950c7adaf0f96800e5a6b2157f72b14a68a476292fcca2c8fd3d7284be96", NULL},
  {"2840f169a04216b746cebbd2091601b252e7fcb8126de59b6097c9c843f177d7", "9397b3ce0fabc3e4f7fa9c9fbe5ec51083182a56b0b720182a4b2f4a130588dd", NULL},
  {"8c543ac0aee4a83d1606613f8f1763aa6a78412918355c3df5d297adf29a814e", "e9b3d7fd9fd198e08dda3c8a992c7f477bd4ea89c8b20375ab145db7d772de09", NULL},
  {"567479c447e472328522a1d759aabb9b579e4522a6da547c983d29e94c1604c2", NULL},
  {"444c8974fcf3d4d990db382d0a6ed1d69ffc4caa10da28afd7ab561fd7f27ced", NULL},
  {"1e1caaf8cf28cb0243175a8dd26a3fc0d8f2c5527c661586bb816e57b9919be2", NULL},
  {"567479c447e472328522a1d759aabb9b579e4522a6da547c983d29e94c1604c2", "567479c447e472328522a1d759aabb9b579e4522a6da547c983d29e94c1604c2", NULL},
};
#define KEY_TEXT_HASHES "83ca950c7adaf0f96800e5a6b2157f72b14a68a476292fcca2c8fd3d7284be96|2840f169a04216b746cebbd2091601b252e7fcb8126de59b6097c9c843f177d7|8c543ac0aee4a83d1606613f8f1763aa6a78412918355c3df5d297adf29a814e|567479c447e472328522a1d759aabb9b579e4522a6da547c983d29e94c1604c2|444c8974fcf3d4d990db382d0a6ed1d69ffc4caa10da28afd7ab561fd7f27ced|1e1caaf8cf28cb0243175a8dd26a3fc0d8f2c5527c661586bb816e57b9919be2|567479c447e472328522a1d759aabb9b579e4522a6da547c983d29e94c1604c2"
#define FLAG_XOR_HEX "3c22ab6de2c84657b32fe68843b468f04e"
#define FLAG_LEN 17
#endif
