#ifndef ASK_DATA_H
#define ASK_DATA_H
#define N_QUESTIONS 7
static const char *Q_TEXTS[N_QUESTIONS] = {
  "Port ulanishlarni kutib turgan holat?",
  "Ulanish faol, maʼlumot almashilmoqda?",
  "Ulanish yopilgandan keyin biroz kutib turadigan holat?",
  "SYN yuborildi, javob kutilmoqda (mijoz tomoni)?",
  "ss da faqat TCP ni koʻrsatadigan variant?",
  "ss da faqat tinglovchi soketlarni koʻrsatadigan variant?",
  "ss da jarayon nomini ham koʻrsatadigan variant?",
};
static const char *A_HASHES[N_QUESTIONS][4] = {
  {"6f8860eb5103a16b917146f9cbf21aa00fe7d2291b1aad7f4fe83a6db71688cf", NULL},
  {"90221e9a0f042282ead93d7b309afac460d82d0377d12ebeed2ff9b913ab700e", "da4d47a1f0f82c5c3c75120cd47c3b331929a7f8d846278b7d5f9fa38d453af9", NULL},
  {"6f42e1bca8e3cc5cd8b7b43c067c693e6114ab196f24843991f5444cc9cb6b65", "6b334740f7bda963103e7623bdd138ca18b7be524c5c51da51fb70355115904d", "2605aa34c0ac20681881d17f3efcec314c8aadd47eda4ce83a91568f891bcfea", NULL},
  {"0c4dff006ef63325fe6101f4647d15f07027b99fa001ee6d32af0e0aed4b027a", "c95b7e48fd944103fc063809f920988e0f673c5b5cce5ab62392a5b95860ba79", "ad05a25d6350c40079652d0af08ec931b4ad428b84bac9456eb9e15add551fa5", NULL},
  {"7cd2e81795b97f4d593d0150f2882d884095719e4f612093a853d72747ebdba0", NULL},
  {"8d29a0f35918ca625667b2858e1c366e227ecbb424c5b30d008a1b2ec709e6d2", NULL},
  {"567479c447e472328522a1d759aabb9b579e4522a6da547c983d29e94c1604c2", NULL},
};
#define KEY_TEXT_HASHES "6f8860eb5103a16b917146f9cbf21aa00fe7d2291b1aad7f4fe83a6db71688cf|90221e9a0f042282ead93d7b309afac460d82d0377d12ebeed2ff9b913ab700e|6f42e1bca8e3cc5cd8b7b43c067c693e6114ab196f24843991f5444cc9cb6b65|0c4dff006ef63325fe6101f4647d15f07027b99fa001ee6d32af0e0aed4b027a|7cd2e81795b97f4d593d0150f2882d884095719e4f612093a853d72747ebdba0|8d29a0f35918ca625667b2858e1c366e227ecbb424c5b30d008a1b2ec709e6d2|567479c447e472328522a1d759aabb9b579e4522a6da547c983d29e94c1604c2"
#define FLAG_XOR_HEX "d49f5604accbde76c45b9a83482482755993"
#define FLAG_LEN 18
#endif
