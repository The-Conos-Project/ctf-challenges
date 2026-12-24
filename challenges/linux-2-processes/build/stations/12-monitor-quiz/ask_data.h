#ifndef ASK_DATA_H
#define ASK_DATA_H
#define N_QUESTIONS 5
static const char *Q_TEXTS[N_QUESTIONS] = {
  "Faylning oxirgi 50 qatorini chiqaradigan tail variantlari? (masalan -x 5)",
  "Faylga yangi yozilayotgan qatorlarni kuzatish uchun tail varianti?",
  "watch da yangilanish oraligʻini (soniya) beradigan variant?",
  "watch da oʻzgargan joylarni ajratib koʻrsatadigan variant?",
  "watch ni toʻxtatadigan tugmalar?",
};
static const char *A_HASHES[N_QUESTIONS][4] = {
  {"887d1468332c2edaafe0ef51c9b5a8c4cb2357cb01a1ec66737ee9ce21483687", "91097d751d1a2e03bd5bba656885f4b7b86d9daac2ab031b4f4b1f025238f75e", "2fb999c7eb9fd71a9b6ef0ea40953481f9edaee5beff420936204bacbdc2040f", NULL},
  {"0e6503c1ece40e4ea7668463248ea2716eb37643f2c2c605f8bcee4d195a1705", NULL},
  {"5249f4fcc629efa0e6d6b2bf746b6c5de61611ce719ad61ac820fbe5c8cece66", NULL},
  {"50e09407a18bedd64baf0b99825a8178d7446731615b85452ea6b99573469dcc", NULL},
  {"f6a5e583c64475f36d6a66044307eb363385f68dcc8354b7440d4286ebdf0d80", "d99c80af3f4d7921e4457c2ceba3379075c92fad4516a03561c1140ee32867e8", "83cbf64df13435b36be2034216414791c0a6154c5202a41e8546061dfdb74043", NULL},
};
#define KEY_TEXT_HASHES "887d1468332c2edaafe0ef51c9b5a8c4cb2357cb01a1ec66737ee9ce21483687|0e6503c1ece40e4ea7668463248ea2716eb37643f2c2c605f8bcee4d195a1705|5249f4fcc629efa0e6d6b2bf746b6c5de61611ce719ad61ac820fbe5c8cece66|50e09407a18bedd64baf0b99825a8178d7446731615b85452ea6b99573469dcc|f6a5e583c64475f36d6a66044307eb363385f68dcc8354b7440d4286ebdf0d80"
#define FLAG_XOR_HEX "fdc03f3b8b5ba610c9e72f26ca726bddfab861e4e9c140"
#define FLAG_LEN 23
#endif
