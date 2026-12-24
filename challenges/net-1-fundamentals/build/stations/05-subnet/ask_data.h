#ifndef ASK_DATA_H
#define ASK_DATA_H
#define N_QUESTIONS 7
static const char *Q_TEXTS[N_QUESTIONS] = {
  "/24 tarmoqda nechta foydalaniladigan host manzili bor?",
  "/26 niqobi (mask) nuqtali koʻrinishda?",
  "192.168.10.77/26 qaysi tarmoqqa tegishli? (tarmoq manzili)",
  "192.168.10.77/26 ning broadcast manzili?",
  "/20 niqobi nuqtali koʻrinishda?",
  "10.0.0.0/8 qaysi turdagi manzil: public yoki private?",
  "127.0.0.1 qanday manzil? (inglizcha, bitta soʻz)",
};
static const char *A_HASHES[N_QUESTIONS][3] = {
  {"9512d95d00d61bdec03d2b99d6ecc455ee5644ae52d10e7c4a61c93062dc97a3", NULL},
  {"f3c22089b2e23c1988928262662f57bf0cb499d1508130a311e6c1641694c877", NULL},
  {"fb03d07f4cb235c3d73c74a0e22cbd62592fe39712bf563a9b9192f9df5db52b", NULL},
  {"4ea2b4bb795686529c5e64a216e8b6b18bbd7fc03adefbe2170b69a3292b605c", NULL},
  {"28fce27b7b7fd2b1956b0461fe0660bafb42944beb840a3f43746a761bbfe494", NULL},
  {"715dc8493c36579a5b116995100f635e3572fdf8703e708ef1a08d943b36774e", "df2cb591117c6489dbd64dc48b6b968fd4b2fb0791cac0b748cbb2c3f5a984b2", NULL},
  {"64edaa3fb9310e98cdb183cddbf156d9964a05c017fa7f8ee3c262909fa36759", NULL},
};
#define KEY_TEXT_HASHES "9512d95d00d61bdec03d2b99d6ecc455ee5644ae52d10e7c4a61c93062dc97a3|f3c22089b2e23c1988928262662f57bf0cb499d1508130a311e6c1641694c877|fb03d07f4cb235c3d73c74a0e22cbd62592fe39712bf563a9b9192f9df5db52b|4ea2b4bb795686529c5e64a216e8b6b18bbd7fc03adefbe2170b69a3292b605c|28fce27b7b7fd2b1956b0461fe0660bafb42944beb840a3f43746a761bbfe494|715dc8493c36579a5b116995100f635e3572fdf8703e708ef1a08d943b36774e|64edaa3fb9310e98cdb183cddbf156d9964a05c017fa7f8ee3c262909fa36759"
#define FLAG_XOR_HEX "6b349893afefee944eb6524bb9179f"
#define FLAG_LEN 15
#endif
