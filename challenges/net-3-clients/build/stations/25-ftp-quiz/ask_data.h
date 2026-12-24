#ifndef ASK_DATA_H
#define ASK_DATA_H
#define N_QUESTIONS 6
static const char *Q_TEXTS[N_QUESTIONS] = {
  "Serverdan fayl yuklab olish buyrugʻi?",
  "Serverga fayl yuklash buyrugʻi?",
  "Mijoz maʼlumot portini serverga ochadigan rejim? (faol/passiv)",
  "Rasm va arxivlarni buzmasdan uzatish uchun qaysi rejim? (ascii/binary)",
  "FTP parolni shifrlaydimi? (ha/yoʻq)",
  "FTP ning xavfsiz muqobili SSH ustida? (4 harf)",
};
static const char *A_HASHES[N_QUESTIONS][5] = {
  {"2998b3232d29e8dc5a78d97a32ce83f556f3ed31b057077503df05641dd79158", NULL},
  {"373cb2c6d4fe2778441d4f0266505b699fa518d002e5793b87f9b48836de3f62", NULL},
  {"db0f4ffcdd81c37b17a00c5529d500428df8d6431fade02c0838215b9abcf32f", "a7f1d7bc2124decc0ebf54768f7eba0d097f04e0961ded92c4b13caf6211228d", NULL},
  {"9a3a45d01531a20e89ac6ae10b0b0beb0492acd7216a368aa062d1a5fecaf9cd", "42f816b178efea72840512a833aca60c792c4e516a0c24cd97e2be7b07fda7b4", NULL},
  {"bc6217ea64dd30f0157752de7212c971b14502bd06bd913cb09b90205440fa5c", "95d242ce5aa15175568b58281a7a87694088ca233f5ffd76161b18caf7de171b", "af5beb46acec4b4c897745a7401eb187b7e681d43659c7699cc86fa349fba3f8", "9390298f3fb0c5b160498935d79cb139aef28e1c47358b4bbba61862b9c26e59", NULL},
  {"224ab2a03cfa58059b7be114fb62e741ad45d0722cc493728e4d3871a2ec23d4", NULL},
};
#define KEY_TEXT_HASHES "2998b3232d29e8dc5a78d97a32ce83f556f3ed31b057077503df05641dd79158|373cb2c6d4fe2778441d4f0266505b699fa518d002e5793b87f9b48836de3f62|db0f4ffcdd81c37b17a00c5529d500428df8d6431fade02c0838215b9abcf32f|9a3a45d01531a20e89ac6ae10b0b0beb0492acd7216a368aa062d1a5fecaf9cd|bc6217ea64dd30f0157752de7212c971b14502bd06bd913cb09b90205440fa5c|224ab2a03cfa58059b7be114fb62e741ad45d0722cc493728e4d3871a2ec23d4"
#define FLAG_XOR_HEX "c297b58c16d4e734925b80d5b53a8aaf86"
#define FLAG_LEN 17
#endif
