/*
 * lab-drop CMD [ARGS...]: run student code from a verify script without the
 * hpflag group. setresgid sets real, effective AND saved gid to the real gid,
 * so the child cannot switch back to hpflag and read the lab salt.
 */
#define _GNU_SOURCE
#include <stdio.h>
#include <unistd.h>

int main(int argc, char **argv) {
  if (argc < 2) return 2;
  gid_t g = getgid();
  uid_t u = getuid();
  if (setresgid(g, g, g) != 0 || setresuid(u, u, u) != 0) { perror("lab-drop"); return 1; }
  gid_t r, e, s;
  if (getresgid(&r, &e, &s) != 0 || e != g || s != g) return 1;
  execvp(argv[1], argv + 1);
  perror("lab-drop");
  return 127;
}
