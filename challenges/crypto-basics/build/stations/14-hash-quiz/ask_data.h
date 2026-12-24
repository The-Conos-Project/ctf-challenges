#ifndef ASK_DATA_H
#define ASK_DATA_H
#define N_QUESTIONS 6
static const char *Q_TEXTS[N_QUESTIONS] = {
  "MD5 xeshi necha hex belgidan iborat?",
  "SHA-1 xeshi necha hex belgi?",
  "SHA-256 xeshi necha hex belgi?",
  "SHA-256 xeshi necha bit?",
  "Ikki xil maʼlumot bir xil xesh bersa, bu nima deb ataladi? (inglizcha)",
  "Yangi tizimlarda yaxlitlik uchun MD5 va SHA-1 tavsiya etiladimi? (ha/yoʻq)",
};
static const char *A_HASHES[N_QUESTIONS][5] = {
  {"e29c9c180c6279b0b02abd6a1801c7c04082cf486ec027aa13515e4f3884bb6b", NULL},
  {"d59eced1ded07f84c145592f65bdf854358e009c5cd705f5215bf18697fed103", NULL},
  {"a68b412c4282555f15546cf6e1fc42893b7e07f271557ceb021821098dd66c1b", NULL},
  {"51e8ea280b44e16934d4d611901f3d3afc41789840acdff81942c2f65009cd52", NULL},
  {"9550e70a7c3619220570a6ed8b82684edbfc045b698027748b43afa2cadd6bae", "8166b472e5db268429bd501c049b1a0a1ddeedc9ffe5058a25f9ef01b233fd87", NULL},
  {"bc6217ea64dd30f0157752de7212c971b14502bd06bd913cb09b90205440fa5c", "95d242ce5aa15175568b58281a7a87694088ca233f5ffd76161b18caf7de171b", "af5beb46acec4b4c897745a7401eb187b7e681d43659c7699cc86fa349fba3f8", "9390298f3fb0c5b160498935d79cb139aef28e1c47358b4bbba61862b9c26e59", NULL},
};
#define KEY_TEXT_HASHES "e29c9c180c6279b0b02abd6a1801c7c04082cf486ec027aa13515e4f3884bb6b|d59eced1ded07f84c145592f65bdf854358e009c5cd705f5215bf18697fed103|a68b412c4282555f15546cf6e1fc42893b7e07f271557ceb021821098dd66c1b|51e8ea280b44e16934d4d611901f3d3afc41789840acdff81942c2f65009cd52|9550e70a7c3619220570a6ed8b82684edbfc045b698027748b43afa2cadd6bae|bc6217ea64dd30f0157752de7212c971b14502bd06bd913cb09b90205440fa5c"
#define FLAG_XOR_HEX "8b8da262954b8f1eca0c488b0be52dab1d4d7014"
#define FLAG_LEN 20
#endif
