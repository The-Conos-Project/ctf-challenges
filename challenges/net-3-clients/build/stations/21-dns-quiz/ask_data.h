#ifndef ASK_DATA_H
#define ASK_DATA_H
#define N_QUESTIONS 7
static const char *Q_TEXTS[N_QUESTIONS] = {
  "IPv4 manzilni beradigan yozuv turi?",
  "IPv6 manzilni beradigan yozuv turi?",
  "Pochta serverini koʻrsatadigan yozuv?",
  "Domen uchun nom serverlarni koʻrsatadigan yozuv?",
  "IP dan nomga (teskari) yozuv?",
  "dig da qisqa javob variant? (+...)",
  "DNS asosan qaysi transport protokolidan foydalanadi?",
};
static const char *A_HASHES[N_QUESTIONS][2] = {
  {"ca978112ca1bbdcafac231b39a23dc4da786eff8147c4e72b9807785afee48bb", NULL},
  {"61be55a8e2f6b4e172338bddf184d6dbee29c98853e0a0485ecee7f27b9af0b4", NULL},
  {"d7f890c4f72a3d49b69870b2dc2850c698e7b841eb2dd7cd21e4de551a29f4c4", NULL},
  {"7bfba6e0021f1fd1183dfefe60216f13140365788780f2a26fd8fc1f08b2aa2c", NULL},
  {"83dbef1f3d2293d865bb05f5ca0839e309e5caf4b98daac8e383d6bb3f8f424b", NULL},
  {"ab14bd72075d5c8a0a706d02acfa649a625b38eeb7599e4cfc1923644105553e", NULL},
  {"571e437548ffbac2cccfa26d7026aa7bd84186d79ca5ab7a5924d9026359b9e0", NULL},
};
#define KEY_TEXT_HASHES "ca978112ca1bbdcafac231b39a23dc4da786eff8147c4e72b9807785afee48bb|61be55a8e2f6b4e172338bddf184d6dbee29c98853e0a0485ecee7f27b9af0b4|d7f890c4f72a3d49b69870b2dc2850c698e7b841eb2dd7cd21e4de551a29f4c4|7bfba6e0021f1fd1183dfefe60216f13140365788780f2a26fd8fc1f08b2aa2c|83dbef1f3d2293d865bb05f5ca0839e309e5caf4b98daac8e383d6bb3f8f424b|ab14bd72075d5c8a0a706d02acfa649a625b38eeb7599e4cfc1923644105553e|571e437548ffbac2cccfa26d7026aa7bd84186d79ca5ab7a5924d9026359b9e0"
#define FLAG_XOR_HEX "0745634f1299bf7938a45d6f12855e7e34"
#define FLAG_LEN 17
#endif
