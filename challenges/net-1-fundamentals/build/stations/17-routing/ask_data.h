#ifndef ASK_DATA_H
#define ASK_DATA_H
#define N_QUESTIONS 6
static const char *Q_TEXTS[N_QUESTIONS] = {
  "8.8.8.8 qaysi shlyuz orqali?",
  "10.3.4.5 qaysi shlyuz orqali?",
  "10.20.9.9 qaysi shlyuz orqali?",
  "10.20.5.77 ga qaysi interfeys orqali toʻgʻridan-toʻgʻri?",
  "192.168.50.10 qaysi shlyuz orqali?",
  "Linux da marshrutlash jadvalini koʻrsatadigan zamonaviy buyruq?",
};
static const char *A_HASHES[N_QUESTIONS][3] = {
  {"a1ceb3dc7b127ea22d04f67b50908245930cfa9a3f91e1d38c0b266c44669ee7", NULL},
  {"3bb586a8630107eaa8b41e6165ae98b2e8bf111165de3f4f01ffea2f67b978b4", NULL},
  {"b7c55f3fc40c17172d45e237c63a89a7808824c497fefd1557801855b364e05b", NULL},
  {"151b6d4757681616a33d53b6a5b14fa5acf5164e97f2826b8efe77f4d65f218d", NULL},
  {"c987e762b74a83036cddd777a780c0cb887bc05109894287262d3f9ae752585d", NULL},
  {"af3ce2f82176f6ff262c67dd815d4ce6e74396c33c1887d6cffc59bfb78ef80b", "1005808579d2cfa820e5011bad781952d8f513c82c3552f4efd84b374354ecae", NULL},
};
#define KEY_TEXT_HASHES "a1ceb3dc7b127ea22d04f67b50908245930cfa9a3f91e1d38c0b266c44669ee7|3bb586a8630107eaa8b41e6165ae98b2e8bf111165de3f4f01ffea2f67b978b4|b7c55f3fc40c17172d45e237c63a89a7808824c497fefd1557801855b364e05b|151b6d4757681616a33d53b6a5b14fa5acf5164e97f2826b8efe77f4d65f218d|c987e762b74a83036cddd777a780c0cb887bc05109894287262d3f9ae752585d|af3ce2f82176f6ff262c67dd815d4ce6e74396c33c1887d6cffc59bfb78ef80b"
#define FLAG_XOR_HEX "223bac083d90be269971080d93f2ab09"
#define FLAG_LEN 16
#endif
