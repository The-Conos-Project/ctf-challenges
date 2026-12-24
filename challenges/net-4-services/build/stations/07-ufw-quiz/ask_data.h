#ifndef ASK_DATA_H
#define ASK_DATA_H
#define N_QUESTIONS 6
static const char *Q_TEXTS[N_QUESTIONS] = {
  "UFW ni yoqish buyrugʻi?",
  "Batafsil holatni koʻrsatish buyrugʻi?",
  "SSH (22/tcp) ga ruxsat berish buyrugʻi?",
  "203.0.113.5 dan hamma narsani taqiqlash buyrugʻi?",
  "UFW bilgan ilova profillarini koʻrsatish buyrugʻi?",
  "Raqamlangan qoidalar roʻyxati buyrugʻi?",
};
static const char *A_HASHES[N_QUESTIONS][4] = {
  {"4bd72a9b47480da6623d20a3d135be52fa889634c45eefc6ade49a0354fc8e71", NULL},
  {"e9d78a492950b1e9fe60426d281ad82b2c6deb67c147eb07353e812f19b0fe21", NULL},
  {"4a120c96cef38e8c60d89f2e5d221a95063b1a9befa0ea5f86cafb416a8abcdb", "a1dd638bed5e2aac9b750f2d25944f092632f05611d5c50bd97c937b34e9c405", "0132739d5a305c91ee5af1ad459a64be8813793011a23df6c315aa224aeb0b11", NULL},
  {"8578666e39b36cdd2c92699ccbe9deda8487fa46e0d670d41e951a217e658a42", NULL},
  {"1f25c0650a414ff46cfb0b8f28ec1611a78053ae6fc8df7ef2564fba99038ea3", NULL},
  {"2c2a6ca3dadd8849b87045cefd18063d4485f763f79a1fec68216db08aa5e7e8", NULL},
};
#define KEY_TEXT_HASHES "4bd72a9b47480da6623d20a3d135be52fa889634c45eefc6ade49a0354fc8e71|e9d78a492950b1e9fe60426d281ad82b2c6deb67c147eb07353e812f19b0fe21|4a120c96cef38e8c60d89f2e5d221a95063b1a9befa0ea5f86cafb416a8abcdb|8578666e39b36cdd2c92699ccbe9deda8487fa46e0d670d41e951a217e658a42|1f25c0650a414ff46cfb0b8f28ec1611a78053ae6fc8df7ef2564fba99038ea3|2c2a6ca3dadd8849b87045cefd18063d4485f763f79a1fec68216db08aa5e7e8"
#define FLAG_XOR_HEX "c9302f2d2c8d56d8820ff1e94b7432545a"
#define FLAG_LEN 17
#endif
