#ifndef ASK_DATA_H
#define ASK_DATA_H
#define N_QUESTIONS 5
static const char *Q_TEXTS[N_QUESTIONS] = {
  "$6$ qaysi algoritmni bildiradi?",
  "Ushbu yozuvdagi salt qiymati qanday?",
  "$1$ prefiksi qaysi eski algoritm?",
  "$2b$ prefiksi qaysi algoritm?",
  "Ubuntu 24.04 dagi standart $y$ algoritmi?",
};
static const char *A_HASHES[N_QUESTIONS][4] = {
  {"a396244643b56de4a1642b5acae5947024650bb00b9785d9671046c247e71404", "57dcc5e77891e589e232475c0183279e40a066f370ccfbad482f5375056fa8c4", "07eed1753dbd5fd2a0090465887cf4e788e874402f82d239400c99ce7a622d54", NULL},
  {"d096990ec2b446c496bd875328dbb3e22b5fea365264fd3b3d6fe7005af8e34f", NULL},
  {"3ebff31b62c0637c54d4ffa990d5c100ea359994b35f4b342ff49797542148cd", "63065321d2b239de8e27f7f142c591010fcb40acbe56a81a39bcd0c061108e51", NULL},
  {"d8123d5b5a500ed872e3cbfa04d84186d6b1b6fedd279fc65fc32747c7d249d6", NULL},
  {"0400c7995fa7e98bf2edeba4c50692e1aa5d386f1dbb7874ec897142d49ce088", NULL},
};
#define KEY_TEXT_HASHES "a396244643b56de4a1642b5acae5947024650bb00b9785d9671046c247e71404|d096990ec2b446c496bd875328dbb3e22b5fea365264fd3b3d6fe7005af8e34f|3ebff31b62c0637c54d4ffa990d5c100ea359994b35f4b342ff49797542148cd|d8123d5b5a500ed872e3cbfa04d84186d6b1b6fedd279fc65fc32747c7d249d6|0400c7995fa7e98bf2edeba4c50692e1aa5d386f1dbb7874ec897142d49ce088"
#define FLAG_XOR_HEX "5fbe80a5a0152af590b8c1c907528743bbd5013276b5"
#define FLAG_LEN 22
#endif
