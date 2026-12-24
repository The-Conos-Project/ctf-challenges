# Pack generator

Every Hub pack built from the RED-0 course is one Python file in `packs/`.
The generator turns it into the Hub layout (`<pack>/<pack>.md`,
`<pack>/<pack>.tar.gz`, `<pack>/build/`) and updates `../index.json`
in the order given by `order.json`.

```bash
python3 challenges/_lib/build_pack.py <pack>      # or --all
python3 challenges/_lib/test_pack.py <pack>       # builds the image and plays every station
```

## Station types

| type | student runs | checked by |
| --- | --- | --- |
| `keyword` | `./checker '<keyword>'` | sha256 of the keyword; `{D}` in a keyword is the station path |
| `quiz` | `./ask` | each question accepts any listed answer (case and spacing ignored) |
| `task` | `./verify` | a hidden bash script (`check`), run with group `hpflag` |

All three are compiled, execute-only (`2111 root:hpflag`) and print the
per-lab flag `CN{inner_<hmac8>}` from `HACKPLOY_FLAG_SALT` (see
`tools/hpflag.h` and `DynamicFlag()` in hackploy-platform).

## Writing `check` scripts

* `fail "message"` stops with feedback. Never echo a file's contents: a student
  can point a symlink at the salt.
* Student code only runs through `asuser` (it gives up the `hpflag` group),
  for example `ishell 'type -t ll'` for a fresh interactive bash, or the
  script helpers `expect`, `expect_in` and `status`.
* `$D` is the station directory and the working directory.

## Station fields

`slug`, `title`, `section`, `difficulty` (`easy|medium|hard`), optional
`points`, `readme`, `hints`, `setup` (root, at build, `$D` set), `post`
(after ownership is fixed), `boot` (root, at every lab start), plus
`keyword`, `answers` or `check`. `SOLVES` maps slugs to the commands
`test_pack.py` uses to solve a station like a student.

## Pack fields

`name`, `short` (flag prefix), `display`, `summary`, `description`,
`source`, `tags`, `category`, `packages` (extra apt packages; keep the base
list in `build_pack.py` identical so every pack shares one image layer),
`setup`, `post`, `boot`.

## Lab limits to design for

One container, 512 MB, 0.5 CPU, no `NET_RAW`, `NET_ADMIN` or `SYS_ADMIN`,
exactly one published port (22). Services for a lesson run inside the lab
on 127.0.0.1. Grant sudo only with argument regexes in `/etc/sudoers.d/lab`.
