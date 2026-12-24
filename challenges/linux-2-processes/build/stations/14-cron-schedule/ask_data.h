#ifndef ASK_DATA_H
#define ASK_DATA_H
#define N_QUESTIONS 6
static const char *Q_TEXTS[N_QUESTIONS] = {
  "Har daqiqada?",
  "Har 15 daqiqada?",
  "Har kuni soat 02:30 da?",
  "Har dushanba soat 09:00 da? (dushanba = 1)",
  "Har oyning 1-kuni yarim tunda?",
  "Ish kunlari (dushanba-juma) soat 18:00 da?",
};
static const char *A_HASHES[N_QUESTIONS][2] = {
  {"1cec0fa1fffc54374c4b78b2e63d1395db1a15a7f0472ab86a41bc09ee0f2094", NULL},
  {"98f2fd36b3d9fab7e139a6ee597639c060bdefe028559f8db9978562be4f6b4c", NULL},
  {"876bb5b9bd43ed7ba5215d82a2c967dcb2f3a61461b966fdbc7c3c6a493c70ed", NULL},
  {"e0fc1884b98b7ca834c0cd38ed41bc328842d4e204fc72fbb4a5810601f9ad61", NULL},
  {"3b269501dbb72b452a5395e358d0826cbaf30b8f2867badb5c87266dc41f6731", NULL},
  {"390a656e33dd316a081ccbcb1eb004b56f96dec94c11b31ee7c1746b0cdec17a", NULL},
};
#define KEY_TEXT_HASHES "1cec0fa1fffc54374c4b78b2e63d1395db1a15a7f0472ab86a41bc09ee0f2094|98f2fd36b3d9fab7e139a6ee597639c060bdefe028559f8db9978562be4f6b4c|876bb5b9bd43ed7ba5215d82a2c967dcb2f3a61461b966fdbc7c3c6a493c70ed|e0fc1884b98b7ca834c0cd38ed41bc328842d4e204fc72fbb4a5810601f9ad61|3b269501dbb72b452a5395e358d0826cbaf30b8f2867badb5c87266dc41f6731|390a656e33dd316a081ccbcb1eb004b56f96dec94c11b31ee7c1746b0cdec17a"
#define FLAG_XOR_HEX "100b49ca47adc0d4a753ce8bae7e6a92c096436f366443c1"
#define FLAG_LEN 24
#endif
