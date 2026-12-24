#ifndef ASK_DATA_H
#define ASK_DATA_H
#define N_QUESTIONS 7
static const char *Q_TEXTS[N_QUESTIONS] = {
  "OSI da nechta qatlam bor?",
  "1-qatlam nomi?",
  "MAC manzillar qaysi qatlamda ishlaydi? (raqam)",
  "IP manzillar va marshrutlash qaysi qatlamda? (raqam)",
  "TCP va UDP qaysi qatlamda? (raqam)",
  "HTTP, DNS, FTP qaysi qatlamda? (raqam)",
  "Har bir qatlam maʼlumotga oʻz sarlavhasini qoʻshishi nima deb ataladi? (inglizcha)",
};
static const char *A_HASHES[N_QUESTIONS][3] = {
  {"7902699be42c8a8e46fbbb4501726517e86b22c56a189f7625a6da49081b2451", NULL},
  {"4b60d190e95e576933967e0a1bb4255ebdf98bd6a990e631b23a91902d6a11a0", "a07224411d0f2c3e9cb9378d92eb99b8c20bb2ead1018a41e9a5271416a2707d", NULL},
  {"d4735e3a265e16eee03f59718b9b5d03019c07d8b6c51f90da3a666eec13ab35", NULL},
  {"4e07408562bedb8b60ce05c1decfe3ad16b72230967de01f640b7e4729b49fce", NULL},
  {"4b227777d4dd1fc61c6f884f48641d02b4d121d3fd328cb08b5531fcacdabf8a", NULL},
  {"7902699be42c8a8e46fbbb4501726517e86b22c56a189f7625a6da49081b2451", NULL},
  {"e2054a3ef7f5f7a4595ea4b826d67f69c22b03121c65a173f1084caab7c12fb6", "d80a30078335cd4ce094ad4213e4c8621ad9d96d4b4447ce7576507b16241cc7", NULL},
};
#define KEY_TEXT_HASHES "7902699be42c8a8e46fbbb4501726517e86b22c56a189f7625a6da49081b2451|4b60d190e95e576933967e0a1bb4255ebdf98bd6a990e631b23a91902d6a11a0|d4735e3a265e16eee03f59718b9b5d03019c07d8b6c51f90da3a666eec13ab35|4e07408562bedb8b60ce05c1decfe3ad16b72230967de01f640b7e4729b49fce|4b227777d4dd1fc61c6f884f48641d02b4d121d3fd328cb08b5531fcacdabf8a|7902699be42c8a8e46fbbb4501726517e86b22c56a189f7625a6da49081b2451|e2054a3ef7f5f7a4595ea4b826d67f69c22b03121c65a173f1084caab7c12fb6"
#define FLAG_XOR_HEX "e10c69cb95e0f5c443b5829f"
#define FLAG_LEN 12
#endif
