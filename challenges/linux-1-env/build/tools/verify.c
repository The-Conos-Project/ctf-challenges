/*
 * Task station: ./verify runs the station's hidden check script
 * (/opt/lab/verify/<STATION>.sh, root:hpflag 0750) with a clean environment.
 * The script prints a secret token on success; the token decodes the flag.
 * Student code the script runs must be started via `drop` (see setup), which
 * gives up the hpflag group first.
 * Built with -DSTATION, -DEXPECTED_HASH (sha256 of token), -DFLAG_XOR_HEX, -DFLAG_LEN.
 */
#define _GNU_SOURCE
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/wait.h>
#include <unistd.h>
#include "common.h"

int main(void) {
  char script[256];
  snprintf(script, sizeof script, "/opt/lab/verify/%s.sh", STATION);
  int fds[2];
  if (pipe(fds) != 0) return 1;
  /* Real ids for the script, so `drop` knows whom to become. */
  char rgid[32], ruid[32];
  snprintf(rgid, sizeof rgid, "%d", (int)getgid());
  snprintf(ruid, sizeof ruid, "%d", (int)getuid());
  pid_t pid = fork();
  if (pid < 0) return 1;
  if (pid == 0) {
    dup2(fds[1], 1);
    close(fds[0]);
    close(fds[1]);
    clearenv();
    setenv("PATH", "/usr/local/bin:/usr/bin:/bin", 1);
    setenv("LAB_RGID", rgid, 1);
    setenv("LAB_RUID", ruid, 1);
    setenv("HOME", "/home/user", 1);
    setenv("LANG", "C.UTF-8", 1);
    execl("/bin/bash", "bash", "-p", script, (char *)NULL);
    _exit(127);
  }
  close(fds[1]);
  char out[512];
  size_t n = 0;
  ssize_t r;
  while ((r = read(fds[0], out + n, sizeof out - 1 - n)) > 0) n += (size_t)r;
  close(fds[0]);
  out[n] = '\0';
  int st = 0;
  waitpid(pid, &st, 0);
  /* The token is the last non-empty line; everything before is feedback. */
  char *last = NULL;
  for (char *ln = strtok(out, "\n"); ln; ln = strtok(NULL, "\n")) {
    if (last) puts(last);
    last = ln;
  }
  char got[65];
  if (last) sha256_hex(last, got);
  if (!WIFEXITED(st) || WEXITSTATUS(st) != 0 || !last || strcmp(got, EXPECTED_HASH) != 0) {
    if (last && strcmp(got, EXPECTED_HASH) != 0) puts(last);
    puts("Hali tayyor emas. README ni qayta oʻqing va yana urinib koʻring.");
    return 1;
  }
  puts("Bajarildi! Flagingiz:");
  return reveal_flag(FLAG_XOR_HEX, FLAG_LEN, last) == 0 ? 0 : 1;
}
