#ifndef ASK_DATA_H
#define ASK_DATA_H
#define N_QUESTIONS 6
static const char *Q_TEXTS[N_QUESTIONS] = {
  "Sizga xabar yubormoqchi boʻlgan odam qaysi kalitingiz bilan shifrlaydi?",
  "Raqamli imzo qaysi kalit bilan yaratiladi?",
  "Imzo qaysi kalit bilan tekshiriladi?",
  "SSH da serverga qaysi kalit nusxalanadi (authorized_keys)?",
  "HTTPS ning shifrlash protokoli qisqacha? (3 harf)",
  "RSA xavfsizligi katta sonni nimaga ajratish qiyinligiga asoslangan? (bitta soʻz)",
};
static const char *A_HASHES[N_QUESTIONS][6] = {
  {"24c2d3195e36c48e1b9791dd8a54e295716950995af3451eb997273e43772fb7", "efa1f375d76194fa51a3556a97e641e61685f914d446979da50a551a4333ffd7", NULL},
  {"e9ecc62f1bc169b160361e2f99e955989eaad74e75e96e00d6f39a0493097266", "715dc8493c36579a5b116995100f635e3572fdf8703e708ef1a08d943b36774e", NULL},
  {"24c2d3195e36c48e1b9791dd8a54e295716950995af3451eb997273e43772fb7", "efa1f375d76194fa51a3556a97e641e61685f914d446979da50a551a4333ffd7", NULL},
  {"24c2d3195e36c48e1b9791dd8a54e295716950995af3451eb997273e43772fb7", "efa1f375d76194fa51a3556a97e641e61685f914d446979da50a551a4333ffd7", NULL},
  {"b7e651cbb43ba0ca3498759c8c3596c3a11a199004cd9e5a198d50d4585ec8c5", NULL},
  {"14cf0fbca484cf6cae8e3c3e3f0eb8ab9fbaa3cf1f043fc41f9822046b073a25", "df35ed994e85f6f4d0dbb51a99263bc0f6ba5cee74a44837200c3127773a6176", "970e508163347b019015063cf74c944525def52b81d29650ec891bcdd167662f", "f2d2ab382c5b15b5f31e26a120e85b3fb005953e73456d7756211518f5a82f28", "c02a54e50e1cdd5c61a85e7e47f95650c9dcc55706e7b015648eab7f9d60e2b2", NULL},
};
#define KEY_TEXT_HASHES "24c2d3195e36c48e1b9791dd8a54e295716950995af3451eb997273e43772fb7|e9ecc62f1bc169b160361e2f99e955989eaad74e75e96e00d6f39a0493097266|24c2d3195e36c48e1b9791dd8a54e295716950995af3451eb997273e43772fb7|24c2d3195e36c48e1b9791dd8a54e295716950995af3451eb997273e43772fb7|b7e651cbb43ba0ca3498759c8c3596c3a11a199004cd9e5a198d50d4585ec8c5|14cf0fbca484cf6cae8e3c3e3f0eb8ab9fbaa3cf1f043fc41f9822046b073a25"
#define FLAG_XOR_HEX "a59a0a70f379b9ea1f63f32dfdedb6dd84a3fefb"
#define FLAG_LEN 20
#endif
