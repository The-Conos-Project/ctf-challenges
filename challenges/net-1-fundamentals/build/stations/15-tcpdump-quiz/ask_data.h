#ifndef ASK_DATA_H
#define ASK_DATA_H
#define N_QUESTIONS 7
static const char *Q_TEXTS[N_QUESTIONS] = {
  "pcap fayldan oʻqish varianti?",
  "Ushlangan paketlarni faylga yozish varianti?",
  "Interfeysni tanlash varianti?",
  "IP va portlarni nomga aylantirmaslik varianti?",
  "Paket mazmunini ASCII da koʻrsatish varianti?",
  "Faqat 10.0.0.5 xostga tegishli trafik filtri? (ikki soʻz)",
  "Loopback interfeysi nomi Linux da?",
};
static const char *A_HASHES[N_QUESTIONS][3] = {
  {"1e1caaf8cf28cb0243175a8dd26a3fc0d8f2c5527c661586bb816e57b9919be2", NULL},
  {"65da4e192c92112906479883f0b4740c6434367e3d4a1da77a21dece77ab34f1", NULL},
  {"444c8974fcf3d4d990db382d0a6ed1d69ffc4caa10da28afd7ab561fd7f27ced", NULL},
  {"5249f4fcc629efa0e6d6b2bf746b6c5de61611ce719ad61ac820fbe5c8cece66", NULL},
  {"c274891790345c56cef3b53c026bdc48150948fa60c56306073d6fea7766ad6a", "c274891790345c56cef3b53c026bdc48150948fa60c56306073d6fea7766ad6a", NULL},
  {"cdf8e398d3dd793821c7a0e616606374a653a92f7bc3016fd6080880c7c9e9b4", NULL},
  {"9294ab38039f60d2ec53822fb46b52c663af7ea478f4d17bf43da44ede5e166c", NULL},
};
#define KEY_TEXT_HASHES "1e1caaf8cf28cb0243175a8dd26a3fc0d8f2c5527c661586bb816e57b9919be2|65da4e192c92112906479883f0b4740c6434367e3d4a1da77a21dece77ab34f1|444c8974fcf3d4d990db382d0a6ed1d69ffc4caa10da28afd7ab561fd7f27ced|5249f4fcc629efa0e6d6b2bf746b6c5de61611ce719ad61ac820fbe5c8cece66|c274891790345c56cef3b53c026bdc48150948fa60c56306073d6fea7766ad6a|cdf8e398d3dd793821c7a0e616606374a653a92f7bc3016fd6080880c7c9e9b4|9294ab38039f60d2ec53822fb46b52c663af7ea478f4d17bf43da44ede5e166c"
#define FLAG_XOR_HEX "10d721ca5accdcbc0695a83956ad4929bf8d60ef0f"
#define FLAG_LEN 21
#endif
