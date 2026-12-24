#ifndef ASK_DATA_H
#define ASK_DATA_H
#define N_QUESTIONS 6
static const char *Q_TEXTS[N_QUESTIONS] = {
  "setuid ning sakkizlik qiymati? (bitta raqam)",
  "setgid ning sakkizlik qiymati?",
  "sticky bit ning sakkizlik qiymati?",
  "ls -l da /tmp ruxsatlarining oxirgi belgisi qaysi harf?",
  "rwSr--r-- dagi katta S nimani bildiradi: setuid bor, lekin egada ... yoʻq (bitta harf)",
  "Oddiy foydalanuvchi oʻz parolini /etc/shadow ga yoza olishi uchun setuid qoʻyilgan dastur?",
};
static const char *A_HASHES[N_QUESTIONS][3] = {
  {"4b227777d4dd1fc61c6f884f48641d02b4d121d3fd328cb08b5531fcacdabf8a", NULL},
  {"d4735e3a265e16eee03f59718b9b5d03019c07d8b6c51f90da3a666eec13ab35", NULL},
  {"6b86b273ff34fce19d6b804eff5a3f5747ada4eaa22f1d49c01e52ddb7875b4b", NULL},
  {"e3b98a4da31a127d4bde6e43033f66ba274cab0eb7eb1c70ec41402bf6273dd8", NULL},
  {"2d711642b726b04401627ca9fbac32f5c8530fb1903cc4db02258717921a4881", NULL},
  {"0d6be69b264717f2dd33652e212b173104b4a647b7c11ae72e9885f11cd312fb", "1985ef3ced64ed4733424e112431e16aaf16c84ba9991e8231f8585354da595c", NULL},
};
#define KEY_TEXT_HASHES "4b227777d4dd1fc61c6f884f48641d02b4d121d3fd328cb08b5531fcacdabf8a|d4735e3a265e16eee03f59718b9b5d03019c07d8b6c51f90da3a666eec13ab35|6b86b273ff34fce19d6b804eff5a3f5747ada4eaa22f1d49c01e52ddb7875b4b|e3b98a4da31a127d4bde6e43033f66ba274cab0eb7eb1c70ec41402bf6273dd8|2d711642b726b04401627ca9fbac32f5c8530fb1903cc4db02258717921a4881|0d6be69b264717f2dd33652e212b173104b4a647b7c11ae72e9885f11cd312fb"
#define FLAG_XOR_HEX "b7580c475d0cacc9da76c69779020099a3f9e66a2c36"
#define FLAG_LEN 22
#endif
