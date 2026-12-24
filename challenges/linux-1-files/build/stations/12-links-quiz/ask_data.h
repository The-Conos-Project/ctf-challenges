#ifndef ASK_DATA_H
#define ASK_DATA_H
#define N_QUESTIONS 6
static const char *Q_TEXTS[N_QUESTIONS] = {
  "Asl fayl oʻchirilsa, qaysi havola ishlamay qoladi: yumshoq yoki qattiq?",
  "Boshqa fayl tizimidagi (diskdagi) faylga qaysi havola yaratish mumkin?",
  "Papkaga qattiq havola yaratish mumkinmi? (ha/yoʻq)",
  "Qattiq havola asl fayl bilan bir xil nimani boʻlishadi? (bitta soʻz)",
  "Simvolik havola yaratish buyrugʻi (variant bilan)?",
  "Havola qayerga ishora qilishini chiqaradigan buyruq?",
};
static const char *A_HASHES[N_QUESTIONS][5] = {
  {"9371287ebad5cafc02c06778f05f9bfa979a2644faca10f8d48f105810c0cf84", "f5f445528f4a0134354c891fbd95fd0734d25cb2c9206c4684545ae49b14d29b", "cc52c0d6367fb9edaa99d90776d0b4d9a052e81f1cebe495b85480344e53f455", NULL},
  {"9371287ebad5cafc02c06778f05f9bfa979a2644faca10f8d48f105810c0cf84", "f5f445528f4a0134354c891fbd95fd0734d25cb2c9206c4684545ae49b14d29b", "cc52c0d6367fb9edaa99d90776d0b4d9a052e81f1cebe495b85480344e53f455", NULL},
  {"bc6217ea64dd30f0157752de7212c971b14502bd06bd913cb09b90205440fa5c", "95d242ce5aa15175568b58281a7a87694088ca233f5ffd76161b18caf7de171b", "af5beb46acec4b4c897745a7401eb187b7e681d43659c7699cc86fa349fba3f8", "9390298f3fb0c5b160498935d79cb139aef28e1c47358b4bbba61862b9c26e59", NULL},
  {"b3d863c184dafa0ee37ad5749586b3c75f64019f1af98e57551e6b7d3b8573e2", NULL},
  {"660ea4d709cf6a4f8bd150f1c89c754d23aa0b1ea2c53e537141a466b092c2a5", NULL},
  {"402eb7527034e79d44d37768a361ce7ed80d0122730099a50c83491f6df83f08", "e56cfd3415b27910695eef8073ca5c3b49717075ee4a9f6548419ea215bb48af", NULL},
};
#define KEY_TEXT_HASHES "9371287ebad5cafc02c06778f05f9bfa979a2644faca10f8d48f105810c0cf84|9371287ebad5cafc02c06778f05f9bfa979a2644faca10f8d48f105810c0cf84|bc6217ea64dd30f0157752de7212c971b14502bd06bd913cb09b90205440fa5c|b3d863c184dafa0ee37ad5749586b3c75f64019f1af98e57551e6b7d3b8573e2|660ea4d709cf6a4f8bd150f1c89c754d23aa0b1ea2c53e537141a466b092c2a5|402eb7527034e79d44d37768a361ce7ed80d0122730099a50c83491f6df83f08"
#define FLAG_XOR_HEX "07027bf753b61a82f85550df0854fb24ba58f59bbda1"
#define FLAG_LEN 22
#endif
