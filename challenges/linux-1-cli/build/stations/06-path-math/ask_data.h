#ifndef ASK_DATA_H
#define ASK_DATA_H
#define N_QUESTIONS 5
static const char *Q_TEXTS[N_QUESTIONS] = {
  "Siz /home/user dasiz. ../file.txt qaysi mutlaq yoʻl?",
  "Siz /var/log/apt dasiz. ../../lib qaysi mutlaq yoʻl?",
  "Siz /etc dasiz. ./ssh/sshd_config qaysi mutlaq yoʻl?",
  "Foydalanuvchi user uchun ~/Documents qaysi mutlaq yoʻl?",
  "Siz /usr/share/man dasiz. ../../../tmp qaysi mutlaq yoʻl?",
};
static const char *A_HASHES[N_QUESTIONS][2] = {
  {"89d68781ae6f564e35f086f2a5781ece9643010697c5aec8455056a9f6f3e639", NULL},
  {"018076f20178b3bf76d8270b980ca52fcb8d4d20b397e43df5db5d59874fbf58", NULL},
  {"83ca950c7adaf0f96800e5a6b2157f72b14a68a476292fcca2c8fd3d7284be96", NULL},
  {"45fee880d9ecac6d50e445f87cbbfcd50b093669ba880255de54769182e435c2", NULL},
  {"e9671acd244849c57167c658fa2f969752048f7ab184a3dcf5c46cb4d56ae124", NULL},
};
#define KEY_TEXT_HASHES "89d68781ae6f564e35f086f2a5781ece9643010697c5aec8455056a9f6f3e639|018076f20178b3bf76d8270b980ca52fcb8d4d20b397e43df5db5d59874fbf58|83ca950c7adaf0f96800e5a6b2157f72b14a68a476292fcca2c8fd3d7284be96|45fee880d9ecac6d50e445f87cbbfcd50b093669ba880255de54769182e435c2|e9671acd244849c57167c658fa2f969752048f7ab184a3dcf5c46cb4d56ae124"
#define FLAG_XOR_HEX "044d29a914dc41daffd165ae5ee42ad81b1765"
#define FLAG_LEN 19
#endif
