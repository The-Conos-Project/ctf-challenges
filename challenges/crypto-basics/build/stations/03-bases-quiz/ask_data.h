#ifndef ASK_DATA_H
#define ASK_DATA_H
#define N_QUESTIONS 6
static const char *Q_TEXTS[N_QUESTIONS] = {
  "Ikkilik 111 oʻnlikda?",
  "Oʻnlik 255 hex da? (prefikssiz)",
  "Hex 0x41 oʻnlikda?",
  "Hex 0x41 qaysi ASCII belgi?",
  "Bitta hex raqam necha bitni ifodalaydi?",
  "Oʻnlik 10 ikkilikda?",
};
static const char *A_HASHES[N_QUESTIONS][2] = {
  {"7902699be42c8a8e46fbbb4501726517e86b22c56a189f7625a6da49081b2451", NULL},
  {"05a9bf223fedf80a9d0da5f73f5c191a665bf4a0a4a3e608f2f9e7d5ff23959c", NULL},
  {"108c995b953c8a35561103e2014cf828eb654a99e310f87fab94c2f4b7d2a04f", NULL},
  {"ca978112ca1bbdcafac231b39a23dc4da786eff8147c4e72b9807785afee48bb", NULL},
  {"4b227777d4dd1fc61c6f884f48641d02b4d121d3fd328cb08b5531fcacdabf8a", NULL},
  {"7a5df5ffa0dec2228d90b8d0a0f1b0767b748b0a41314c123075b8289e4e053f", NULL},
};
#define KEY_TEXT_HASHES "7902699be42c8a8e46fbbb4501726517e86b22c56a189f7625a6da49081b2451|05a9bf223fedf80a9d0da5f73f5c191a665bf4a0a4a3e608f2f9e7d5ff23959c|108c995b953c8a35561103e2014cf828eb654a99e310f87fab94c2f4b7d2a04f|ca978112ca1bbdcafac231b39a23dc4da786eff8147c4e72b9807785afee48bb|4b227777d4dd1fc61c6f884f48641d02b4d121d3fd328cb08b5531fcacdabf8a|7a5df5ffa0dec2228d90b8d0a0f1b0767b748b0a41314c123075b8289e4e053f"
#define FLAG_XOR_HEX "444b4e50d8b26c704c07acab6f40a9e472c322d25d"
#define FLAG_LEN 21
#endif
