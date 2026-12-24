#ifndef ASK_DATA_H
#define ASK_DATA_H
#define N_QUESTIONS 7
static const char *Q_TEXTS[N_QUESTIONS] = {
  "ssh xizmatini ishga tushirish?",
  "ssh ning holatini koʻrish?",
  "ssh yuklanishda avtomatik ishga tushsin?",
  "ssh yuklanishda ishga tushmasin?",
  "Unit faylini oʻzgartirgandan keyin systemd ni qayta oʻqitish?",
  "SysV runlevel 3 ga mos keladigan systemd target?",
  "Grafik muhitli runlevel 5 ga mos target?",
};
static const char *A_HASHES[N_QUESTIONS][3] = {
  {"897b4f7e9f733a5a6b92d8b1d030a3c77a6960f110798ebdb19347dcee9870d1", NULL},
  {"fa3f4cfb236f0893be1385aea78c7942178f0530d7354289aa22404b0f40055f", NULL},
  {"f7e86bbfdca20f6576d90dfb2a16a43a13ce704d741c95017c70447da52ae8eb", NULL},
  {"5568b43e4bad598b161d5e99c7f1e50b5838da2c34e92c8cc7c161a0097949da", NULL},
  {"46979156d9adffee389f2a76b4c0b87f3ca07a919675854e675add20b83ced07", NULL},
  {"9de81a63547dec5f7f8a96c0be07089a53af46cb430596fd610ea8df3387dba3", "34aab439e9896a5b1cb2f65f6f1448a3b45400974ef48f23f165e4c738192ba3", NULL},
  {"d09eab2aba654751e7f35d97a9b8b690657ea2df5220bd551cff89b0271b26ea", "0693ad77100cd6f31503862f19af6dc681cf5d9a5954a8f903d7424ea12b5767", NULL},
};
#define KEY_TEXT_HASHES "897b4f7e9f733a5a6b92d8b1d030a3c77a6960f110798ebdb19347dcee9870d1|fa3f4cfb236f0893be1385aea78c7942178f0530d7354289aa22404b0f40055f|f7e86bbfdca20f6576d90dfb2a16a43a13ce704d741c95017c70447da52ae8eb|5568b43e4bad598b161d5e99c7f1e50b5838da2c34e92c8cc7c161a0097949da|46979156d9adffee389f2a76b4c0b87f3ca07a919675854e675add20b83ced07|9de81a63547dec5f7f8a96c0be07089a53af46cb430596fd610ea8df3387dba3|d09eab2aba654751e7f35d97a9b8b690657ea2df5220bd551cff89b0271b26ea"
#define FLAG_XOR_HEX "0b74bb1c9990b8dd138b7488487a61ae8b8d6145f8"
#define FLAG_LEN 21
#endif
