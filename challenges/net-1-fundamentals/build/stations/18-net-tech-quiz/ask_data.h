#ifndef ASK_DATA_H
#define ASK_DATA_H
#define N_QUESTIONS 6
static const char *Q_TEXTS[N_QUESTIONS] = {
  "IP manzilni MAC manzilga aylantiruvchi protokol?",
  "Linux da ARP jadvalini koʻrsatadigan zamonaviy buyruq?",
  "Koʻp ichki qurilmalarning bitta tashqi IP dan chiqishi nima deb ataladi? (3 harf)",
  "Ochiq tarmoq ustidan shifrlangan tunnel? (3 harf)",
  "Trafikni qoidalar asosida oʻtkazuvchi yoki toʻsuvchi tizim?",
  "Linux yadrosidagi paket filtrlash tizimi nomi?",
};
static const char *A_HASHES[N_QUESTIONS][5] = {
  {"cf835fc094349f22c2214fc8256cb895fcbcc01c77083c0f94114703d9e79a29", NULL},
  {"6e4840564c20bbbbaa405be5d9c8530e812e45ffff34bc0b206a340e72001c56", "ad5437877d97f8bbc8fb5357cac8883beb28615ce21a004fe7d57dd2daa3e79f", "ee35f0b62759f935a478333339effd44fe0d1ab043a4db37b288bcd5bcaf62fb", "863735a8b4f28a30369b9ca3601939a021dd8a78ae7396c9a4b007159dae00ff", NULL},
  {"d919a100ce6b45524d415d52d088d5817587c6dd8c3691b03b8063c44d043523", "68d753f055b1a15b39499fdbbe86d614f986d0e50e62817b38e86b20a0935f82", NULL},
  {"ebf20cefc9169e0b714703d63d480c3e63c64a8535a13acf5a62ea66c5f0ea8c", NULL},
  {"a3863c5d7ce546d24186581bcba0b0a157db9d318d9174d46d0db3f3f38cc1a6", "88e3039aa6e2fbcb7773ef6969fe86cb694ab62ad8caa7a5c999a1881c5c5eae", "a7c3cb772cc10d525f1040a047560c21e1c755f9ebe6d855af73253e0d2a363b", NULL},
  {"28b47a1b64cd56be143edb076b5dcc0dbcc84c3bbd03de6381f5af53be2c2ddc", NULL},
};
#define KEY_TEXT_HASHES "cf835fc094349f22c2214fc8256cb895fcbcc01c77083c0f94114703d9e79a29|6e4840564c20bbbbaa405be5d9c8530e812e45ffff34bc0b206a340e72001c56|d919a100ce6b45524d415d52d088d5817587c6dd8c3691b03b8063c44d043523|ebf20cefc9169e0b714703d63d480c3e63c64a8535a13acf5a62ea66c5f0ea8c|a3863c5d7ce546d24186581bcba0b0a157db9d318d9174d46d0db3f3f38cc1a6|28b47a1b64cd56be143edb076b5dcc0dbcc84c3bbd03de6381f5af53be2c2ddc"
#define FLAG_XOR_HEX "4197cd7db1f9110348404a0c927b2c1f418ffb9904f8"
#define FLAG_LEN 22
#endif
