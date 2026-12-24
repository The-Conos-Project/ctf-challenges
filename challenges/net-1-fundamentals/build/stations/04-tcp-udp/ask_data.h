#ifndef ASK_DATA_H
#define ASK_DATA_H
#define N_QUESTIONS 7
static const char *Q_TEXTS[N_QUESTIONS] = {
  "Ulanish oʻrnatadigan va yetkazishni kafolatlaydigan protokol?",
  "Ulanishsiz, tezkor, kafolatsiz protokol?",
  "TCP uch tomonlama qoʻl siqishning birinchi paketi qaysi bayroqli?",
  "Ikkinchi paket qaysi bayroqlar bilan? (masalan ABC-XYZ)",
  "Uchinchi paket qaysi bayroq bilan?",
  "Ulanishni keskin uzadigan bayroq?",
  "Ulanishni tartibli yopadigan bayroq?",
};
static const char *A_HASHES[N_QUESTIONS][5] = {
  {"00645195b93272275b50a6c935a23fb62e3e793e8476e83414fed0fcdfee8b41", NULL},
  {"571e437548ffbac2cccfa26d7026aa7bd84186d79ca5ab7a5924d9026359b9e0", NULL},
  {"ed415da6d67dcb38258965b9a3abec2cbc2ec61710b7b66dedd3e27168e7d2c8", NULL},
  {"f6ec9dbefef7b067cdbe8ab06ec8bbe71f0a5f443487a7752790f8736fe31957", "cc527c918c4e8e67480dd397b0e5a972b27b51d40092dcb8b33ab6faa7dbfd04", "5073dcb633fd1639ecc8fe74d9f10f07c094b56b5654118ada6029f012ff04c6", "9d0477898dbfc61919153f2ce26a1bf4f000bddd261bcd5f826212647961b7e3", NULL},
  {"64a37929fb113e18daa6263a1fb1f90c51d262552efa5a50596f5f653ba955f8", NULL},
  {"5a5a5eff214997248974e6fe5a7abd9433fe95899abba23e7c5dd7d8c8093044", NULL},
  {"a383bcb77c832a8ff52caace0f4efa8f1639b56b3ad5e32df3c35e8e2ca88f92", NULL},
};
#define KEY_TEXT_HASHES "00645195b93272275b50a6c935a23fb62e3e793e8476e83414fed0fcdfee8b41|571e437548ffbac2cccfa26d7026aa7bd84186d79ca5ab7a5924d9026359b9e0|ed415da6d67dcb38258965b9a3abec2cbc2ec61710b7b66dedd3e27168e7d2c8|f6ec9dbefef7b067cdbe8ab06ec8bbe71f0a5f443487a7752790f8736fe31957|64a37929fb113e18daa6263a1fb1f90c51d262552efa5a50596f5f653ba955f8|5a5a5eff214997248974e6fe5a7abd9433fe95899abba23e7c5dd7d8c8093044|a383bcb77c832a8ff52caace0f4efa8f1639b56b3ad5e32df3c35e8e2ca88f92"
#define FLAG_XOR_HEX "043a0c5fdae235b89b89ee77fc595035"
#define FLAG_LEN 16
#endif
