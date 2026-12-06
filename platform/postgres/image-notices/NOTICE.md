<!--
SPDX-License-Identifier: MIT
SPDX-FileCopyrightText: 2026 OpenTea Developers
-->

# Notice for the OpenCoop DX-OS container images

This notice is shipped inside every OpenCoop DX-OS image, at `/usr/share/doc/opencoop-dx-os/NOTICE.md`.
The five licence texts it mentions are in the folder `licenses/` next to it: `GPL-2.0.txt`, `GPL-3.0.txt`, `LGPL-2.0.txt`,
`LGPL-2.1.txt` and `LGPL-3.0.txt`.

## What is inside

- The project's own code is MIT. Its source is the repository `https://github.com/maiychrus25/OpenCoop-DX-OS`. The version of
  an image is in its label `org.opencontainers.image.version`; for a release image (tag `X.Y.Z` or `X.Y`) the source is at
  the release tag `v<version>`.
- The images also hold third-party components under other licences. The GPL and LGPL components the audit identified are
  listed below, image by image (none in `outbox`), with the licence and the place where their source is published by others.
- For a release image, the exact packages and versions are in the image SBOM `<service>.spdx.json`, attached to the GitHub
  release of the same version. Images tagged `edge` or `sha-*` are built from the main branch: they have no release and no SBOM.
- The full audit, with the evidence and what is not verified, is section 6 of `docs/olp-2026/license-compliance.md`: for a
  release image at `https://github.com/maiychrus25/OpenCoop-DX-OS/blob/v<version>/docs/olp-2026/license-compliance.md`; for an
  `edge` or `sha-*` image in the repository on the main branch (the label `org.opencontainers.image.revision` names the commit).
- The project does not modify any of these components. Versions below are those read for the audit on 2026-12-06 from
  upstream indexes; the version actually in an image is the one in its SBOM. "Not verified" means the audit did not establish
  the item.
- This notice is an inventory. It is not a statement that every licence duty is met.

Where the source is published:

- Debian packages: `https://deb.debian.org/debian/pool/main/`, `https://snapshot.debian.org/`,
  `https://sources.debian.org/src/<source package>/<version>/`.
- PostgreSQL (PGDG) packages: `https://apt.postgresql.org/pub/repos/apt/pool/main/<letter>/<source package>/`.
- Alpine packages: `https://gitlab.alpinelinux.org/alpine/aports` (the branch of the Alpine release; branch name not verified).
- Python wheels and other libraries: the upstream project named in the row.

## web

