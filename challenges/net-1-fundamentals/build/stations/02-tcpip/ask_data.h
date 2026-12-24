#ifndef ASK_DATA_H
#define ASK_DATA_H
#define N_QUESTIONS 7
static const char *Q_TEXTS[N_QUESTIONS] = {
  "TCP/IP modelida nechta qatlam bor?",
  "TCP/IP ning eng yuqori qatlami OSI ning 5, 6, 7 qatlamlarini birlashtiradi. Uning nomi?",
  "TCP/IP da IP ishlaydigan qatlam nomi?",
  "TCP/IP ning eng pastki qatlami nomi? (inglizcha, ikki soʻz yoki link)",
  "Transport qatlamidagi maʼlumot birligi TCP da nima deb ataladi?",
  "3-qatlamdagi maʼlumot birligi nima deb ataladi?",
  "2-qatlamdagi maʼlumot birligi nima deb ataladi?",
};
static const char *A_HASHES[N_QUESTIONS][4] = {
  {"4b227777d4dd1fc61c6f884f48641d02b4d121d3fd328cb08b5531fcacdabf8a", NULL},
  {"1fe289205936c3fdb61158223892c7a8bee6ff4dfa085ea1c094ce0294e32114", "696df9a532382bf6a3e5b2466c0d5ffe3dda51582c66b5bcc2c8df218533ab61", NULL},
  {"3b0fe0d342e9fa16a5c68dbba33f2e63c024f72a9d4c1ce1028570101d5229ff", NULL},
  {"b1b1bdb480c61d075300d9bff7d9cb69cf31695ea048e478facadf426e8d0fb0", "045ee54aaed70b124a593bf79d1b4c0bde89a349086f49da35f877487e476a70", "78527870405fe6fb4a146348854fcda4da932ac6e8d916de8b7bb59c912feaf0", NULL},
  {"03e71c6d7dc6bd4e89ceaf32f6488ca0aa69b0de784b706cac5818d680e9d97f", NULL},
  {"7426afc489d0eef99a0b438def226ad139f752350c25cf2c04900281afbb79e0", "7755d70c2970a14b8a6fbdb768dadf252ab813990c112ba47d2b368410603f84", NULL},
  {"9dff50df08c635815f4b19da10f756605a34a79a48d4ba48712782502975a70e", "0808870a9ec9bdfa0cb1005941f9ea6e1e67c3c37e7e4dcfb93cb6aed6d00a79", NULL},
};
#define KEY_TEXT_HASHES "4b227777d4dd1fc61c6f884f48641d02b4d121d3fd328cb08b5531fcacdabf8a|1fe289205936c3fdb61158223892c7a8bee6ff4dfa085ea1c094ce0294e32114|3b0fe0d342e9fa16a5c68dbba33f2e63c024f72a9d4c1ce1028570101d5229ff|b1b1bdb480c61d075300d9bff7d9cb69cf31695ea048e478facadf426e8d0fb0|03e71c6d7dc6bd4e89ceaf32f6488ca0aa69b0de784b706cac5818d680e9d97f|7426afc489d0eef99a0b438def226ad139f752350c25cf2c04900281afbb79e0|9dff50df08c635815f4b19da10f756605a34a79a48d4ba48712782502975a70e"
#define FLAG_XOR_HEX "083055c9124c68da7b141e10a36a"
#define FLAG_LEN 14
#endif
