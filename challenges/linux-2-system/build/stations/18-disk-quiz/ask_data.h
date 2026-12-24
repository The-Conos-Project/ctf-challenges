#ifndef ASK_DATA_H
#define ASK_DATA_H
#define N_QUESTIONS 6
static const char *Q_TEXTS[N_QUESTIONS] = {
  "Operativ xotira va swap ni koʻrsatadigan buyruq?",
  "Fayl tizimlaridagi boʻsh joyni koʻrsatadigan buyruq?",
  "Papka egallagan joyni koʻrsatadigan buyruq?",
  "Hajmlarni K, M, G koʻrinishida chiqaradigan umumiy variant?",
  "Blok qurilmalarni daraxt koʻrinishida koʻrsatadigan buyruq?",
  "Ulangan fayl tizimini ajratadigan buyruq?",
};
static const char *A_HASHES[N_QUESTIONS][3] = {
  {"ad95d5fa651ba86d8923fe1238d24a4f1988a752acfe426ac72ac7c04471bc17", "a9c0c33219fc5d664669136f38c774a387d2ec25d5f36b499364c9de4d7c5695", NULL},
  {"32c220482c68413fbf8290e3b1e49b0a85901cfcd62ab0738760568a2a6e8a57", "798339512a506f29d1c0b37e9e8cbaec68357873a3b840c9b10379d6632cbae2", NULL},
  {"601b2c2473811afea7864a21e4b965a970afa4ce9eaf85dbdf01414bca66c12c", "7a95e7e1d44bd24d0893f1a06ae87b90ae4ff7473cb5f1656d9ce97a88f6584e", NULL},
  {"05dc0e47773fb3a7a4dc132574919f02b6242879820e347dc00a1962a96636b5", NULL},
  {"ade8891466c48206771f3cb0dfc42306b257e1e28b684141f4beb824832922f5", NULL},
  {"c13cf5db233206f7da2bb66fa36aa3ceaa3f029784a144830658049e43994c6b", NULL},
};
#define KEY_TEXT_HASHES "ad95d5fa651ba86d8923fe1238d24a4f1988a752acfe426ac72ac7c04471bc17|32c220482c68413fbf8290e3b1e49b0a85901cfcd62ab0738760568a2a6e8a57|601b2c2473811afea7864a21e4b965a970afa4ce9eaf85dbdf01414bca66c12c|05dc0e47773fb3a7a4dc132574919f02b6242879820e347dc00a1962a96636b5|ade8891466c48206771f3cb0dfc42306b257e1e28b684141f4beb824832922f5|c13cf5db233206f7da2bb66fa36aa3ceaa3f029784a144830658049e43994c6b"
#define FLAG_XOR_HEX "94869b3654fff8ada74b16567bab57ee95c944"
#define FLAG_LEN 19
#endif
