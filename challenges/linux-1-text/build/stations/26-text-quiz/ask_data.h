#ifndef ASK_DATA_H
#define ASK_DATA_H
#define N_QUESTIONS 8
static const char *Q_TEXTS[N_QUESTIONS] = {
  "stderr oqimining raqami nechchi?",
  "Regexda qator boshini qaysi belgi bildiradi?",
  "Regexda istalgan bitta belgini qaysi belgi bildiradi?",
  "grep ga kengaytirilgan regex (ERE) ni yoqadigan variant?",
  "Faqat mos qismni chiqaradigan grep varianti?",
  "sed da faylni joyida oʻzgartiradigan variant?",
  "cut da ajratkich belgisini beradigan variant?",
  "Raqamlarni son sifatida saralaydigan sort varianti?",
};
static const char *A_HASHES[N_QUESTIONS][3] = {
  {"d4735e3a265e16eee03f59718b9b5d03019c07d8b6c51f90da3a666eec13ab35", NULL},
  {"74cd9ef9c7e15f57bdad73c511462ca65cb674c46c49639c60f1b44650fa1dcb", NULL},
  {"cdb4ee2aea69cc6a83331bbe96dc2caa9a299d21329efb0336fc02a82e1839a8", NULL},
  {"44d2846e091eb9e7b6ac807e4d426fc83e819cec5681288eb3696a5c0e3d3678", "44d2846e091eb9e7b6ac807e4d426fc83e819cec5681288eb3696a5c0e3d3678", NULL},
  {"29272c47115b5a93be87e3a9d8739fb2e8a1fea6aa31852af190389734c51946", NULL},
  {"444c8974fcf3d4d990db382d0a6ed1d69ffc4caa10da28afd7ab561fd7f27ced", NULL},
  {"50e09407a18bedd64baf0b99825a8178d7446731615b85452ea6b99573469dcc", NULL},
  {"5249f4fcc629efa0e6d6b2bf746b6c5de61611ce719ad61ac820fbe5c8cece66", NULL},
};
#define KEY_TEXT_HASHES "d4735e3a265e16eee03f59718b9b5d03019c07d8b6c51f90da3a666eec13ab35|74cd9ef9c7e15f57bdad73c511462ca65cb674c46c49639c60f1b44650fa1dcb|cdb4ee2aea69cc6a83331bbe96dc2caa9a299d21329efb0336fc02a82e1839a8|44d2846e091eb9e7b6ac807e4d426fc83e819cec5681288eb3696a5c0e3d3678|29272c47115b5a93be87e3a9d8739fb2e8a1fea6aa31852af190389734c51946|444c8974fcf3d4d990db382d0a6ed1d69ffc4caa10da28afd7ab561fd7f27ced|50e09407a18bedd64baf0b99825a8178d7446731615b85452ea6b99573469dcc|5249f4fcc629efa0e6d6b2bf746b6c5de61611ce719ad61ac820fbe5c8cece66"
#define FLAG_XOR_HEX "e27fd91b1d7908bae68e208b0821a1ae4dd993d0"
#define FLAG_LEN 20
#endif
