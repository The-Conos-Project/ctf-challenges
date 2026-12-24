#ifndef ASK_DATA_H
#define ASK_DATA_H
#define N_QUESTIONS 6
static const char *Q_TEXTS[N_QUESTIONS] = {
  "Linux yadrosini 1991 yilda kim yozishni boshlagan? (ism va familiya)",
  "Linux yadrosi qaysi turdagi yadro: monolit yoki mikroyadro?",
  "Linux ilhom olgan, Andrew Tanenbaum yaratgan oʻquv tizimi qaysi?",
  "Bepul dasturlar toʻplamini yaratgan, Richard Stallman boshlagan loyiha?",
  "Yadro, dasturlar va paket menejeridan iborat tayyor Linux nima deb ataladi?",
  "Kali Linux qaysi distributiv asosida qurilgan?",
};
static const char *A_HASHES[N_QUESTIONS][4] = {
  {"3c0439097761abc0e8d0ef4548cc89288424a5c570e4f60380f8c291a44a1979", "6d017ac29ee0519d2bd2112720506ed8796692c2e4934f2cb7f16585fa0bb4c8", NULL},
  {"c3fdf5f29fac7ac5482ccbcc9317ef55af378660dc58199483c22ef084adf919", "2274aa4224c6a47a2ed71a3026df8130c8ea05f7d27df36835950b38326824b6", NULL},
  {"a585f0fe5d2e78955d7bdb82230c7f9e3ba776d95b4954f893434cae5fa6b9e5", NULL},
  {"ab137b027d5988d44880bdf94489a66c9e06d5861a04b54a72ab344ae7534024", NULL},
  {"af1ea7df0395a21877cbc473d2b0a7ea07084f7f12ff188099342541663dc8a4", "93354845030274cd4bf1686abd60ab28ec52e1a792fa6f7ccb9cbd0ddff53d12", "3069bc5a4993b81fc6b4c6eba8321b7cbfbf5b10c8e4e7f83d95b79bdd82b516", NULL},
  {"81d93757457f988523814ae0009837ae893f38d3fe123f2c37896f118b4c7804", NULL},
};
#define KEY_TEXT_HASHES "3c0439097761abc0e8d0ef4548cc89288424a5c570e4f60380f8c291a44a1979|c3fdf5f29fac7ac5482ccbcc9317ef55af378660dc58199483c22ef084adf919|a585f0fe5d2e78955d7bdb82230c7f9e3ba776d95b4954f893434cae5fa6b9e5|ab137b027d5988d44880bdf94489a66c9e06d5861a04b54a72ab344ae7534024|af1ea7df0395a21877cbc473d2b0a7ea07084f7f12ff188099342541663dc8a4|81d93757457f988523814ae0009837ae893f38d3fe123f2c37896f118b4c7804"
#define FLAG_XOR_HEX "4b24596072058f043c1dc99b6c92af91138259209576d5"
#define FLAG_LEN 23
#endif
