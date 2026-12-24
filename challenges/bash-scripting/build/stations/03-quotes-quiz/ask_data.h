#ifndef ASK_DATA_H
#define ASK_DATA_H
#define N_QUESTIONS 6
static const char *Q_TEXTS[N_QUESTIONS] = {
  "echo \"Salom $name\"",
  "echo 'Salom $name'",
  "echo \"${name}jon\"",
  "echo \"$namejon\"  (boʻsh qator chiqsa: boʻsh deb yozing)",
  "echo ${#name}",
  "echo \"${name/A/Va}\"",
};
static const char *A_HASHES[N_QUESTIONS][5] = {
  {"cc67c6ce9d6c704989680adef52aec6c163b6d4f6ef06cfe66ce39b649ea5608", NULL},
  {"cbfbcda8d3f0b5c4d3b9199840504aaff9b367d52cb6d0fed6927d17a61327ea", NULL},
  {"d1607628808d67b993a4619af9c71d332dd4e7d166ad81d548479be61627014a", NULL},
  {"2a5d4d3136988375c1e2a040c883f2b6526ba5ccd5e0e8b5599660767a465fa1", "d7fe317be014b5f2a9c4e6b6d4cb5bf6192583acbcf3f410e764828da0ba095a", "51f4aaafc079092de5629bc124ab9117ff74bcb9e13a35ddff1fa2656337db40", "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855", NULL},
  {"4e07408562bedb8b60ce05c1decfe3ad16b72230967de01f640b7e4729b49fce", NULL},
  {"30e374baf550c80e5f56ddb34d54a35040cc76fc43af19c5fd857ec8edfc8e8e", NULL},
};
#define KEY_TEXT_HASHES "cc67c6ce9d6c704989680adef52aec6c163b6d4f6ef06cfe66ce39b649ea5608|cbfbcda8d3f0b5c4d3b9199840504aaff9b367d52cb6d0fed6927d17a61327ea|d1607628808d67b993a4619af9c71d332dd4e7d166ad81d548479be61627014a|2a5d4d3136988375c1e2a040c883f2b6526ba5ccd5e0e8b5599660767a465fa1|4e07408562bedb8b60ce05c1decfe3ad16b72230967de01f640b7e4729b49fce|30e374baf550c80e5f56ddb34d54a35040cc76fc43af19c5fd857ec8edfc8e8e"
#define FLAG_XOR_HEX "d2452368093fdb08d0dde63eb4a5c76c9cbfe096"
#define FLAG_LEN 20
#endif
