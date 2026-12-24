#ifndef ASK_DATA_H
#define ASK_DATA_H
#define N_QUESTIONS 5
static const char *Q_TEXTS[N_QUESTIONS] = {
  "Joriy foydalanuvchining cron vazifalarini koʻrsatadigan buyruq?",
  "Joriy foydalanuvchining crontab ini tahrirlaydigan buyruq?",
  "/etc/crontab dagi qatorda vaqtdan keyin, buyruqdan oldin qaysi maydon bor?",
  "Kompyuter oʻchiq paytda oʻtkazib yuborilgan vazifalarni keyin bajaradigan vosita?",
  "Paketlar oʻz cron fayllarini qoʻyadigan papka? (yoʻl)",
};
static const char *A_HASHES[N_QUESTIONS][4] = {
  {"f904275333aeac48d7df6cf53fe5fb9212c7d132a7d37253d2ab9321ba2690d8", NULL},
  {"a9382b96f8521bff98c14c315ce899ad3b53852af837dd720915e6ff8b589836", NULL},
  {"ccc7b3db849bec71a2b12cae109ba28eb03b87a0c99edc600ea37b3031df16d5", "04f8996da763b7a969b1028ee3007569eaf3a635486ddab211d512c85b9df8fb", "16f78a7d6317f102bbd95fc9a4f3ff2e3249287690b8bdad6b7810f82b34ace3", NULL},
  {"183757d03832ca5934c3d88f64b5d36735b0c3fade494d0f5ff7c0839c35e498", NULL},
  {"024f5fd88a5a81704869f86d43bbb15f20125075eafe86c46042f3d9e223c74d", "6f1e569c43c44b3fc0ae5ae3accfd8ac56e75960ebc6bbf91118337dc43c87c1", NULL},
};
#define KEY_TEXT_HASHES "f904275333aeac48d7df6cf53fe5fb9212c7d132a7d37253d2ab9321ba2690d8|a9382b96f8521bff98c14c315ce899ad3b53852af837dd720915e6ff8b589836|ccc7b3db849bec71a2b12cae109ba28eb03b87a0c99edc600ea37b3031df16d5|183757d03832ca5934c3d88f64b5d36735b0c3fade494d0f5ff7c0839c35e498|024f5fd88a5a81704869f86d43bbb15f20125075eafe86c46042f3d9e223c74d"
#define FLAG_XOR_HEX "0966161e1399e297b644ddae5a3813def391d738"
#define FLAG_LEN 20
#endif
