#ifndef ASK_DATA_H
#define ASK_DATA_H
#define N_QUESTIONS 6
static const char *Q_TEXTS[N_QUESTIONS] = {
  "Interfeyslar va IP manzillarni koʻrsatadigan zamonaviy buyruq? (ikki soʻz)",
  "Eskirgan, lekin hali uchraydigan muqobil buyruq?",
  "Loopback interfeysining IPv4 manzili?",
  "ip addr chiqishida IPv4 manzil qaysi kalit soʻzdan keyin keladi?",
  "ip addr chiqishida MAC manzil qaysi kalit soʻzdan keyin keladi?",
  "Kompyuter nomini koʻrsatadigan buyruq?",
};
static const char *A_HASHES[N_QUESTIONS][4] = {
  {"90e7eddf7387adf5416be27f7f2c73c717013f076c600a13c6c44cb514586547", "89d92eb1ab3667e75bb9701260ce9d43c7c5ab4e0d34a928bc60d8ee249139bc", "fed33514dbe387dd5f2b71456c9251c351af81072fb663d14b375518f88cdc52", NULL},
  {"1d6f385dd0e7ccc3ada3e24e973fd850470dbb222547ea0c1cb7c9f6d9e1dc5e", NULL},
  {"12ca17b49af2289436f303e0166030a21e525d266e209267433801a8fd4071a0", NULL},
  {"458c67d36ab7de26d9db5b0cf9d613e64bc4d3fd480a28a845160e40e8f8202b", NULL},
  {"b394e643b9b1069b85ddb9b0240fe7fed49744a14f857e042040175c8cb176e9", NULL},
  {"7063dece7cccf374d9fa1ee30ff23300fa42477e064e69be7bb6d01c0cfff682", NULL},
};
#define KEY_TEXT_HASHES "90e7eddf7387adf5416be27f7f2c73c717013f076c600a13c6c44cb514586547|1d6f385dd0e7ccc3ada3e24e973fd850470dbb222547ea0c1cb7c9f6d9e1dc5e|12ca17b49af2289436f303e0166030a21e525d266e209267433801a8fd4071a0|458c67d36ab7de26d9db5b0cf9d613e64bc4d3fd480a28a845160e40e8f8202b|b394e643b9b1069b85ddb9b0240fe7fed49744a14f857e042040175c8cb176e9|7063dece7cccf374d9fa1ee30ff23300fa42477e064e69be7bb6d01c0cfff682"
#define FLAG_XOR_HEX "73ca85622f7c92c021215e7a2322ec8e"
#define FLAG_LEN 16
#endif
