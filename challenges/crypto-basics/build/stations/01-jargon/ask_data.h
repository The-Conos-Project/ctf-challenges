#ifndef ASK_DATA_H
#define ASK_DATA_H
#define N_QUESTIONS 6
static const char *Q_TEXTS[N_QUESTIONS] = {
  "Shifrlanmagan, oʻqiladigan matn nima deb ataladi? (inglizcha)",
  "Shifrlangan matn nima deb ataladi? (inglizcha)",
  "Kalitsiz ham orqaga qaytariladigan oʻzgartirish: kodlash, xeshlash yoki shifrlash?",
  "Bir tomonlama, orqaga qaytarib boʻlmaydigan oʻzgartirish?",
  "Bitta kalit bilan shifrlab, oʻsha kalit bilan ochiladigan model?",
  "1 bayt necha bit?",
};
static const char *A_HASHES[N_QUESTIONS][4] = {
  {"96d62e2abd3e42de5f50330fb8efc4c5599835278077b21e9aa0b33c1df07a1c", NULL},
  {"305531dcc50ebca31cf1d5b31e9fc76ed51f66b3b6dd5a030c6539ae6532f979", NULL},
  {"3e72a8848a8df9d2c8a2782eb55bf1f9f77fd2041c8018290684c41cd77dbe1d", "e8424ea5339b85a750ab5f4c63bde5d5c62975792a3bed6ccb37c045207c6771", NULL},
  {"5a9e6dfb1a361089cb95286895faaff135ed1ac17b6b7517b086d6e461835aa6", "e365cd9c617713a54c6455f9d8998ba16e81e5078585f33a2ddca8f03a3e8593", "bb72a791c67263aff899339cef3d937e2e8d833d6ee70bde8535120c8e3a08fc", NULL},
  {"408b65bb50e5c7daabb499410a83442eebbfd218188d83f35fa59c7bbf705dc0", "ac9fc833c96e7347f2b1dae832ae54795a310aaeb83e18c06ddf28d57fe33ff2", NULL},
  {"2c624232cdd221771294dfbb310aca000a0df6ac8b66b696d90ef06fdefb64a3", NULL},
};
#define KEY_TEXT_HASHES "96d62e2abd3e42de5f50330fb8efc4c5599835278077b21e9aa0b33c1df07a1c|305531dcc50ebca31cf1d5b31e9fc76ed51f66b3b6dd5a030c6539ae6532f979|3e72a8848a8df9d2c8a2782eb55bf1f9f77fd2041c8018290684c41cd77dbe1d|5a9e6dfb1a361089cb95286895faaff135ed1ac17b6b7517b086d6e461835aa6|408b65bb50e5c7daabb499410a83442eebbfd218188d83f35fa59c7bbf705dc0|2c624232cdd221771294dfbb310aca000a0df6ac8b66b696d90ef06fdefb64a3"
#define FLAG_XOR_HEX "4d9bdce36a105c1fd11d9d79f417265ef8"
#define FLAG_LEN 17
#endif
