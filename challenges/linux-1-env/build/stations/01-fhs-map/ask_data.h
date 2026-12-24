#ifndef ASK_DATA_H
#define ASK_DATA_H
#define N_QUESTIONS 8
static const char *Q_TEXTS[N_QUESTIONS] = {
  "Tizim sozlama fayllari qayerda?",
  "Jurnal (log) fayllari qayerda?",
  "Qurilma fayllari (disklar, terminallar) qayerda?",
  "Qayta yuklashda tozalanadigan vaqtinchalik fayllar qayerda?",
  "root foydalanuvchisining uy katalogi?",
  "Yadro va yuklovchi fayllari qayerda?",
  "Qoʻshimcha (uchinchi tomon) dasturlar qayerga oʻrnatiladi?",
  "Jarayonlar va yadro haqidagi virtual fayl tizimi qaysi?",
};
static const char *A_HASHES[N_QUESTIONS][3] = {
  {"2824684de3d1a19390ca88cf826e77c6f750657e552edb83d466666c37521a08", "fec71f178c46e88b96359ff8ea486550482c2b7cd0e4eab124be477df8a9c477", NULL},
  {"9a6a409e26d4fd90b43d526e1d61dcfbc287a72f952784d9d26331d6aaf25624", "7da17b0db8d66ab2e10fdbe982c44f6e461746587d2cb69b2b535ca5f0474fbe", NULL},
  {"938b99e3330802a9290b64452b1b303a7efa94dd8f5fc86b6c941cf0644ce220", "e020c3e0593c1f9e4c0f55cfbcaef1c6ab2595319fab6e11ed301f96186e9d95", NULL},
  {"e9671acd244849c57167c658fa2f969752048f7ab184a3dcf5c46cb4d56ae124", "ac351c7174c8f47a9a9056bd96bcd71cfb980c906daee74ab9bce8308c68b811", NULL},
  {"94a6b447580330f9f2b609422537b04239ff3a39df9137e32efd559f1a2935cb", "0fe68e7a8a473efa10af8865b39e422ad3aaddba763b8a742bdaafd8305e11e2", NULL},
  {"347a1e2537cc7aea90a4938443f967a544ea0e3f60fdc4cb45c3347a3df94bc9", "7fae39e8a9c823483ae6e5240e5073085a751c92ebc7d5e8b388a7e5e61c37d3", NULL},
  {"cbcdfaeb37659981a3e96b9ec2000c67c9fa42b452cb26c41db886fca95f6ed0", "e28ada10e246c3aa4a12b64308d8129ff79b5ba92a12349af0255de07d44470f", NULL},
  {"71ad1dfa1de556decbd6d7314196552e349d66067b49ab6bf8d4865faa663441", "9d69c4b8ab582c9d38d6afabf34fef9dfa3e0e41cd717aecb748c541dfe43508", NULL},
};
#define KEY_TEXT_HASHES "2824684de3d1a19390ca88cf826e77c6f750657e552edb83d466666c37521a08|9a6a409e26d4fd90b43d526e1d61dcfbc287a72f952784d9d26331d6aaf25624|938b99e3330802a9290b64452b1b303a7efa94dd8f5fc86b6c941cf0644ce220|e9671acd244849c57167c658fa2f969752048f7ab184a3dcf5c46cb4d56ae124|94a6b447580330f9f2b609422537b04239ff3a39df9137e32efd559f1a2935cb|347a1e2537cc7aea90a4938443f967a544ea0e3f60fdc4cb45c3347a3df94bc9|cbcdfaeb37659981a3e96b9ec2000c67c9fa42b452cb26c41db886fca95f6ed0|71ad1dfa1de556decbd6d7314196552e349d66067b49ab6bf8d4865faa663441"
#define FLAG_XOR_HEX "7f384babba9d4a2cee49f488e5279dd767"
#define FLAG_LEN 17
#endif