Base `node:20-alpine`. Alpine release in the image: not verified (the base image's last Dockerfile reads `FROM alpine:3.23`).

- `busybox`, `busybox-binsh`, `ssl_client`, `apk-tools`, `libapk`, `alpine-baselayout`, `alpine-baselayout-data`, `scanelf`:
  GPL-2.0-only (field `L:` of each package in `/lib/apk/db/installed`). Licence text: `licenses/GPL-2.0.txt`. Source: Alpine
  aports.
- `musl-utils`: MIT AND BSD-2-Clause AND GPL-2.0-or-later. Source: Alpine aports.
- `libstdc++`, `libgcc`: the Alpine source package `gcc` is GPL-2.0-or-later AND LGPL-2.1-or-later; the licence of these two
  libraries themselves is not verified here. Source: Alpine aports.
- Node.js and the npm packages of the lock file: no GPL or LGPL component identified; not verified inside the image.

## api

Base `python:3.11-slim`. The Debian release in the image is not verified (the tag may point at Debian 13).

- Debian userland: see "Debian userland" at the end.
- `numpy` wheel libraries: `libgfortran` GPL-3.0-or-later WITH GCC-exception-3.1, `libquadmath` LGPL-2.1-or-later. Licence
  texts: `licenses/GPL-3.0.txt`, `licenses/LGPL-2.1.txt`. Source: the GCC tree at `https://gcc.gnu.org/git/?p=gcc.git;a=tree;f=libgfortran` and
  `https://gcc.gnu.org/git/?p=gcc.git;a=tree;f=libquadmath` (the current tree, not the exact version packed in the wheel; the GCC version used for the wheel is not verified); numpy:
  `https://github.com/numpy/numpy/releases/tag/v2.4.6`.
- `pillow` wheel: its licence file lists each packed library; no component identified that is only copyleft (not read
  section by section). `tensorflow` and the packages it pulls in: not verified.

## postgres

Base `postgres:16.14-bookworm` (Debian bookworm), with `postgresql-16-postgis-3` and `postgresql-16-pgvector` from PGDG.

- PostGIS: GPL-2.0-or-later (main files), GPL-3.0-or-later (two generated parser files), others permissive. No GPL-2.0-only
  group. Licence texts: `licenses/GPL-2.0.txt`, `licenses/GPL-3.0.txt`. Source: PGDG `postgis`;
  `https://download.osgeo.org/postgis/source/postgis-3.7.0.tar.gz`.
- `libgeos-c1t64` (GEOS): LGPL-2.1-or-later and others. Licence text: `licenses/LGPL-2.1.txt`. Source: PGDG `geos`.
- `libsfcgal2` (SFCGAL): LGPL-2.0-or-later, BSD-3-Clause. Licence text in this folder: `licenses/LGPL-2.0.txt` (the later
  versions are `licenses/LGPL-2.1.txt` and `licenses/LGPL-3.0.txt`). Source: PGDG `sfcgal`.
- CGAL (header-only, compiled into `libsfcgal2`): each file GPL or LGPL, version 3 or later; the CGAL version used is not
  verified. Licence texts: `licenses/GPL-3.0.txt`, `licenses/LGPL-3.0.txt`. Source: PGDG `cgal`.
- `libgmp10`: mixed GPL-3.0-or-later, GPL-2.0-or-later OR LGPL-3.0-or-later, LGPL-3.0-or-later, GPL-2.0-or-later. Source:
  Debian `gmp`.
- `libproj25`, `libgdal39`: groups of GPL-2.0-or-later, LGPL-2.0-or-later and GPL-3.0-or-later with the Bison exception; which
  files are inside the libraries is not verified. The packages `libgdal39` depends on (for example `libmariadb3`, `libodbc2`,
  `libspatialite7`, `libgomp1`, `libarmadillo11`) are not verified. Licence texts in this folder: `licenses/GPL-2.0.txt`, `licenses/GPL-3.0.txt`, `licenses/LGPL-2.0.txt`. Source:
  PGDG `proj`, `gdal`.
- `libpoppler126`: "GPL-2 or GPL-3" (GPL-2.0-only OR GPL-3.0-only), plus GPL-2, GPL-3, Apache-2.0 groups. Source: Debian
  `poppler`.
- Debian userland (and `libnss-wrapper`, `xz-utils`, `zstd`, `locales`, `gosu` added by the base image; `gosu` is Apache-2.0):
  see "Debian userland" at the end.

## scanner

Base `python:3.12.15-slim-bookworm`.

- `psycopg_binary` 3.3.6: LGPL-3.0-only. Licence texts: `licenses/LGPL-3.0.txt`, `licenses/GPL-3.0.txt`. Source:
  `https://github.com/psycopg/psycopg/tree/3.3.6` (folder `psycopg_c`) and `https://pypi.org/project/psycopg-binary/3.3.6/`.
- Libraries packed in that wheel (`psycopg_binary.libs`): `libpq`, `libssl`, `libcrypto`, `libgssapi_krb5`, `libkrb5`,
  `libk5crypto`, `libkrb5support`, `libcom_err`, `libldap`, `liblber`, `libsasl2`, `libpcre`, `libselinux`, `libkeyutils`,
  `libcrypt`. Identified: `libcrypt` (libxcrypt) LGPL-2.1-or-later; `libkeyutils` LGPL-2.0-or-later and GPL-2.0-or-later
  (read from a different Debian version, the licence of the packed version is not verified). The others are not verified.
  Licence texts in this folder: `licenses/LGPL-2.0.txt` and `licenses/GPL-2.0.txt` (`libkeyutils`), `licenses/LGPL-2.1.txt`
  (`libcrypt`). Source: the CentOS 7 source packages at
  `https://vault.centos.org/7.9.2009/{os,updates}/Source/SPackages/` (`keyutils`, `krb5`, `cyrus-sasl`); libpq, OpenSSL,
  OpenLDAP and libxcrypt: their upstream projects, versions not verified.
- Debian userland (also `libreadline8` and `libgdbm6` if the Python modules were built with them: not verified): see "Debian
  userland" at the end.

## migrate

Base `node:20.19.5-bookworm`, which is `buildpack-deps:bookworm` (Debian bookworm, not the slim variant). Whether the image
holds the build tools of that base is not verified; per the upstream Dockerfiles they are `git`, `mercurial`,
`subversion`, `gnupg`, `make`, `gcc`, `libgmp-dev`, `libreadline-dev`, `libgdbm-dev` and others.

- `git` (GPL-2.0-or-later and GPL-2.0-only groups), `mercurial` (GPL-2.0-or-later, LGPL-2.1-or-later), `make` (GPL-3.0-or-later),
  `gnupg` (GPL-3.0-or-later, LGPL), `subversion` (Apache-2.0, GPL-2.0-or-later, GPL-3.0-or-later), `libgmp` (as above),
  `libreadline-dev` and `libgdbm-dev` (GPL-3.0-or-later, GPL-2.0-or-later). Licence texts: `licenses/GPL-2.0.txt`,
  `licenses/GPL-3.0.txt`, `licenses/LGPL-2.1.txt`. Source: Debian.
- Debian userland: see "Debian userland" at the end.

## dataops

Base `python:3.12.15-slim-bookworm`.

- `psycopg_binary` 3.3.6 and the libraries packed in its wheel: as under "scanner".
- DuckDB `httpfs` extension (a binary downloaded when the image is built): its licence and source are not verified.
- Debian userland: see "Debian userland" at the end.

## agent, telegram, zalo

Base `python:3.12.15-slim-bookworm`. The project's code uses only the Python standard library.

- Debian userland (also `libreadline8` and `libgdbm6` if the Python modules were built with them: not verified): see "Debian
  userland" at the end.

## outbox

No operating system (`FROM scratch`); one static Go binary. No GPL or LGPL component identified. The licences of its Go modules
other than `pgx` (MIT) and of the Go standard library are not verified.

## Debian userland

Applies to every image on a Debian base (`api` may be Debian 13, the others bookworm). Core packages (versions of the
bookworm index on the day of the audit, not those in an image): `bash`, `coreutils`, `tar`, `gzip`, `sed`, `grep`, `findutils`,
`diffutils` (GPL-3.0-or-later; `findutils` and `diffutils` also have LGPL-2.1-or-later files), `apt`, `dpkg`, `util-linux`
(GPL-2.0 and GPL-2.0-or-later groups; `util-linux` also LGPL-2.1-or-later), `netbase` (GPL-2.0), `libc6` (the licence file
is prose; LGPL-2.1-or-later per the glibc project, not verified). `apt`, `dpkg`, `util-linux` and `netbase` have GPL-2.0-only
groups. Licence texts: `licenses/GPL-2.0.txt`, `licenses/GPL-3.0.txt`, `licenses/LGPL-2.1.txt`; each Debian package also keeps
its own licence in `/usr/share/doc/<package>/copyright` and Debian's copies are in `/usr/share/common-licenses/` (whether
both are present in each slim image is not verified). Source: Debian (`https://deb.debian.org/debian/pool/main/`,
`https://snapshot.debian.org/`, `https://sources.debian.org/`).
