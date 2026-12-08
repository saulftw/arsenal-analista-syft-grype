# Informe de vulnerabilidades

| Campo | Valor |
|---|---|
| Tipo de fuente | image |
| Distro | debian 10.13 |
| Grype | 0.122.1 |
| Fecha | 2026-12-08T07:18:05.932501937-05:00 |
| Hallazgos | 294 |
| Suprimidos | 80 (ver con `--show-suppressed`) |

## Hallazgos

| Vulnerabilidad | Severidad | Paquete | Versión | Tipo | Fix | Estado |
|---|---|---|---|---|---|---|
| [GHSA-jfh8-c2jp-5v3q](https://github.com/advisories/GHSA-jfh8-c2jp-5v3q) | Critical | `log4j-core` | 2.14.1 | java-archive | 2.15.0 | fixed |
| [GHSA-7rjr-3q55-vv33](https://github.com/advisories/GHSA-7rjr-3q55-vv33) | Critical | `log4j-core` | 2.14.1 | java-archive | 2.16.0 | fixed |
| [GHSA-p6xc-xr62-6r2g](https://github.com/advisories/GHSA-p6xc-xr62-6r2g) | High | `log4j-core` | 2.14.1 | java-archive | 2.17.0 | fixed |
| [GHSA-p64x-8rxx-wf6q](https://github.com/advisories/GHSA-p64x-8rxx-wf6q) | Critical | `django` | 3.2 | python | 3.2.14 | fixed |
| [CVE-2024-2961](https://security-tracker.debian.org/tracker/CVE-2024-2961) | High | `libc-bin` | 2.28-10+deb10u2 | deb | 2.28-10+deb10u3 | fixed |
| [CVE-2024-2961](https://security-tracker.debian.org/tracker/CVE-2024-2961) | High | `libc6` | 2.28-10+deb10u2 | deb | 2.28-10+deb10u3 | fixed |
| [GHSA-8489-44mv-ggj8](https://github.com/advisories/GHSA-8489-44mv-ggj8) | Medium | `log4j-core` | 2.14.1 | java-archive | 2.17.1 | fixed |
| [GHSA-2hrw-hx67-34x6](https://github.com/advisories/GHSA-2hrw-hx67-34x6) | High | `django` | 3.2 | python | 3.2.18 | fixed |
| [GHSA-6cw3-g6wv-c2xv](https://github.com/advisories/GHSA-6cw3-g6wv-c2xv) | High | `django` | 3.2 | python | 3.2.12 | fixed |
| [GHSA-qmf9-6jqf-j8fq](https://github.com/advisories/GHSA-qmf9-6jqf-j8fq) | High | `django` | 3.2 | python | 3.2.23 | fixed |
| [GHSA-xpfp-f569-q3p2](https://github.com/advisories/GHSA-xpfp-f569-q3p2) | Critical | `django` | 3.2 | python | 3.2.5 | fixed |
| [GHSA-q2jf-h9jm-m7p4](https://github.com/advisories/GHSA-q2jf-h9jm-m7p4) | High | `django` | 3.2 | python | 3.2.17 | fixed |
| [CVE-2025-57833](https://nvd.nist.gov/vuln/detail/CVE-2025-57833) | High | `django` | 3.2 | python | 4.2.24, 5.1.12, 5.2.6 | fixed |
| [GHSA-frmv-pr5f-9mcr](https://github.com/advisories/GHSA-frmv-pr5f-9mcr) | Critical | `django` | 3.2 | python | 4.2.26 | fixed |
| [GHSA-2gwj-7jmv-h26r](https://github.com/advisories/GHSA-2gwj-7jmv-h26r) | Critical | `django` | 3.2 | python | 3.2.13 | fixed |
| [GHSA-6w2r-r2m5-xq5w](https://github.com/advisories/GHSA-6w2r-r2m5-xq5w) | High | `django` | 3.2 | python | 4.2.24 | fixed |
| [GHSA-8q59-q68h-6hv4](https://github.com/advisories/GHSA-8q59-q68h-6hv4) | Critical | `pyyaml` | 5.3 | python | 5.4 | fixed |
| [GHSA-x84v-xcm2-53pg](https://github.com/advisories/GHSA-x84v-xcm2-53pg) | High | `requests` | 2.19.0 | python | 2.20.0 | fixed |
| [GHSA-6757-jp84-gxfx](https://github.com/advisories/GHSA-6757-jp84-gxfx) | Critical | `pyyaml` | 5.3 | python | 5.3.1 | fixed |
| [GHSA-p99v-5w3c-jqq9](https://github.com/advisories/GHSA-p99v-5w3c-jqq9) | High | `django` | 3.2 | python | 3.2.4 | fixed |
| [GHSA-rxjp-mfm9-w4wr](https://github.com/advisories/GHSA-rxjp-mfm9-w4wr) | High | `django` | 3.2 | python | 3.2.1 | fixed |
| [CVE-2011-3389](https://security-tracker.debian.org/tracker/CVE-2011-3389) | Negligible | `libgnutls30` | 3.6.7-4+deb10u10 | deb |  | not-fixed |
| [CVE-2023-3446](https://security-tracker.debian.org/tracker/CVE-2023-3446) | Medium | `libssl1.1` | 1.1.1n-0+deb10u5 | deb | 1.1.1n-0+deb10u6 | fixed |
| [CVE-2023-3446](https://security-tracker.debian.org/tracker/CVE-2023-3446) | Medium | `openssl` | 1.1.1n-0+deb10u5 | deb | 1.1.1n-0+deb10u6 | fixed |
| [GHSA-qrw5-5h28-6cmg](https://github.com/advisories/GHSA-qrw5-5h28-6cmg) | High | `django` | 3.2 | python | 3.2.16 | fixed |
| [GHSA-462w-v97r-4m45](https://github.com/advisories/GHSA-462w-v97r-4m45) | High | `jinja2` | 2.10 | python | 2.10.1 | fixed |
| [GHSA-w24h-v9qh-8gxj](https://github.com/advisories/GHSA-w24h-v9qh-8gxj) | Critical | `django` | 3.2 | python | 3.2.13 | fixed |
| [CVE-2021-39537](https://security-tracker.debian.org/tracker/CVE-2021-39537) | High | `libncursesw6` | 6.1+20181013-2+deb10u3 | deb | 6.1+20181013-2+deb10u5 | fixed |
| [CVE-2021-39537](https://security-tracker.debian.org/tracker/CVE-2021-39537) | High | `libtinfo6` | 6.1+20181013-2+deb10u3 | deb | 6.1+20181013-2+deb10u5 | fixed |
| [CVE-2021-39537](https://security-tracker.debian.org/tracker/CVE-2021-39537) | High | `ncurses-base` | 6.1+20181013-2+deb10u3 | deb | 6.1+20181013-2+deb10u5 | fixed |
| [CVE-2021-39537](https://security-tracker.debian.org/tracker/CVE-2021-39537) | High | `ncurses-bin` | 6.1+20181013-2+deb10u3 | deb | 6.1+20181013-2+deb10u5 | fixed |
| [GHSA-jh3w-4vvf-mjgr](https://github.com/advisories/GHSA-jh3w-4vvf-mjgr) | High | `django` | 3.2 | python | 3.2.20 | fixed |
| [GHSA-38jv-5279-wg99](https://github.com/advisories/GHSA-38jv-5279-wg99) | High | `urllib3` | 1.23 | python | 2.6.3 | fixed |
| [GHSA-mh33-7rrq-662w](https://github.com/advisories/GHSA-mh33-7rrq-662w) | High | `urllib3` | 1.23 | python | 1.24.2 | fixed |
| [GHSA-r9hx-vwmv-q579](https://github.com/advisories/GHSA-r9hx-vwmv-q579) | High | `setuptools` | 57.5.0 | python | 65.5.1 | fixed |
| [GHSA-g3rq-g295-4j3m](https://github.com/advisories/GHSA-g3rq-g295-4j3m) | Medium | `jinja2` | 2.10 | python | 2.11.3 | fixed |
| [GHSA-95rw-fx8r-36v6](https://github.com/advisories/GHSA-95rw-fx8r-36v6) | Medium | `django` | 3.2 | python | 3.2.12 | fixed |
| [CVE-2024-7592](https://nvd.nist.gov/vuln/detail/CVE-2024-7592) | High | `python` | 3.8.17 | binary | 3.8.20, 3.9.20, 3.10.15, 3.11.10, 3.12.6, 3.13.0rc2 | fixed |
| [GHSA-53qw-q765-4fww](https://github.com/advisories/GHSA-53qw-q765-4fww) | High | `django` | 3.2 | python | 3.2.11 | fixed |
| [CVE-2024-6232](https://nvd.nist.gov/vuln/detail/CVE-2024-6232) | High | `python` | 3.8.17 | binary | 3.8.20, 3.9.20, 3.10.15, 3.11.10, 3.12.6, 3.13.0rc2 | fixed |
| [GHSA-j8r2-6x86-q33q](https://github.com/advisories/GHSA-j8r2-6x86-q33q) | Medium | `requests` | 2.19.0 | python | 2.31.0 | fixed |
| [CVE-2023-52425](https://security-tracker.debian.org/tracker/CVE-2023-52425) | High | `libexpat1` | 2.2.6-2+deb10u6 | deb | 2.2.6-2+deb10u7 | fixed |
| [CVE-2023-3817](https://security-tracker.debian.org/tracker/CVE-2023-3817) | Medium | `libssl1.1` | 1.1.1n-0+deb10u5 | deb | 1.1.1n-0+deb10u6 | fixed |
| [CVE-2023-3817](https://security-tracker.debian.org/tracker/CVE-2023-3817) | Medium | `openssl` | 1.1.1n-0+deb10u5 | deb | 1.1.1n-0+deb10u6 | fixed |
| [GHSA-cx63-2mw6-8hw5](https://github.com/advisories/GHSA-cx63-2mw6-8hw5) | High | `setuptools` | 57.5.0 | python | 70.0.0 | fixed |
| [GHSA-8c5j-9r9f-c6w8](https://github.com/advisories/GHSA-8c5j-9r9f-c6w8) | High | `django` | 3.2 | python | 3.2.11 | fixed |
| [GHSA-qm57-vhq3-3fwf](https://github.com/advisories/GHSA-qm57-vhq3-3fwf) | Medium | `django` | 3.2 | python | 3.2.2 | fixed |
| [GHSA-jrh2-hc4r-7jwx](https://github.com/advisories/GHSA-jrh2-hc4r-7jwx) | Medium | `django` | 3.2 | python | 3.2.11 | fixed |
| [GHSA-qw25-v68c-qjf3](https://github.com/advisories/GHSA-qw25-v68c-qjf3) | High | `django` | 3.2 | python | 4.2.26 | fixed |
| [CVE-2025-4517](https://nvd.nist.gov/vuln/detail/CVE-2025-4517) | Critical | `python` | 3.8.17 | binary | 3.9.23, 3.10.18, 3.11.13, 3.12.11, 3.13.4, 3.14.0b3 | fixed |
| [GHSA-68w8-qjq3-2gfm](https://github.com/advisories/GHSA-68w8-qjq3-2gfm) | Medium | `django` | 3.2 | python | 3.2.4 | fixed |
| [GHSA-wqvq-5m8c-6g24](https://github.com/advisories/GHSA-wqvq-5m8c-6g24) | Medium | `urllib3` | 1.23 | python | 1.25.9 | fixed |
| [CVE-2023-27043](https://nvd.nist.gov/vuln/detail/CVE-2023-27043) | Medium | `python` | 3.8.17 | binary | 3.8.20, 3.9.20, 3.10.15, 3.11.10, 3.12.6, 3.13.0a1 | fixed |
| [GHSA-r3xc-prgr-mg9p](https://github.com/advisories/GHSA-r3xc-prgr-mg9p) | Critical | `django` | 3.2 | python | 3.2.19 | fixed |
| [GHSA-v6rh-hp5x-86rv](https://github.com/advisories/GHSA-v6rh-hp5x-86rv) | Medium | `django` | 3.2 | python | 3.2.10 | fixed |
| [CVE-2025-13836](https://nvd.nist.gov/vuln/detail/CVE-2025-13836) | High | `python` | 3.8.17 | binary | 3.10.20, 3.11.15, 3.12.13, 3.13.11, 3.14.1, 3.15.0a3 | fixed |
| [CVE-2020-19189](https://security-tracker.debian.org/tracker/CVE-2020-19189) | Medium | `libncursesw6` | 6.1+20181013-2+deb10u3 | deb | 6.1+20181013-2+deb10u4 | fixed |
| [CVE-2020-19189](https://security-tracker.debian.org/tracker/CVE-2020-19189) | Medium | `libtinfo6` | 6.1+20181013-2+deb10u3 | deb | 6.1+20181013-2+deb10u4 | fixed |
| [CVE-2020-19189](https://security-tracker.debian.org/tracker/CVE-2020-19189) | Medium | `ncurses-base` | 6.1+20181013-2+deb10u3 | deb | 6.1+20181013-2+deb10u4 | fixed |
| [CVE-2020-19189](https://security-tracker.debian.org/tracker/CVE-2020-19189) | Medium | `ncurses-bin` | 6.1+20181013-2+deb10u3 | deb | 6.1+20181013-2+deb10u4 | fixed |
| [CVE-2024-0553](https://security-tracker.debian.org/tracker/CVE-2024-0553) | High | `libgnutls30` | 3.6.7-4+deb10u10 | deb | 3.6.7-4+deb10u12 | fixed |
| [GHSA-5rjg-fvgr-3xxf](https://github.com/advisories/GHSA-5rjg-fvgr-3xxf) | High | `setuptools` | 57.5.0 | python | 78.1.1 | fixed |
| [GHSA-q238-5cxm-5c9h](https://github.com/advisories/GHSA-q238-5cxm-5c9h) | Medium | `django` | 3.2 | python | 5.2.17 | fixed |
| [CVE-2023-36632](https://nvd.nist.gov/vuln/detail/CVE-2023-36632) | High | `python` | 3.8.17 | binary |  |  |
| [CVE-2022-35737](https://security-tracker.debian.org/tracker/CVE-2022-35737) | Negligible | `libsqlite3-0` | 3.27.2-3+deb10u2 | deb |  | not-fixed |
| [GHSA-xxj9-f6rv-m3x4](https://github.com/advisories/GHSA-xxj9-f6rv-m3x4) | High | `django` | 3.2 | python | 3.2.24 | fixed |
| [CVE-2025-4138](https://nvd.nist.gov/vuln/detail/CVE-2025-4138) | High | `python` | 3.8.17 | binary | 3.9.23, 3.10.18, 3.11.13, 3.12.11, 3.13.4, 3.14.0b3 | fixed |
| [GHSA-r64q-w8jr-g9qp](https://github.com/advisories/GHSA-r64q-w8jr-g9qp) | Medium | `urllib3` | 1.23 | python | 1.24.3 | fixed |
| [GHSA-h8gc-pgj2-vjm3](https://github.com/advisories/GHSA-h8gc-pgj2-vjm3) | High | `django` | 3.2 | python | 3.2.22 | fixed |
| [CVE-2024-8088](https://nvd.nist.gov/vuln/detail/CVE-2024-8088) | High | `python` | 3.8.17 | binary | 3.8.20, 3.9.20, 3.10.15, 3.11.10, 3.12.6, 3.13.0rc2 | fixed |
| [CVE-2024-33599](https://security-tracker.debian.org/tracker/CVE-2024-33599) | High | `libc-bin` | 2.28-10+deb10u2 | deb |  | not-fixed |
| [CVE-2024-33599](https://security-tracker.debian.org/tracker/CVE-2024-33599) | High | `libc6` | 2.28-10+deb10u2 | deb |  | not-fixed |
| [CVE-2013-0340](https://security-tracker.debian.org/tracker/CVE-2013-0340) | Negligible | `libexpat1` | 2.2.6-2+deb10u6 | deb |  | not-fixed |
| [GHSA-v845-jxx5-vc9f](https://github.com/advisories/GHSA-v845-jxx5-vc9f) | High | `urllib3` | 1.23 | python | 1.26.17 | fixed |
| [CVE-2024-27351](https://nvd.nist.gov/vuln/detail/CVE-2024-27351) | Medium | `django` | 3.2 | python | 3.2.25, 4.2.11, 5.0.3 | fixed |
| [GHSA-vm8q-m57g-pff3](https://github.com/advisories/GHSA-vm8q-m57g-pff3) | Medium | `django` | 3.2 | python | 3.2.25 | fixed |
| [GHSA-wvqv-fj8w-qmhm](https://github.com/advisories/GHSA-wvqv-fj8w-qmhm) | High | `django` | 3.2 | python | 5.2.17 | fixed |
| [CVE-2025-0938](https://nvd.nist.gov/vuln/detail/CVE-2025-0938) | Medium | `python` | 3.8.17 | binary | 3.9.22, 3.10.17, 3.11.12, 3.12.9, 3.13.2, 3.14.0a5 | fixed |
| [GHSA-7h4p-27mh-hmrw](https://github.com/advisories/GHSA-7h4p-27mh-hmrw) | Medium | `django` | 3.2 | python | 3.2.21 | fixed |
| [CVE-2024-4032](https://nvd.nist.gov/vuln/detail/CVE-2024-4032) | High | `python` | 3.8.17 | binary | 3.8.20, 3.9.20, 3.10.15, 3.11.10, 3.12.4, 3.13.0a6 | fixed |
| [CVE-2026-115557](https://nvd.nist.gov/vuln/detail/CVE-2026-115557) | Critical | `python` | 3.8.17 | binary | 3.11.18, 3.12.16, 3.13.18, 3.14.10, 3.15.2, 3.16.0 | fixed |
| [GHSA-jjg7-2v4v-x38h](https://github.com/advisories/GHSA-jjg7-2v4v-x38h) | Medium | `idna` | 2.7 | python | 3.7 | fixed |
| [CVE-2024-33601](https://security-tracker.debian.org/tracker/CVE-2024-33601) | High | `libc-bin` | 2.28-10+deb10u2 | deb |  | not-fixed |
| [CVE-2024-33601](https://security-tracker.debian.org/tracker/CVE-2024-33601) | High | `libc6` | 2.28-10+deb10u2 | deb |  | not-fixed |
| [CVE-2023-5981](https://security-tracker.debian.org/tracker/CVE-2023-5981) | Medium | `libgnutls30` | 3.6.7-4+deb10u10 | deb | 3.6.7-4+deb10u11 | fixed |
| [GHSA-8x94-hmjh-97hq](https://github.com/advisories/GHSA-8x94-hmjh-97hq) | High | `django` | 3.2 | python | 3.2.15 | fixed |
| [CVE-2023-29491](https://security-tracker.debian.org/tracker/CVE-2023-29491) | High | `libncursesw6` | 6.1+20181013-2+deb10u3 | deb | 6.1+20181013-2+deb10u5 | fixed |
| [CVE-2023-29491](https://security-tracker.debian.org/tracker/CVE-2023-29491) | High | `libtinfo6` | 6.1+20181013-2+deb10u3 | deb | 6.1+20181013-2+deb10u5 | fixed |
| [CVE-2023-29491](https://security-tracker.debian.org/tracker/CVE-2023-29491) | High | `ncurses-base` | 6.1+20181013-2+deb10u3 | deb | 6.1+20181013-2+deb10u5 | fixed |
| [CVE-2023-29491](https://security-tracker.debian.org/tracker/CVE-2023-29491) | High | `ncurses-bin` | 6.1+20181013-2+deb10u3 | deb | 6.1+20181013-2+deb10u5 | fixed |
| [CVE-2025-4330](https://nvd.nist.gov/vuln/detail/CVE-2025-4330) | High | `python` | 3.8.17 | binary | 3.9.23, 3.10.18, 3.11.13, 3.12.11, 3.13.4, 3.14.0b3 | fixed |
| [CVE-2024-28085](https://security-tracker.debian.org/tracker/CVE-2024-28085) | Low | `bsdutils` | 1:2.33.1-0.1 | deb | 2.33.1-0.1+deb10u1 | fixed |
| [CVE-2024-28085](https://security-tracker.debian.org/tracker/CVE-2024-28085) | Low | `fdisk` | 2.33.1-0.1 | deb | 2.33.1-0.1+deb10u1 | fixed |
| [CVE-2024-28085](https://security-tracker.debian.org/tracker/CVE-2024-28085) | Low | `libblkid1` | 2.33.1-0.1 | deb | 2.33.1-0.1+deb10u1 | fixed |
| [CVE-2024-28085](https://security-tracker.debian.org/tracker/CVE-2024-28085) | Low | `libfdisk1` | 2.33.1-0.1 | deb | 2.33.1-0.1+deb10u1 | fixed |
| [CVE-2024-28085](https://security-tracker.debian.org/tracker/CVE-2024-28085) | Low | `libmount1` | 2.33.1-0.1 | deb | 2.33.1-0.1+deb10u1 | fixed |
| [CVE-2024-28085](https://security-tracker.debian.org/tracker/CVE-2024-28085) | Low | `libsmartcols1` | 2.33.1-0.1 | deb | 2.33.1-0.1+deb10u1 | fixed |
| [CVE-2024-28085](https://security-tracker.debian.org/tracker/CVE-2024-28085) | Low | `libuuid1` | 2.33.1-0.1 | deb | 2.33.1-0.1+deb10u1 | fixed |
| [CVE-2024-28085](https://security-tracker.debian.org/tracker/CVE-2024-28085) | Low | `mount` | 2.33.1-0.1 | deb | 2.33.1-0.1+deb10u1 | fixed |
| [CVE-2024-28085](https://security-tracker.debian.org/tracker/CVE-2024-28085) | Low | `util-linux` | 2.33.1-0.1 | deb | 2.33.1-0.1+deb10u1 | fixed |
| [GHSA-3pxv-7cmr-fjr4](https://github.com/advisories/GHSA-3pxv-7cmr-fjr4) | Medium | `log4j-core` | 2.14.1 | java-archive | 2.25.4 | fixed |
| [CVE-2026-6100](https://nvd.nist.gov/vuln/detail/CVE-2026-6100) | High | `python` | 3.8.17 | binary | 3.10.21, 3.11.16, 3.12.14, 3.13.14, 3.14.5rc1, 3.15.0b1 | fixed |
| [CVE-2026-107784](https://nvd.nist.gov/vuln/detail/CVE-2026-107784) | Medium | `python` | 3.8.17 | binary | 3.16.0 | fixed |
| [CVE-2024-33600](https://security-tracker.debian.org/tracker/CVE-2024-33600) | Medium | `libc-bin` | 2.28-10+deb10u2 | deb |  | not-fixed |
| [CVE-2024-33600](https://security-tracker.debian.org/tracker/CVE-2024-33600) | Medium | `libc6` | 2.28-10+deb10u2 | deb |  | not-fixed |
| [CVE-2026-19445](https://nvd.nist.gov/vuln/detail/CVE-2026-19445) | Critical | `python` | 3.8.17 | binary | 3.10.22, 3.11.17, 3.12.15, 3.13.16, 3.14.8, 3.15.0rc3 | fixed |
| [CVE-2024-50602](https://nvd.nist.gov/vuln/detail/CVE-2024-50602) | Medium | `python` | 3.8.17 | binary | 3.9.21, 3.10.16, 3.11.11, 3.12.8, 3.13.1 | fixed |
| [CVE-2026-15308](https://nvd.nist.gov/vuln/detail/CVE-2026-15308) | High | `python` | 3.8.17 | binary | 3.10.21, 3.11.16, 3.12.14, 3.13.15, 3.14.7, 3.15.0b4 | fixed |
| [CVE-2024-0397](https://nvd.nist.gov/vuln/detail/CVE-2024-0397) | High | `python` | 3.8.17 | binary | 3.8.20, 3.9.20, 3.10.14, 3.11.9, 3.12.3, 3.13.0a5 | fixed |
| [GHSA-2xpw-w6gg-jr37](https://github.com/advisories/GHSA-2xpw-w6gg-jr37) | High | `urllib3` | 1.23 | python | 2.6.0 | fixed |
| [CVE-2024-6923](https://nvd.nist.gov/vuln/detail/CVE-2024-6923) | Medium | `python` | 3.8.17 | binary | 3.8.20, 3.9.20, 3.10.15, 3.11.10, 3.12.5, 3.13.0rc2 | fixed |
| [CVE-2026-11940](https://nvd.nist.gov/vuln/detail/CVE-2026-11940) | High | `python` | 3.8.17 | binary | 3.10.21, 3.11.16, 3.12.14, 3.13.15, 3.14.7, 3.15.0b4 | fixed |
| [CVE-2025-8194](https://nvd.nist.gov/vuln/detail/CVE-2025-8194) | High | `python` | 3.8.17 | binary | 3.9.24, 3.10.19, 3.11.14, 3.12.12, 3.13.6, 3.14.0rc2 | fixed |
| [CVE-2026-4224](https://nvd.nist.gov/vuln/detail/CVE-2026-4224) | High | `python` | 3.8.17 | binary | 3.10.21, 3.11.16, 3.12.14, 3.13.13, 3.14.4, 3.15.0a8 | fixed |
| [GHSA-34jh-p97f-mpxf](https://github.com/advisories/GHSA-34jh-p97f-mpxf) | Medium | `urllib3` | 1.23 | python | 1.26.19 | fixed |
| [GHSA-9hjg-9r4m-mvj7](https://github.com/advisories/GHSA-9hjg-9r4m-mvj7) | Medium | `requests` | 2.19.0 | python | 2.32.4 | fixed |
| [GHSA-h75v-3vvj-5mfj](https://github.com/advisories/GHSA-h75v-3vvj-5mfj) | Medium | `jinja2` | 2.10 | python | 3.1.4 | fixed |
| [CVE-2026-7210](https://nvd.nist.gov/vuln/detail/CVE-2026-7210) | High | `python` | 3.8.17 | binary | 3.10.22, 3.11.16, 3.12.14, 3.13.14, 3.14.6, 3.15.0b2 | fixed |
| [CVE-2025-4435](https://nvd.nist.gov/vuln/detail/CVE-2025-4435) | High | `python` | 3.8.17 | binary | 3.9.23, 3.10.18, 3.11.13, 3.12.11, 3.13.4, 3.14.0b3 | fixed |
| [CVE-2025-12781](https://nvd.nist.gov/vuln/detail/CVE-2025-12781) | Medium | `python` | 3.8.17 | binary | 3.13.10, 3.14.1, 3.15.0a2 | fixed |
| [GHSA-h5c8-rqwp-cp95](https://github.com/advisories/GHSA-h5c8-rqwp-cp95) | Medium | `jinja2` | 2.10 | python | 3.1.3 | fixed |
| [CVE-2025-12084](https://nvd.nist.gov/vuln/detail/CVE-2025-12084) | Medium | `python` | 3.8.17 | binary | 3.10.20, 3.11.15, 3.12.13, 3.13.11, 3.14.2, 3.15.0a3 | fixed |
| [CVE-2024-9287](https://nvd.nist.gov/vuln/detail/CVE-2024-9287) | High | `python` | 3.8.17 | binary | 3.9.21, 3.10.16, 3.11.11, 3.12.8, 3.13.1, 3.14.0a2 | fixed |
| [GHSA-vc5p-v9hr-52mj](https://github.com/advisories/GHSA-vc5p-v9hr-52mj) | Medium | `log4j-core` | 2.14.1 | java-archive | 2.25.3 | fixed |
| [CVE-2024-12718](https://nvd.nist.gov/vuln/detail/CVE-2024-12718) | Medium | `python` | 3.8.17 | binary | 3.9.23, 3.10.18, 3.11.13, 3.12.11, 3.13.4, 3.14.0b3 | fixed |
| [CVE-2026-19553](https://nvd.nist.gov/vuln/detail/CVE-2026-19553) | High | `python` | 3.8.17 | binary | 3.10.22, 3.11.17, 3.12.15, 3.13.16, 3.14.8, 3.15.0rc3 | fixed |
| [CVE-2024-5642](https://nvd.nist.gov/vuln/detail/CVE-2024-5642) | Medium | `python` | 3.8.17 | binary | 3.9.24, 3.10.0b1 | fixed |
| [CVE-2026-17084](https://nvd.nist.gov/vuln/detail/CVE-2026-17084) | Medium | `python` | 3.8.17 | binary | 3.10.22, 3.11.17, 3.12.15, 3.13.16, 3.14.8, 3.15.0rc2 | fixed |
| [CVE-2023-40217](https://nvd.nist.gov/vuln/detail/CVE-2023-40217) | Medium | `python` | 3.8.17 | binary | 3.8.18, 3.9.18, 3.10.13, 3.11.5 | fixed |
| [GHSA-rrqc-c2jx-6jgv](https://github.com/advisories/GHSA-rrqc-c2jx-6jgv) | Medium | `django` | 3.2 | python | 4.2.16 | fixed |
| [CVE-2026-3644](https://nvd.nist.gov/vuln/detail/CVE-2026-3644) | High | `python` | 3.8.17 | binary | 3.10.21, 3.11.16, 3.12.14, 3.13.13, 3.14.4, 3.15.0a8 | fixed |
| [CVE-2020-11656](https://security-tracker.debian.org/tracker/CVE-2020-11656) | Negligible | `libsqlite3-0` | 3.27.2-3+deb10u2 | deb |  | not-fixed |
| [GHSA-7xr5-9hcq-chf9](https://github.com/advisories/GHSA-7xr5-9hcq-chf9) | Medium | `django` | 3.2 | python | 4.2.22 | fixed |
| [GHSA-vxq7-64xx-v4gw](https://github.com/advisories/GHSA-vxq7-64xx-v4gw) | High | `urllib3` | 1.23 | python | 2.8.0 | fixed |
| [CVE-2026-7774](https://nvd.nist.gov/vuln/detail/CVE-2026-7774) | Medium | `python` | 3.8.17 | binary | 3.10.21, 3.11.16, 3.12.14, 3.13.14, 3.14.6, 3.15.0b2 | fixed |
| [CVE-2026-11972](https://nvd.nist.gov/vuln/detail/CVE-2026-11972) | High | `python` | 3.8.17 | binary | 3.10.21, 3.11.16, 3.12.14, 3.13.15, 3.14.7, 3.15.0b4 | fixed |
| [GHSA-h383-gmxw-35v2](https://github.com/advisories/GHSA-h383-gmxw-35v2) | Medium | `log4j-core` | 2.14.1 | java-archive | 2.25.4 | fixed |
| [CVE-2021-37600](https://security-tracker.debian.org/tracker/CVE-2021-37600) | Medium | `bsdutils` | 1:2.33.1-0.1 | deb | 2.33.1-0.1+deb10u1 | fixed |
| [CVE-2021-37600](https://security-tracker.debian.org/tracker/CVE-2021-37600) | Medium | `fdisk` | 2.33.1-0.1 | deb | 2.33.1-0.1+deb10u1 | fixed |
| [CVE-2021-37600](https://security-tracker.debian.org/tracker/CVE-2021-37600) | Medium | `libblkid1` | 2.33.1-0.1 | deb | 2.33.1-0.1+deb10u1 | fixed |
| [CVE-2021-37600](https://security-tracker.debian.org/tracker/CVE-2021-37600) | Medium | `libfdisk1` | 2.33.1-0.1 | deb | 2.33.1-0.1+deb10u1 | fixed |
| [CVE-2021-37600](https://security-tracker.debian.org/tracker/CVE-2021-37600) | Medium | `libmount1` | 2.33.1-0.1 | deb | 2.33.1-0.1+deb10u1 | fixed |
| [CVE-2021-37600](https://security-tracker.debian.org/tracker/CVE-2021-37600) | Medium | `libsmartcols1` | 2.33.1-0.1 | deb | 2.33.1-0.1+deb10u1 | fixed |
| [CVE-2021-37600](https://security-tracker.debian.org/tracker/CVE-2021-37600) | Medium | `libuuid1` | 2.33.1-0.1 | deb | 2.33.1-0.1+deb10u1 | fixed |
| [CVE-2021-37600](https://security-tracker.debian.org/tracker/CVE-2021-37600) | Medium | `mount` | 2.33.1-0.1 | deb | 2.33.1-0.1+deb10u1 | fixed |
| [CVE-2021-37600](https://security-tracker.debian.org/tracker/CVE-2021-37600) | Medium | `util-linux` | 2.33.1-0.1 | deb | 2.33.1-0.1+deb10u1 | fixed |
| [GHSA-6hg6-v5c8-fphq](https://github.com/advisories/GHSA-6hg6-v5c8-fphq) | Medium | `log4j-core` | 2.14.1 | java-archive | 2.25.4 | fixed |
| [CVE-2026-1502](https://nvd.nist.gov/vuln/detail/CVE-2026-1502) | Medium | `python` | 3.8.17 | binary | 3.10.21, 3.11.16, 3.12.14, 3.13.14, 3.14.5rc1, 3.15.0b1 | fixed |
| [CVE-2026-9669](https://nvd.nist.gov/vuln/detail/CVE-2026-9669) | High | `python` | 3.8.17 | binary | 3.10.21, 3.11.16, 3.12.14, 3.13.14, 3.14.6, 3.15.0b3 | fixed |
| [CVE-2025-11468](https://nvd.nist.gov/vuln/detail/CVE-2025-11468) | Medium | `python` | 3.8.17 | binary | 3.10.20, 3.11.15, 3.12.13, 3.13.12, 3.14.3, 3.15.0a6 | fixed |
| [CVE-2026-87910](https://nvd.nist.gov/vuln/detail/CVE-2026-87910) | Medium | `python` | 3.8.17 | binary | 3.10.22, 3.11.17, 3.12.15, 3.13.16, 3.14.9, 3.15.0rc3 | fixed |
| [GHSA-qv9r-c865-cp47](https://github.com/advisories/GHSA-qv9r-c865-cp47) | Medium | `log4j-api` | 2.14.1 | java-archive | 2.25.5 | fixed |
| [GHSA-gwvm-45gx-3cf8](https://github.com/advisories/GHSA-gwvm-45gx-3cf8) | Medium | `urllib3` | 1.23 | python | 1.24.2 | fixed |
| [CVE-2026-1299](https://nvd.nist.gov/vuln/detail/CVE-2026-1299) | Medium | `python` | 3.8.17 | binary | 3.10.20, 3.11.15, 3.12.13, 3.13.12, 3.14.3, 3.15.0a6 | fixed |
| [GHSA-q2x7-8rv6-6q7h](https://github.com/advisories/GHSA-q2x7-8rv6-6q7h) | Medium | `jinja2` | 2.10 | python | 3.1.5 | fixed |
| [CVE-2026-0865](https://nvd.nist.gov/vuln/detail/CVE-2026-0865) | Medium | `python` | 3.8.17 | binary | 3.10.20, 3.11.15, 3.12.13, 3.13.12, 3.14.3, 3.15.0a6 | fixed |
| [CVE-2024-33602](https://security-tracker.debian.org/tracker/CVE-2024-33602) | High | `libc-bin` | 2.28-10+deb10u2 | deb |  | not-fixed |
| [CVE-2024-33602](https://security-tracker.debian.org/tracker/CVE-2024-33602) | High | `libc6` | 2.28-10+deb10u2 | deb |  | not-fixed |
| [CVE-2025-15282](https://nvd.nist.gov/vuln/detail/CVE-2025-15282) | Medium | `python` | 3.8.17 | binary | 3.10.20, 3.11.15, 3.12.13, 3.13.12, 3.14.3, 3.15.0a6 | fixed |
| [GHSA-g4mx-q9vg-27p4](https://github.com/advisories/GHSA-g4mx-q9vg-27p4) | Medium | `urllib3` | 1.23 | python | 1.26.18 | fixed |
| [GHSA-h35f-9h28-mq5c](https://github.com/advisories/GHSA-h35f-9h28-mq5c) | Medium | `setuptools` | 57.5.0 | python | 83.0.0 | fixed |
| [CVE-2025-6069](https://nvd.nist.gov/vuln/detail/CVE-2025-6069) | Medium | `python` | 3.8.17 | binary | 3.9.24, 3.10.19, 3.11.14, 3.12.12, 3.13.6, 3.14.0b3 | fixed |
| [CVE-2018-20796](https://security-tracker.debian.org/tracker/CVE-2018-20796) | Negligible | `libc-bin` | 2.28-10+deb10u2 | deb |  | not-fixed |
| [CVE-2018-20796](https://security-tracker.debian.org/tracker/CVE-2018-20796) | Negligible | `libc6` | 2.28-10+deb10u2 | deb |  | not-fixed |
| [CVE-2026-3276](https://nvd.nist.gov/vuln/detail/CVE-2026-3276) | Medium | `python` | 3.8.17 | binary | 3.10.21, 3.11.16, 3.12.14, 3.13.14, 3.14.6, 3.15.0b2 | fixed |
| [GHSA-qccp-gfcp-xxvc](https://github.com/advisories/GHSA-qccp-gfcp-xxvc) | High | `urllib3` | 1.23 | python | 2.7.0 | fixed |
| [GHSA-mq26-g339-26xf](https://github.com/advisories/GHSA-mq26-g339-26xf) | Medium | `pip` | 23.0.1 | python | 23.3 | fixed |
| [GHSA-4xh5-x5gv-qwph](https://github.com/advisories/GHSA-4xh5-x5gv-qwph) | Medium | `pip` | 23.0.1 | python | 25.3 | fixed |
| [GHSA-pwgv-4x5q-6m9f](https://github.com/advisories/GHSA-pwgv-4x5q-6m9f) | High | `sqlparse` | 0.5.5 | python | 0.6.0 | fixed |
| [CVE-2026-19672](https://nvd.nist.gov/vuln/detail/CVE-2026-19672) | Medium | `python` | 3.8.17 | binary | 3.10.22, 3.11.17, 3.12.15, 3.13.16, 3.14.8, 3.15.0rc2 | fixed |
| [CVE-2026-15806](https://nvd.nist.gov/vuln/detail/CVE-2026-15806) | Medium | `python` | 3.8.17 | binary | 3.10.22, 3.11.17, 3.12.15, 3.13.16, 3.14.8, 3.15.0rc2 | fixed |
| [CVE-2026-0672](https://nvd.nist.gov/vuln/detail/CVE-2026-0672) | Medium | `python` | 3.8.17 | binary | 3.10.20, 3.11.15, 3.12.13, 3.13.12, 3.14.3, 3.15.0a6 | fixed |
| [GHSA-cpwx-vrp4-4pq7](https://github.com/advisories/GHSA-cpwx-vrp4-4pq7) | Medium | `jinja2` | 2.10 | python | 3.1.6 | fixed |
| [CVE-2024-11168](https://nvd.nist.gov/vuln/detail/CVE-2024-11168) | Low | `python` | 3.8.17 | binary | 3.9.21, 3.10.16, 3.11.4, 3.12.0b1 | fixed |
| [GHSA-8rrh-rw8j-w5fx](https://github.com/advisories/GHSA-8rrh-rw8j-w5fx) | High | `wheel` | 0.40.0 | python | 0.46.2 | fixed |
| [GHSA-pq67-6m6q-mj2v](https://github.com/advisories/GHSA-pq67-6m6q-mj2v) | Medium | `urllib3` | 1.23 | python | 2.5.0 | fixed |
| [GHSA-prg7-hcfm-mfcr](https://github.com/advisories/GHSA-prg7-hcfm-mfcr) | High | `sqlparse` | 0.5.5 | python | 0.6.0 | fixed |
| [CVE-2026-8328](https://nvd.nist.gov/vuln/detail/CVE-2026-8328) | Medium | `python` | 3.8.17 | binary | 3.10.21, 3.11.16, 3.12.14, 3.13.14, 3.14.6, 3.15.0b2 | fixed |
| [CVE-2023-6597](https://nvd.nist.gov/vuln/detail/CVE-2023-6597) | High | `python` | 3.8.17 | binary | 3.8.19, 3.9.19, 3.10.14, 3.11.8, 3.12.1, 3.13.0a3 | fixed |
| [CVE-2025-8291](https://nvd.nist.gov/vuln/detail/CVE-2025-8291) | Medium | `python` | 3.8.17 | binary | 3.9.24, 3.10.19, 3.11.14, 3.12.12, 3.13.10, 3.14.1 | fixed |
| [CVE-2025-15366](https://nvd.nist.gov/vuln/detail/CVE-2025-15366) | Medium | `python` | 3.8.17 | binary | 3.13.15, 3.14.7, 3.15.0a6 | fixed |
| [CVE-2022-3821](https://security-tracker.debian.org/tracker/CVE-2022-3821) | Medium | `libsystemd0` | 241-7~deb10u9 | deb | 241-7~deb10u10 | fixed |
| [CVE-2022-3821](https://security-tracker.debian.org/tracker/CVE-2022-3821) | Medium | `libudev1` | 241-7~deb10u9 | deb | 241-7~deb10u10 | fixed |
| [CVE-2019-18276](https://security-tracker.debian.org/tracker/CVE-2019-18276) | Negligible | `bash` | 5.0-4 | deb |  | not-fixed |
| [CVE-2026-4786](https://nvd.nist.gov/vuln/detail/CVE-2026-4786) | High | `python` | 3.8.17 | binary | 3.10.21, 3.11.16, 3.12.14, 3.13.14, 3.14.5rc1, 3.15.0b1 | fixed |
| [GHSA-65pc-fj4g-8rjx](https://github.com/advisories/GHSA-65pc-fj4g-8rjx) | Medium | `idna` | 2.7 | python | 3.15 | fixed |
| [GHSA-f2ff-p2ww-7p4p](https://github.com/advisories/GHSA-f2ff-p2ww-7p4p) | High | `sqlparse` | 0.5.5 | python | 0.6.0 | fixed |
| [CVE-2025-15367](https://nvd.nist.gov/vuln/detail/CVE-2025-15367) | Medium | `python` | 3.8.17 | binary | 3.15.0a6 | fixed |
| [CVE-2005-2541](https://security-tracker.debian.org/tracker/CVE-2005-2541) | Negligible | `tar` | 1.30+dfsg-6 | deb |  | not-fixed |
| [CVE-2021-36690](https://security-tracker.debian.org/tracker/CVE-2021-36690) | Negligible | `libsqlite3-0` | 3.27.2-3+deb10u2 | deb |  | not-fixed |
| [CVE-2026-12345](https://nvd.nist.gov/vuln/detail/CVE-2026-12345) | Medium | `python` | 3.8.17 | binary | 3.12.15, 3.13.18, 3.14.9, 3.15.0rc3 | fixed |
| [CVE-2024-0450](https://nvd.nist.gov/vuln/detail/CVE-2024-0450) | Medium | `python` | 3.8.17 | binary | 3.8.19, 3.9.19, 3.10.14, 3.11.8, 3.12.2, 3.13.0a3 | fixed |
| [GHSA-9wx4-h78v-vm56](https://github.com/advisories/GHSA-9wx4-h78v-vm56) | Medium | `requests` | 2.19.0 | python | 2.32.0 | fixed |
| [GHSA-crhf-3pfg-w68w](https://github.com/advisories/GHSA-crhf-3pfg-w68w) | Medium | `django` | 3.2 | python | 5.2.16 | fixed |
| [GHSA-wf93-45jw-7689](https://github.com/advisories/GHSA-wf93-45jw-7689) | Medium | `pip` | 23.0.1 | python | 26.1.2 | fixed |
| [CVE-2025-1795](https://nvd.nist.gov/vuln/detail/CVE-2025-1795) | Low | `python` | 3.8.17 | binary | 3.9.23, 3.10.17, 3.11.9, 3.12.3, 3.13.0a5 | fixed |
| [CVE-2019-19244](https://security-tracker.debian.org/tracker/CVE-2019-19244) | Negligible | `libsqlite3-0` | 3.27.2-3+deb10u2 | deb |  | not-fixed |
| [CVE-2019-1010022](https://security-tracker.debian.org/tracker/CVE-2019-1010022) | Negligible | `libc-bin` | 2.28-10+deb10u2 | deb |  | not-fixed |
| [CVE-2019-1010022](https://security-tracker.debian.org/tracker/CVE-2019-1010022) | Negligible | `libc6` | 2.28-10+deb10u2 | deb |  | not-fixed |
| [CVE-2019-1010024](https://security-tracker.debian.org/tracker/CVE-2019-1010024) | Negligible | `libc-bin` | 2.28-10+deb10u2 | deb |  | not-fixed |
| [CVE-2019-1010024](https://security-tracker.debian.org/tracker/CVE-2019-1010024) | Negligible | `libc6` | 2.28-10+deb10u2 | deb |  | not-fixed |
| [CVE-2023-39804](https://security-tracker.debian.org/tracker/CVE-2023-39804) | Medium | `tar` | 1.30+dfsg-6 | deb | 1.30+dfsg-6+deb10u1 | fixed |
| [CVE-2019-9923](https://security-tracker.debian.org/tracker/CVE-2019-9923) | Negligible | `tar` | 1.30+dfsg-6 | deb |  | not-fixed |
| [CVE-2026-4519](https://nvd.nist.gov/vuln/detail/CVE-2026-4519) | Low | `python` | 3.8.17 | binary | 3.10.21, 3.11.16, 3.12.14, 3.13.13, 3.14.4, 3.15.0a8 | fixed |
| [GHSA-qwm4-qh6w-59xr](https://github.com/advisories/GHSA-qwm4-qh6w-59xr) | Medium | `pip` | 23.0.1 | python | 26.2.0 | fixed |
| [CVE-2017-11164](https://security-tracker.debian.org/tracker/CVE-2017-11164) | Negligible | `libpcre3` | 2:8.39-12 | deb |  | not-fixed |
| [CVE-2019-1010023](https://security-tracker.debian.org/tracker/CVE-2019-1010023) | Negligible | `libc-bin` | 2.28-10+deb10u2 | deb |  | not-fixed |
| [CVE-2019-1010023](https://security-tracker.debian.org/tracker/CVE-2019-1010023) | Negligible | `libc6` | 2.28-10+deb10u2 | deb |  | not-fixed |
| [CVE-2019-9893](https://security-tracker.debian.org/tracker/CVE-2019-9893) | Negligible | `libseccomp2` | 2.3.3-4 | deb |  | not-fixed |
| [CVE-2026-15310](https://nvd.nist.gov/vuln/detail/CVE-2026-15310) | Low | `python` | 3.8.17 | binary | 3.10.22, 3.11.17, 3.12.15, 3.13.16, 3.14.8, 3.15.0rc2 | fixed |
| [CVE-2026-82049](https://nvd.nist.gov/vuln/detail/CVE-2026-82049) | High | `python` | 3.8.17 | binary | 3.10.22, 3.11.17, 3.12.15, 3.13.16, 3.14.0b1 | fixed |
| [CVE-2026-114583](https://nvd.nist.gov/vuln/detail/CVE-2026-114583) | Medium | `python` | 3.8.17 | binary | 3.11.18, 3.12.16, 3.13.18, 3.14.10, 3.15.2, 3.16.0 | fixed |
| [CVE-2026-124249](https://nvd.nist.gov/vuln/detail/CVE-2026-124249) | Medium | `python` | 3.8.17 | binary | 3.16.0a2 | fixed |
| [GHSA-gc5v-m9x4-r6x2](https://github.com/advisories/GHSA-gc5v-m9x4-r6x2) | Medium | `requests` | 2.19.0 | python | 2.33.0 | fixed |
| [CVE-2019-20838](https://security-tracker.debian.org/tracker/CVE-2019-20838) | Negligible | `libpcre3` | 2:8.39-12 | deb |  | not-fixed |
| [CVE-2026-116566](https://nvd.nist.gov/vuln/detail/CVE-2026-116566) | Medium | `python` | 3.8.17 | binary | 3.16.0 | fixed |
| [CVE-2010-4756](https://security-tracker.debian.org/tracker/CVE-2010-4756) | Negligible | `libc-bin` | 2.28-10+deb10u2 | deb |  | not-fixed |
| [CVE-2010-4756](https://security-tracker.debian.org/tracker/CVE-2010-4756) | Negligible | `libc6` | 2.28-10+deb10u2 | deb |  | not-fixed |
| [CVE-2017-7246](https://security-tracker.debian.org/tracker/CVE-2017-7246) | Negligible | `libpcre3` | 2:8.39-12 | deb |  | not-fixed |
| [CVE-2019-1010025](https://security-tracker.debian.org/tracker/CVE-2019-1010025) | Negligible | `libc-bin` | 2.28-10+deb10u2 | deb |  | not-fixed |
| [CVE-2019-1010025](https://security-tracker.debian.org/tracker/CVE-2019-1010025) | Negligible | `libc6` | 2.28-10+deb10u2 | deb |  | not-fixed |
| [CVE-2025-4516](https://nvd.nist.gov/vuln/detail/CVE-2025-4516) | Medium | `python` | 3.8.17 | binary | 3.9.23, 3.10.18, 3.11.13, 3.12.11, 3.13.4, 3.14.0b2 | fixed |
| [CVE-2019-9192](https://security-tracker.debian.org/tracker/CVE-2019-9192) | Negligible | `libc-bin` | 2.28-10+deb10u2 | deb |  | not-fixed |
| [CVE-2019-9192](https://security-tracker.debian.org/tracker/CVE-2019-9192) | Negligible | `libc6` | 2.28-10+deb10u2 | deb |  | not-fixed |
| [CVE-2026-4360](https://nvd.nist.gov/vuln/detail/CVE-2026-4360) | Medium | `python` | 3.8.17 | binary | 3.10.21, 3.11.16, 3.12.14, 3.13.15, 3.14.7, 3.15.0b4 | fixed |
| [CVE-2017-7245](https://security-tracker.debian.org/tracker/CVE-2017-7245) | Negligible | `libpcre3` | 2:8.39-12 | deb |  | not-fixed |
| [CVE-2026-6019](https://nvd.nist.gov/vuln/detail/CVE-2026-6019) | Medium | `python` | 3.8.17 | binary | 3.13.14, 3.14.5rc1, 3.15.0b1 | fixed |
| [CVE-2026-115559](https://nvd.nist.gov/vuln/detail/CVE-2026-115559) | Medium | `python` | 3.8.17 | binary | 3.16.0 | fixed |
| [CVE-2026-2297](https://nvd.nist.gov/vuln/detail/CVE-2026-2297) | Medium | `python` | 3.8.17 | binary | 3.10.21, 3.11.16, 3.12.14, 3.13.13, 3.14.4, 3.15.0a7 | fixed |
| [CVE-2026-3446](https://nvd.nist.gov/vuln/detail/CVE-2026-3446) | Medium | `python` | 3.8.17 | binary | 3.13.13, 3.14.4, 3.15.0a8 | fixed |
| [GHSA-8qcx-xf44-272x](https://github.com/advisories/GHSA-8qcx-xf44-272x) | Medium | `django` | 3.2 | python | 5.2.16 | fixed |
| [GHSA-6vgw-5pg2-w6jp](https://github.com/advisories/GHSA-6vgw-5pg2-w6jp) | Low | `pip` | 23.0.1 | python | 26.0 | fixed |
| [CVE-2025-13837](https://nvd.nist.gov/vuln/detail/CVE-2025-13837) | Medium | `python` | 3.8.17 | binary | 3.10.20, 3.11.15, 3.12.13, 3.13.10, 3.14.1, 3.15.0a3 | fixed |
| [GHSA-923m-gv2p-w5qp](https://github.com/advisories/GHSA-923m-gv2p-w5qp) | Low | `django` | 3.2 | python | 5.2.15 | fixed |
| [GHSA-3h9f-r86x-qvjx](https://github.com/advisories/GHSA-3h9f-r86x-qvjx) | Low | `django` | 3.2 | python | 5.2.16 | fixed |
| [CVE-2024-28757](https://security-tracker.debian.org/tracker/CVE-2024-28757) | Negligible | `libexpat1` | 2.2.6-2+deb10u6 | deb |  | not-fixed |
| [CVE-2026-16052](https://nvd.nist.gov/vuln/detail/CVE-2026-16052) | Low | `python` | 3.8.17 | binary | 3.16.0 | fixed |
| [CVE-2018-1000654](https://security-tracker.debian.org/tracker/CVE-2018-1000654) | Negligible | `libtasn1-6` | 4.13-3+deb10u1 | deb |  | not-fixed |
| [CVE-2026-103995](https://nvd.nist.gov/vuln/detail/CVE-2026-103995) | Low | `python` | 3.8.17 | binary | 3.16.0 | fixed |
| [GHSA-cfqr-cjx5-5jcm](https://github.com/advisories/GHSA-cfqr-cjx5-5jcm) | Medium | `sqlparse` | 0.5.5 | python | 0.6.0 | fixed |
| [CVE-2018-6829](https://security-tracker.debian.org/tracker/CVE-2018-6829) | Negligible | `libgcrypt20` | 1.8.4-5+deb10u1 | deb |  | not-fixed |
| [CVE-2026-6879](https://nvd.nist.gov/vuln/detail/CVE-2026-6879) | Low | `python` | 3.8.17 | binary | 3.10.21, 3.11.16, 3.12.14, 3.13.15, 3.14.7, 3.15.0rc1 | fixed |
| [CVE-2023-31486](https://security-tracker.debian.org/tracker/CVE-2023-31486) | Negligible | `perl-base` | 5.28.1-6+deb10u1 | deb |  | not-fixed |
| [CVE-2026-115791](https://nvd.nist.gov/vuln/detail/CVE-2026-115791) | Medium | `python` | 3.8.17 | binary | 3.16.0 | fixed |
| [CVE-2021-45346](https://security-tracker.debian.org/tracker/CVE-2021-45346) | Negligible | `libsqlite3-0` | 3.27.2-3+deb10u2 | deb |  | not-fixed |
| [GHSA-8cjm-8mp7-r2xf](https://github.com/advisories/GHSA-8cjm-8mp7-r2xf) | Low | `django` | 3.2 | python | 5.2.15 | fixed |
| [CVE-2022-48303](https://security-tracker.debian.org/tracker/CVE-2022-48303) | Negligible | `tar` | 1.30+dfsg-6 | deb |  | not-fixed |
| [CVE-2026-12003](https://nvd.nist.gov/vuln/detail/CVE-2026-12003) | Medium | `python` | 3.8.17 | binary | 3.11.16, 3.12.14, 3.13.15, 3.14.7, 3.15.0b3 | fixed |
| [GHSA-3496-9g83-7v6x](https://github.com/advisories/GHSA-3496-9g83-7v6x) | Medium | `sqlparse` | 0.5.5 | python | 0.6.0 | fixed |
| [CVE-2020-13529](https://security-tracker.debian.org/tracker/CVE-2020-13529) | Negligible | `libsystemd0` | 241-7~deb10u9 | deb |  | not-fixed |
| [CVE-2020-13529](https://security-tracker.debian.org/tracker/CVE-2020-13529) | Negligible | `libudev1` | 241-7~deb10u9 | deb |  | not-fixed |
| [GHSA-h7pc-vwp9-298g](https://github.com/advisories/GHSA-h7pc-vwp9-298g) | Low | `django` | 3.2 | python | 5.2.15 | fixed |
| [GHSA-jp4c-xjxw-mgf9](https://github.com/advisories/GHSA-jp4c-xjxw-mgf9) | Medium | `pip` | 23.0.1 | python | 26.1 | fixed |
| [GHSA-58qw-9mgm-455v](https://github.com/advisories/GHSA-58qw-9mgm-455v) | Medium | `pip` | 23.0.1 | python | 26.1 | fixed |
| [CVE-2025-6075](https://nvd.nist.gov/vuln/detail/CVE-2025-6075) | Medium | `python` | 3.8.17 | binary | 3.9.25, 3.10.20, 3.11.15, 3.12.13, 3.13.10, 3.14.1, 3.15.0a2 | fixed |
| [CVE-2026-0864](https://nvd.nist.gov/vuln/detail/CVE-2026-0864) | Medium | `python` | 3.8.17 | binary | 3.10.21, 3.11.16, 3.12.14, 3.13.15, 3.14.7, 3.15.0b4 | fixed |
| [CVE-2011-3374](https://security-tracker.debian.org/tracker/CVE-2011-3374) | Negligible | `apt` | 1.8.2.3 | deb |  | not-fixed |
| [CVE-2011-3374](https://security-tracker.debian.org/tracker/CVE-2011-3374) | Negligible | `libapt-pkg5.0` | 1.8.2.3 | deb |  | not-fixed |
| [CVE-2021-20193](https://security-tracker.debian.org/tracker/CVE-2021-20193) | Negligible | `tar` | 1.30+dfsg-6 | deb |  | not-fixed |
| [CVE-2025-13462](https://nvd.nist.gov/vuln/detail/CVE-2025-13462) | Low | `python` | 3.8.17 | binary | 3.10.21, 3.11.16, 3.12.14, 3.13.13, 3.14.4, 3.15.0a8 | fixed |
| [CVE-2007-5686](https://security-tracker.debian.org/tracker/CVE-2007-5686) | Negligible | `login` | 1:4.5-1.1 | deb |  | not-fixed |
| [CVE-2007-5686](https://security-tracker.debian.org/tracker/CVE-2007-5686) | Negligible | `passwd` | 1:4.5-1.1 | deb |  | not-fixed |
| [CVE-2026-18503](https://nvd.nist.gov/vuln/detail/CVE-2026-18503) | Low | `python` | 3.8.17 | binary | 3.10.21, 3.11.16, 3.12.14, 3.13.15, 3.14.7, 3.15.0rc1 | fixed |
| [CVE-2017-16231](https://security-tracker.debian.org/tracker/CVE-2017-16231) | Negligible | `libpcre3` | 2:8.39-12 | deb |  | not-fixed |
| [CVE-2011-4116](https://security-tracker.debian.org/tracker/CVE-2011-4116) | Negligible | `perl-base` | 5.28.1-6+deb10u1 | deb |  | not-fixed |
| [CVE-2019-19882](https://security-tracker.debian.org/tracker/CVE-2019-19882) | Negligible | `login` | 1:4.5-1.1 | deb |  | not-fixed |
| [CVE-2019-19882](https://security-tracker.debian.org/tracker/CVE-2019-19882) | Negligible | `passwd` | 1:4.5-1.1 | deb |  | not-fixed |
| [CVE-2013-4392](https://security-tracker.debian.org/tracker/CVE-2013-4392) | Negligible | `libsystemd0` | 241-7~deb10u9 | deb |  | not-fixed |
| [CVE-2013-4392](https://security-tracker.debian.org/tracker/CVE-2013-4392) | Negligible | `libudev1` | 241-7~deb10u9 | deb |  | not-fixed |
| [CVE-2022-0563](https://security-tracker.debian.org/tracker/CVE-2022-0563) | Negligible | `bsdutils` | 1:2.33.1-0.1 | deb |  | not-fixed |
| [CVE-2022-0563](https://security-tracker.debian.org/tracker/CVE-2022-0563) | Negligible | `fdisk` | 2.33.1-0.1 | deb |  | not-fixed |
| [CVE-2022-0563](https://security-tracker.debian.org/tracker/CVE-2022-0563) | Negligible | `libblkid1` | 2.33.1-0.1 | deb |  | not-fixed |
| [CVE-2022-0563](https://security-tracker.debian.org/tracker/CVE-2022-0563) | Negligible | `libfdisk1` | 2.33.1-0.1 | deb |  | not-fixed |
| [CVE-2022-0563](https://security-tracker.debian.org/tracker/CVE-2022-0563) | Negligible | `libmount1` | 2.33.1-0.1 | deb |  | not-fixed |
| [CVE-2022-0563](https://security-tracker.debian.org/tracker/CVE-2022-0563) | Negligible | `libsmartcols1` | 2.33.1-0.1 | deb |  | not-fixed |
| [CVE-2022-0563](https://security-tracker.debian.org/tracker/CVE-2022-0563) | Negligible | `libuuid1` | 2.33.1-0.1 | deb |  | not-fixed |
| [CVE-2022-0563](https://security-tracker.debian.org/tracker/CVE-2022-0563) | Negligible | `mount` | 2.33.1-0.1 | deb |  | not-fixed |
| [CVE-2022-0563](https://security-tracker.debian.org/tracker/CVE-2022-0563) | Negligible | `util-linux` | 2.33.1-0.1 | deb |  | not-fixed |
| [CVE-2019-20386](https://security-tracker.debian.org/tracker/CVE-2019-20386) | Negligible | `libsystemd0` | 241-7~deb10u9 | deb |  | not-fixed |
| [CVE-2019-20386](https://security-tracker.debian.org/tracker/CVE-2019-20386) | Negligible | `libudev1` | 241-7~deb10u9 | deb |  | not-fixed |
| [CVE-2023-52426](https://security-tracker.debian.org/tracker/CVE-2023-52426) | Negligible | `libexpat1` | 2.2.6-2+deb10u6 | deb |  | not-fixed |
| [CVE-2023-31439](https://security-tracker.debian.org/tracker/CVE-2023-31439) | Negligible | `libsystemd0` | 241-7~deb10u9 | deb |  | not-fixed |
| [CVE-2023-31439](https://security-tracker.debian.org/tracker/CVE-2023-31439) | Negligible | `libudev1` | 241-7~deb10u9 | deb |  | not-fixed |
| [CVE-2017-18018](https://security-tracker.debian.org/tracker/CVE-2017-18018) | Negligible | `coreutils` | 8.30-3 | deb |  | not-fixed |
| [CVE-2023-31437](https://security-tracker.debian.org/tracker/CVE-2023-31437) | Negligible | `libsystemd0` | 241-7~deb10u9 | deb |  | not-fixed |
| [CVE-2023-31437](https://security-tracker.debian.org/tracker/CVE-2023-31437) | Negligible | `libudev1` | 241-7~deb10u9 | deb |  | not-fixed |
| [CVE-2023-31438](https://security-tracker.debian.org/tracker/CVE-2023-31438) | Negligible | `libsystemd0` | 241-7~deb10u9 | deb |  | not-fixed |
| [CVE-2023-31438](https://security-tracker.debian.org/tracker/CVE-2023-31438) | Negligible | `libudev1` | 241-7~deb10u9 | deb |  | not-fixed |
| [CVE-2013-4235](https://security-tracker.debian.org/tracker/CVE-2013-4235) | Negligible | `login` | 1:4.5-1.1 | deb |  | not-fixed |
| [CVE-2013-4235](https://security-tracker.debian.org/tracker/CVE-2013-4235) | Negligible | `passwd` | 1:4.5-1.1 | deb |  | not-fixed |
| [CVE-2022-3219](https://security-tracker.debian.org/tracker/CVE-2022-3219) | Negligible | `gpgv` | 2.2.12-1+deb10u2 | deb |  | not-fixed |
| [CVE-2026-19552](https://nvd.nist.gov/vuln/detail/CVE-2026-19552) | Negligible | `python` | 3.8.17 | binary | 3.16.0a2 | fixed |
| [CVE-2026-3479](https://nvd.nist.gov/vuln/detail/CVE-2026-3479) | Negligible | `python` | 3.8.17 | binary | 3.13.13, 3.14.4, 3.15.0a8 | fixed |
| [GHSA-xmj3-9gf7-h52w](https://github.com/advisories/GHSA-xmj3-9gf7-h52w) | Low | `setuptools` | 57.5.0 | python | 84.1.0 | fixed |

## Suprimidos

| Vulnerabilidad | Paquete |
|---|---|
| CVE-2016-2781 | `coreutils@8.30-3` |
| CVE-2018-12886 | `gcc-8-base@8.3.0-6` |
| CVE-2018-12886 | `libgcc1@1:8.3.0-6` |
| CVE-2018-12886 | `libstdc++6@8.3.0-6` |
| CVE-2018-7169 | `login@1:4.5-1.1` |
| CVE-2018-7169 | `passwd@1:4.5-1.1` |
| CVE-2019-12290 | `libidn2-0@2.0.5-1+deb10u1` |
| CVE-2019-13627 | `libgcrypt20@1.8.4-5+deb10u1` |
| CVE-2019-14855 | `gpgv@2.2.12-1+deb10u2` |
| CVE-2019-15847 | `gcc-8-base@8.3.0-6` |
| CVE-2019-15847 | `libgcc1@1:8.3.0-6` |
| CVE-2019-15847 | `libstdc++6@8.3.0-6` |
| CVE-2019-17543 | `liblz4-1@1.8.3-1+deb10u1` |
| CVE-2019-19603 | `libsqlite3-0@3.27.2-3+deb10u2` |
| CVE-2019-19645 | `libsqlite3-0@3.27.2-3+deb10u2` |
| CVE-2019-19924 | `libsqlite3-0@3.27.2-3+deb10u2` |
| CVE-2019-3843 | `libsystemd0@241-7~deb10u9` |
| CVE-2019-3843 | `libudev1@241-7~deb10u9` |
| CVE-2019-3844 | `libsystemd0@241-7~deb10u9` |
| CVE-2019-3844 | `libudev1@241-7~deb10u9` |
| CVE-2019-8457 | `libdb5.3@5.3.28+dfsg1-0.5` |
| CVE-2020-13631 | `libsqlite3-0@3.27.2-3+deb10u2` |
| CVE-2020-14155 | `libpcre3@2:8.39-12` |
| CVE-2020-16156 | `perl-base@5.28.1-6+deb10u1` |
| CVE-2020-1751 | `libc-bin@2.28-10+deb10u2` |
| CVE-2020-1751 | `libc6@2.28-10+deb10u2` |
| CVE-2021-31239 | `libsqlite3-0@3.27.2-3+deb10u2` |
| CVE-2021-33560 | `libgcrypt20@1.8.4-5+deb10u1` |
| CVE-2021-36084 | `libsepol1@2.8-1` |
| CVE-2021-36085 | `libsepol1@2.8-1` |
| CVE-2021-36086 | `libsepol1@2.8-1` |
| CVE-2021-36087 | `libsepol1@2.8-1` |
| CVE-2021-3997 | `libsystemd0@241-7~deb10u9` |
| CVE-2021-3997 | `libudev1@241-7~deb10u9` |
| CVE-2022-1304 | `e2fsprogs@1.44.5-1+deb10u3` |
| CVE-2022-1304 | `libcom-err2@1.44.5-1+deb10u3` |
| CVE-2022-1304 | `libext2fs2@1.44.5-1+deb10u3` |
| CVE-2022-1304 | `libss2@1.44.5-1+deb10u3` |
| CVE-2022-4415 | `libsystemd0@241-7~deb10u9` |
| CVE-2022-4415 | `libudev1@241-7~deb10u9` |
| CVE-2023-29383 | `login@1:4.5-1.1` |
| CVE-2023-29383 | `passwd@1:4.5-1.1` |
| CVE-2023-31484 | `perl-base@5.28.1-6+deb10u1` |
| CVE-2023-4039 | `gcc-8-base@8.3.0-6` |
| CVE-2023-4039 | `libgcc1@1:8.3.0-6` |
| CVE-2023-4039 | `libstdc++6@8.3.0-6` |
| CVE-2023-45918 | `libncursesw6@6.1+20181013-2+deb10u3` |
| CVE-2023-45918 | `libtinfo6@6.1+20181013-2+deb10u3` |
| CVE-2023-45918 | `ncurses-base@6.1+20181013-2+deb10u3` |
| CVE-2023-45918 | `ncurses-bin@6.1+20181013-2+deb10u3` |
| CVE-2023-4641 | `login@1:4.5-1.1` |
| CVE-2023-4641 | `passwd@1:4.5-1.1` |
| CVE-2023-4806 | `libc-bin@2.28-10+deb10u2` |
| CVE-2023-4806 | `libc6@2.28-10+deb10u2` |
| CVE-2023-4813 | `libc-bin@2.28-10+deb10u2` |
| CVE-2023-4813 | `libc6@2.28-10+deb10u2` |
| CVE-2023-50387 | `libsystemd0@241-7~deb10u9` |
| CVE-2023-50387 | `libudev1@241-7~deb10u9` |
| CVE-2023-50495 | `libncursesw6@6.1+20181013-2+deb10u3` |
| CVE-2023-50495 | `libtinfo6@6.1+20181013-2+deb10u3` |
| CVE-2023-50495 | `ncurses-base@6.1+20181013-2+deb10u3` |
| CVE-2023-50495 | `ncurses-bin@6.1+20181013-2+deb10u3` |
| CVE-2023-50868 | `libsystemd0@241-7~deb10u9` |
| CVE-2023-50868 | `libudev1@241-7~deb10u9` |
| CVE-2023-5678 | `libssl1.1@1.1.1n-0+deb10u5` |
| CVE-2023-5678 | `openssl@1.1.1n-0+deb10u5` |
| CVE-2023-7008 | `libsystemd0@241-7~deb10u9` |
| CVE-2023-7008 | `libudev1@241-7~deb10u9` |
| CVE-2023-7104 | `libsqlite3-0@3.27.2-3+deb10u2` |
| CVE-2024-0727 | `libssl1.1@1.1.1n-0+deb10u5` |
| CVE-2024-0727 | `openssl@1.1.1n-0+deb10u5` |
| CVE-2024-2236 | `libgcrypt20@1.8.4-5+deb10u1` |
| CVE-2024-22365 | `libpam-modules@1.3.1-5` |
| CVE-2024-22365 | `libpam-modules-bin@1.3.1-5` |
| CVE-2024-22365 | `libpam-runtime@1.3.1-5` |
| CVE-2024-22365 | `libpam0g@1.3.1-5` |
| CVE-2024-2511 | `libssl1.1@1.1.1n-0+deb10u5` |
| CVE-2024-2511 | `openssl@1.1.1n-0+deb10u5` |
| CVE-2024-4741 | `libssl1.1@1.1.1n-0+deb10u5` |
| CVE-2024-4741 | `openssl@1.1.1n-0+deb10u5` |
