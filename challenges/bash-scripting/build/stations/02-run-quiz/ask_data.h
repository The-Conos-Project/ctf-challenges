#ifndef ASK_DATA_H
#define ASK_DATA_H
#define N_QUESTIONS 5
static const char *Q_TEXTS[N_QUESTIONS] = {
  "Skriptning birinchi qatoridagi #!/bin/bash nima deb ataladi? (inglizcha)",
  "./script.sh ishlashi uchun faylga qaysi ruxsat kerak? (bitta harf)",
  "Bajarish ruxsatisiz ham skriptni qaysi buyruq orqali ishga tushirish mumkin?",
  "Skriptni joriy qobiqning oʻzida bajaradigan buyruq?",
  "Bash da izoh qaysi belgi bilan boshlanadi?",
};
static const char *A_HASHES[N_QUESTIONS][4] = {
  {"c8c91095817f0cf3a7bd74e5a0104431cde285d893acbfc3b3d73396ea8844be", "4aae79fb9614927209013854a131cb124ad8b9839757128bef05883965bb99f2", NULL},
  {"2d711642b726b04401627ca9fbac32f5c8530fb1903cc4db02258717921a4881", NULL},
  {"37d2b12d5d9abc2a364ef9448767ee03938e383c0284193477dc7618f4b7c6c2", "76061167871a15c717061fde1ddc169ccf7f9d236d0368bcc6f57d3329036946", "89c4ec9f6b3f1086b158d8ef03dfe8155e6f79d9e66434b8f9b3432fe8720e50", NULL},
  {"41cf6794ba4200b839c53531555f0f3998df4cbb01a4d5cb0b94e3ca5e23947d", "cdb4ee2aea69cc6a83331bbe96dc2caa9a299d21329efb0336fc02a82e1839a8", NULL},
  {"334359b90efed75da5f0ada1d5e6b256f4a6bd0aee7eb39c0f90182a021ffc8b", NULL},
};
#define KEY_TEXT_HASHES "c8c91095817f0cf3a7bd74e5a0104431cde285d893acbfc3b3d73396ea8844be|2d711642b726b04401627ca9fbac32f5c8530fb1903cc4db02258717921a4881|37d2b12d5d9abc2a364ef9448767ee03938e383c0284193477dc7618f4b7c6c2|41cf6794ba4200b839c53531555f0f3998df4cbb01a4d5cb0b94e3ca5e23947d|334359b90efed75da5f0ada1d5e6b256f4a6bd0aee7eb39c0f90182a021ffc8b"
#define FLAG_XOR_HEX "e61937bac23b61c5d87f744418ec88046f"
#define FLAG_LEN 17
#endif
