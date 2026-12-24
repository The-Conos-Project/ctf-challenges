#ifndef ASK_DATA_H
#define ASK_DATA_H
#define N_QUESTIONS 6
static const char *Q_TEXTS[N_QUESTIONS] = {
  "SSH kirishlari va sudo yoziladigan jurnal fayli?",
  "Umumiy tizim xabarlari jurnali?",
  "Yadro halqa buferini chiqaradigan buyruq?",
  "systemd jurnalini oʻqiydigan buyruq?",
  "journalctl da bitta xizmat jurnalini koʻrsatadigan variant?",
  "Jurnallarni aylantiradigan (rotatsiya) va siqadigan vosita?",
};
static const char *A_HASHES[N_QUESTIONS][3] = {
  {"0d1af57f863ec17d744cbcc9efb1a12eb58daceea0bcd978c0cb0f8b01755122", "530fce1edf3480d6f9f3a3a4fb6422c9792ed31a8e8146dd68da07bc0a1c56de", NULL},
  {"6170ec3837f15d64f5b63dfca1db13ace08066bbfd0cceeea8cae352cb4ad4e6", "4d75f832ea2693e75fef081110af0c23a91d4d166a1ce1f63aa3d3d69cef9882", NULL},
  {"b6dd860e77b3d15bf27dec6309794b2e80556808318040e4a84b7de0b4d6be89", NULL},
  {"394b7b1486f6bbce37a26c928cee8ceab84df2db9aa7dd538195e4e51494f3bb", NULL},
  {"99f14531f2599afdb9ace38c18c10740fd29ca1bdcdb7d0460fd799001d567bd", NULL},
  {"af885944defd2cb4f39f06148b8431de9425d2759d79b75ca78cc5d831d9fea2", NULL},
};
#define KEY_TEXT_HASHES "0d1af57f863ec17d744cbcc9efb1a12eb58daceea0bcd978c0cb0f8b01755122|6170ec3837f15d64f5b63dfca1db13ace08066bbfd0cceeea8cae352cb4ad4e6|b6dd860e77b3d15bf27dec6309794b2e80556808318040e4a84b7de0b4d6be89|394b7b1486f6bbce37a26c928cee8ceab84df2db9aa7dd538195e4e51494f3bb|99f14531f2599afdb9ace38c18c10740fd29ca1bdcdb7d0460fd799001d567bd|af885944defd2cb4f39f06148b8431de9425d2759d79b75ca78cc5d831d9fea2"
#define FLAG_XOR_HEX "ce15086ef084ce7ccd9f7e6af3a0a30836a857"
#define FLAG_LEN 19
#endif
