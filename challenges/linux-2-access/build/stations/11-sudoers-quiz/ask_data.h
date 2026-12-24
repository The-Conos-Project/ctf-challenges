#ifndef ASK_DATA_H
#define ASK_DATA_H
#define N_QUESTIONS 7
static const char *Q_TEXTS[N_QUESTIONS] = {
  "Qoida kimga tegishli: foydalanuvchiga yoki guruhga? (foydalanuvchi/guruh)",
  "Qoida qaysi guruhga tegishli?",
  "Qaysi xostda amal qiladi?",
  "Buyruq qaysi foydalanuvchi nomidan bajariladi?",
  "Parol soʻraladimi? (ha/yoʻq)",
  "sudoers ni sintaksis tekshiruvi bilan xavfsiz tahrirlaydigan buyruq?",
  "Root sifatida toʻliq login shell ochadigan sudo varianti?",
};
static const char *A_HASHES[N_QUESTIONS][5] = {
  {"bd1a6b6db46a80575943c6779e8d5643949f95c082624fe2a2de689ac1b1faf5", "ad936fcbed631fa67e05c3ea03953905221c9d46af0616b70badf105a966fb11", NULL},
  {"a92c36e66a25ee99ff862faa8e87987be6c7cd13c3ee661c400a45b0f1e3b132", "aa2ce3bd1d35943d3b108d3c994aa6a4db0537c57c66ef2b1d28cbf5effbbe7d", NULL},
  {"1f94fe445ba97e785acb7ea6f44b8fcb451ba5ddfa72c603380bd96c9158ed0d", NULL},
  {"81f4496c4a42bf27c5c0c294d6b3d6fdac57b09b451c7626fe9f0f4a8421cdfe", NULL},
  {"bc6217ea64dd30f0157752de7212c971b14502bd06bd913cb09b90205440fa5c", "95d242ce5aa15175568b58281a7a87694088ca233f5ffd76161b18caf7de171b", "af5beb46acec4b4c897745a7401eb187b7e681d43659c7699cc86fa349fba3f8", "9390298f3fb0c5b160498935d79cb139aef28e1c47358b4bbba61862b9c26e59", NULL},
  {"8ce43c90047b2eb7dcf4fa3f596eaa25381609d619431b5e69a6188887c52d1b", NULL},
  {"444c8974fcf3d4d990db382d0a6ed1d69ffc4caa10da28afd7ab561fd7f27ced", "efc87ff2dd37d1b3d20fd9adbda1b91098ed3c8151af9d78fb51d9ca26ab5d23", NULL},
};
#define KEY_TEXT_HASHES "bd1a6b6db46a80575943c6779e8d5643949f95c082624fe2a2de689ac1b1faf5|a92c36e66a25ee99ff862faa8e87987be6c7cd13c3ee661c400a45b0f1e3b132|1f94fe445ba97e785acb7ea6f44b8fcb451ba5ddfa72c603380bd96c9158ed0d|81f4496c4a42bf27c5c0c294d6b3d6fdac57b09b451c7626fe9f0f4a8421cdfe|bc6217ea64dd30f0157752de7212c971b14502bd06bd913cb09b90205440fa5c|8ce43c90047b2eb7dcf4fa3f596eaa25381609d619431b5e69a6188887c52d1b|444c8974fcf3d4d990db382d0a6ed1d69ffc4caa10da28afd7ab561fd7f27ced"
#define FLAG_XOR_HEX "f10b7f85bc6887ad59e8b5177b29a78386041fac2b26"
#define FLAG_LEN 22
#endif
