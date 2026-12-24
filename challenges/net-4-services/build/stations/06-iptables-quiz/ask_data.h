#ifndef ASK_DATA_H
#define ASK_DATA_H
#define N_QUESTIONS 7
static const char *Q_TEXTS[N_QUESTIONS] = {
  "Zanjir oxiriga qoida qoʻshadigan variant?",
  "Zanjir boshiga (yoki berilgan joyga) qoida qoʻyadigan variant?",
  "Qoidani oʻchiradigan variant?",
  "Zanjir siyosatini oʻzgartiradigan variant?",
  "Qoidalarni raqamlar va hisoblagichlar bilan koʻrsatadigan buyruq? (iptables ...)",
  "Qoidalarni faylga saqlash uchun buyruq?",
  "Fayldan qoidalarni tiklash uchun buyruq?",
};
static const char *A_HASHES[N_QUESTIONS][6] = {
  {"c274891790345c56cef3b53c026bdc48150948fa60c56306073d6fea7766ad6a", NULL},
  {"444c8974fcf3d4d990db382d0a6ed1d69ffc4caa10da28afd7ab561fd7f27ced", NULL},
  {"50e09407a18bedd64baf0b99825a8178d7446731615b85452ea6b99573469dcc", NULL},
  {"567479c447e472328522a1d759aabb9b579e4522a6da547c983d29e94c1604c2", NULL},
  {"a34c918c8eeacd412bf3a027d69ed3dd93404dcacc971b52529fd5066cc71af9", "5b4c922f7a9d1f6d016084d5ae4728e13a156fe698d8eb0cf38ef392354c4d99", "362d12cbbd7f01bc894ee660299ac6541f57d0bb5560ca677e6a110fe5f4ca76", "3226ba199ae6443b3a88d313ddbfc127e3979d15f48e052f75a1fb8ab4eb70ca", "e2957ea59ecf994e8e335ec54a727deda121f255fa872f0f153073f3d62ce21e", NULL},
  {"8e941e9e220bb17a226ae35ab3cc16156756de2dea1ca9ea7cd4171d976cfc21", NULL},
  {"1ebb69ae989e3661e9599d594be6d18282c49024d2c3721a7ae799e79b826f81", NULL},
};
#define KEY_TEXT_HASHES "c274891790345c56cef3b53c026bdc48150948fa60c56306073d6fea7766ad6a|444c8974fcf3d4d990db382d0a6ed1d69ffc4caa10da28afd7ab561fd7f27ced|50e09407a18bedd64baf0b99825a8178d7446731615b85452ea6b99573469dcc|567479c447e472328522a1d759aabb9b579e4522a6da547c983d29e94c1604c2|a34c918c8eeacd412bf3a027d69ed3dd93404dcacc971b52529fd5066cc71af9|8e941e9e220bb17a226ae35ab3cc16156756de2dea1ca9ea7cd4171d976cfc21|1ebb69ae989e3661e9599d594be6d18282c49024d2c3721a7ae799e79b826f81"
#define FLAG_XOR_HEX "037260845327020eca9822c3ef2ebf0880037440148e"
#define FLAG_LEN 22
#endif
