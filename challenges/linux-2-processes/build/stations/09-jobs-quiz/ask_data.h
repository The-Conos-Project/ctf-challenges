#ifndef ASK_DATA_H
#define ASK_DATA_H
#define N_QUESTIONS 8
static const char *Q_TEXTS[N_QUESTIONS] = {
  "Buyruqni darhol fonda ishga tushirish uchun oxiriga qaysi belgi qoʻyiladi?",
  "Oldingi rejadagi ishni toʻxtatib turadigan (suspend) tugmalar?",
  "Toʻxtatilgan ishni fonda davom ettiradigan buyruq?",
  "Fondagi ishni oldingi rejaga qaytaradigan buyruq?",
  "Joriy qobiqdagi ishlar roʻyxatini chiqaradigan buyruq?",
  "1-raqamli ishni koʻrsatadigan ish spetsifikatori?",
  "SIGKILL signalining raqami?",
  "kill signal koʻrsatilmasa qaysi signalni yuboradi? (nomi)",
};
static const char *A_HASHES[N_QUESTIONS][4] = {
  {"951dcee3a7a4f3aac67ec76a2ce4469cc76df650f134bf2572bf60a65c982338", NULL},
  {"b135663aec34bc7770010b438398815742754e82c00b7888714636b7a1cb978d", "7be1f50e19de50ccab680ce32606919c8a575c0ed55a619305858ca68254b9f1", "ac0b80788bc2e250291a94283b0f238c70476fbac1722c140d4c38a784cb86af", NULL},
  {"3f14db6ed20043e880a29460790f5f5cec2a7d38c41795e59fdac71789322af2", NULL},
  {"c380779f6175766fdbe90940851fff3995d343c63bbb82f816843c1d5100865e", NULL},
  {"5d9a17cb70b9733aadc073a44c21889d33325874c51f9c0c461de3e61a2425eb", NULL},
  {"509fbea9543c20d04888c05b498077ad89ea4c37503487ee1e96aa34146cc681", NULL},
  {"19581e27de7ced00ff1ce50b2047e7a567c76b1cbaebabe5ef03f7c3017bb5b7", NULL},
  {"f5d19b9ad46bfdf0102adbf46ef6750cdbef4bf0a889260e87e36b992b33b388", "599f7703547e9c8e980f44d7d192d978b9e70386af1812b2042beeaf4ba03dfb", NULL},
};
#define KEY_TEXT_HASHES "951dcee3a7a4f3aac67ec76a2ce4469cc76df650f134bf2572bf60a65c982338|b135663aec34bc7770010b438398815742754e82c00b7888714636b7a1cb978d|3f14db6ed20043e880a29460790f5f5cec2a7d38c41795e59fdac71789322af2|c380779f6175766fdbe90940851fff3995d343c63bbb82f816843c1d5100865e|5d9a17cb70b9733aadc073a44c21889d33325874c51f9c0c461de3e61a2425eb|509fbea9543c20d04888c05b498077ad89ea4c37503487ee1e96aa34146cc681|19581e27de7ced00ff1ce50b2047e7a567c76b1cbaebabe5ef03f7c3017bb5b7|f5d19b9ad46bfdf0102adbf46ef6750cdbef4bf0a889260e87e36b992b33b388"
#define FLAG_XOR_HEX "da5a77c5e4e4af069197a62e7e450d8eef33c9b5"
#define FLAG_LEN 20
#endif
