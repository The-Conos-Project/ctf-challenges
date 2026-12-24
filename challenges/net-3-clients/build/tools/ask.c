/*
 * Quiz station: ./ask asks each question; any listed answer is accepted.
 * ask_data.h provides N_QUESTIONS, Q_TEXTS[], A_HASHES[][MAX_ALTS] (sha256 of
 * normalized answers, NULL-terminated per question), KEY_TEXT_HASHES (the
 * first answer hash of each question joined by '|', used as the flag key),
 * FLAG_XOR_HEX and FLAG_LEN.
 */
#include <ctype.h>
#include <stdio.h>
#include <string.h>
#include "common.h"
#include "ask_data.h"

static void normalize(const char *in, char *out, size_t out_sz) {
  size_t i = 0, j = 0;
  int space = 0;
  while (in[i] && isspace((unsigned char)in[i])) i++;
  for (; in[i] && j + 1 < out_sz; i++) {
    unsigned char c = (unsigned char)in[i];
    if (isspace(c)) { space = 1; continue; }
    if (space && j > 0) out[j++] = ' ';
    space = 0;
    if (j + 1 < out_sz) out[j++] = (char)tolower(c);
  }
  out[j] = '\0';
}

int main(void) {
  char line[512], norm[512], got[65];
  puts("");
  puts("=== Test ===");
  puts("Har bir savolga javob yozing. Katta-kichik harf farqi yoʻq. Chiqish: q");
  puts("");
  for (int i = 0; i < N_QUESTIONS; i++) {
    for (;;) {
      printf("%d/%d) %s\n> ", i + 1, N_QUESTIONS, Q_TEXTS[i]);
      fflush(stdout);
      if (!fgets(line, sizeof line, stdin)) return 1;
      line[strcspn(line, "\r\n")] = '\0';
      if (strcmp(line, "q") == 0 || strcmp(line, "Q") == 0) { puts("Toʻxtatildi."); return 1; }
      normalize(line, norm, sizeof norm);
      sha256_hex(norm, got);
      int ok = 0;
      for (int k = 0; A_HASHES[i][k]; k++)
        if (strcmp(got, A_HASHES[i][k]) == 0) { ok = 1; break; }
      if (!ok) { puts("Notoʻgʻri. Yana urinib koʻring (yoki q)."); continue; }
      puts("Toʻgʻri.\n");
      break;
    }
  }
  puts("Barcha javoblar qabul qilindi. Flagingiz:");
  return reveal_flag(FLAG_XOR_HEX, FLAG_LEN, KEY_TEXT_HASHES) == 0 ? 0 : 1;
}
