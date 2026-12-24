#ifndef ASK_DATA_H
#define ASK_DATA_H
#define N_QUESTIONS 6
static const char *Q_TEXTS[N_QUESTIONS] = {
  "Joriy papkani 8000-portda HTTP orqali tarqatadigan Python buyrugʻi? (python3 -m ...)",
  "TFTP qaysi transport protokoli ustida ishlaydi?",
  "TFTP standart porti?",
  "SSH ustida shifrlangan nusxalash buyrugʻi?",
  "Fayl buzilmay yetganini qaysi vosita bilan tekshirasiz? (masalan, sha256 uchun)",
  "HTTP, FTP va TFTP maʼlumotni shifrlaydimi? (ha/yoʻq)",
};
static const char *A_HASHES[N_QUESTIONS][5] = {
  {"239dd95d0c2524ba35061dba3a248b0cc85e05a3a825a3c6064a712dccf23723", "404b7172ad63391aee1fbe761491cfb1c8de8004a7b05cc00ad629bf781f7075", NULL},
  {"571e437548ffbac2cccfa26d7026aa7bd84186d79ca5ab7a5924d9026359b9e0", NULL},
  {"c75cb66ae28d8ebc6eded002c28a8ba0d06d3a78c6b5cbf9b2ade051f0775ac4", NULL},
  {"a4a6172074384f943a78b96c7018ed9776cc3ab005ea58b20111288b8b72fe62", NULL},
  {"0feef98ed807f72fe287f71ed82369c76d1d81825b8c0131dc21c41260b82d8d", NULL},
  {"bc6217ea64dd30f0157752de7212c971b14502bd06bd913cb09b90205440fa5c", "95d242ce5aa15175568b58281a7a87694088ca233f5ffd76161b18caf7de171b", "af5beb46acec4b4c897745a7401eb187b7e681d43659c7699cc86fa349fba3f8", "9390298f3fb0c5b160498935d79cb139aef28e1c47358b4bbba61862b9c26e59", NULL},
};
#define KEY_TEXT_HASHES "239dd95d0c2524ba35061dba3a248b0cc85e05a3a825a3c6064a712dccf23723|571e437548ffbac2cccfa26d7026aa7bd84186d79ca5ab7a5924d9026359b9e0|c75cb66ae28d8ebc6eded002c28a8ba0d06d3a78c6b5cbf9b2ade051f0775ac4|a4a6172074384f943a78b96c7018ed9776cc3ab005ea58b20111288b8b72fe62|0feef98ed807f72fe287f71ed82369c76d1d81825b8c0131dc21c41260b82d8d|bc6217ea64dd30f0157752de7212c971b14502bd06bd913cb09b90205440fa5c"
#define FLAG_XOR_HEX "148c1e94c4926bda8bfe5f32ee7c78bb1e8601c3c990"
#define FLAG_LEN 22
#endif
