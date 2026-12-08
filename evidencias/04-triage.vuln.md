# Informe de triage — `03-grype.vuln.json`

```
Hallazgos únicos (CVE+paquete+versión): 294
Por prioridad: P1=16 (72 h) · P2=66 (15 días) · P3=115 (30 días) · P4=97 (backlog)
Por severidad: Critical=13 · High=75 · Medium=111 · Low=24 · Negligible=71
En CISA KEV: 2 · Con fix: 216 · Baja confianza (solo CPE): 81
Actualizar primero: python@3.8.17 (26), django@3.2 (23), urllib3@1.23 (6), log4j-core@2.14.1 (4), setuptools@57.5.0 (3)
```

| Prioridad | SLA | Vulnerabilidad | Severidad | EPSS | KEV | Paquete | Fix | Motivo |
|---|---|---|---|---|---|---|---|---|
| **P1** | 72 h | GHSA-jfh8-c2jp-5v3q | Critical | 100.0% | ✔ | `log4j-core@2.14.1` (java-archive) | 2.15.0 | CISA KEV: explotación activa confirmada |
| **P1** | 72 h | GHSA-7rjr-3q55-vv33 | Critical | 100.0% | ✔ | `log4j-core@2.14.1` (java-archive) | 2.16.0 | CISA KEV: explotación activa confirmada |
| **P1** | 72 h | GHSA-p6xc-xr62-6r2g | High | 100.0% |  | `log4j-core@2.14.1` (java-archive) | 2.17.0 | EPSS 100.0% (≥ 10%) con fix |
| **P1** | 72 h | GHSA-8489-44mv-ggj8 | Medium | 97.9% |  | `log4j-core@2.14.1` (java-archive) | 2.17.1 | EPSS 97.9% (≥ 10%) con fix |
| **P1** | 72 h | CVE-2024-2961 | High | 88.3% |  | `libc-bin@2.28-10+deb10u2` (deb) | 2.28-10+deb10u3 | EPSS 88.3% (≥ 10%) con fix |
| **P1** | 72 h | CVE-2024-2961 | High | 88.3% |  | `libc6@2.28-10+deb10u2` (deb) | 2.28-10+deb10u3 | EPSS 88.3% (≥ 10%) con fix |
| **P1** | 72 h | GHSA-p64x-8rxx-wf6q | Critical | 73.6% |  | `django@3.2` (python) | 3.2.14 | EPSS 73.6% (≥ 10%) con fix |
| **P1** | 72 h | GHSA-2hrw-hx67-34x6 | High | 62.6% |  | `django@3.2` (python) | 3.2.18 | EPSS 62.6% (≥ 10%) con fix |
| **P1** | 72 h | GHSA-6cw3-g6wv-c2xv | High | 53.8% |  | `django@3.2` (python) | 3.2.12 | EPSS 53.8% (≥ 10%) con fix |
| **P1** | 72 h | GHSA-qmf9-6jqf-j8fq | High | 53.4% |  | `django@3.2` (python) | 3.2.23 | EPSS 53.4% (≥ 10%) con fix |
| **P1** | 72 h | GHSA-q2jf-h9jm-m7p4 | High | 47.4% |  | `django@3.2` (python) | 3.2.17 | EPSS 47.4% (≥ 10%) con fix |
| **P1** | 72 h | GHSA-xpfp-f569-q3p2 | Critical | 44.4% |  | `django@3.2` (python) | 3.2.5 | EPSS 44.4% (≥ 10%) con fix |
| **P1** | 72 h | CVE-2025-57833 | High | 23.7% |  | `django@3.2` (python) | 4.2.24, 5.1.12, 5.2.6 | EPSS 23.7% (≥ 10%) con fix |
| **P1** | 72 h | GHSA-6w2r-r2m5-xq5w | High | 23.7% |  | `django@3.2` (python) | 4.2.24 | EPSS 23.7% (≥ 10%) con fix |
| **P1** | 72 h | GHSA-frmv-pr5f-9mcr | Critical | 19.5% |  | `django@3.2` (python) | 4.2.26 | EPSS 19.5% (≥ 10%) con fix |
| **P1** | 72 h | GHSA-2gwj-7jmv-h26r | Critical | 18.7% |  | `django@3.2` (python) | 3.2.13 | EPSS 18.7% (≥ 10%) con fix |
| **P2** | 15 días | GHSA-x84v-xcm2-53pg | High | 6.9% |  | `requests@2.19.0` (python) | 2.20.0 | High con fix disponible |
| **P2** | 15 días | GHSA-8q59-q68h-6hv4 | Critical | 6.2% |  | `pyyaml@5.3` (python) | 5.4 | Critical con fix disponible |
| **P2** | 15 días | GHSA-p99v-5w3c-jqq9 | High | 5.3% |  | `django@3.2` (python) | 3.2.4 | High con fix disponible |
| **P2** | 15 días | GHSA-rxjp-mfm9-w4wr | High | 4.7% |  | `django@3.2` (python) | 3.2.1 | High con fix disponible |
| **P2** | 15 días | GHSA-6757-jp84-gxfx | Critical | 4.7% |  | `pyyaml@5.3` (python) | 5.3.1 | Critical con fix disponible |
| **P2** | 15 días | GHSA-qrw5-5h28-6cmg | High | 3.8% |  | `django@3.2` (python) | 3.2.16 | High con fix disponible |
| **P2** | 15 días | GHSA-462w-v97r-4m45 | High | 3.6% |  | `jinja2@2.10` (python) | 2.10.1 | High con fix disponible |
| **P2** | 15 días | CVE-2021-39537 | High | 3.2% |  | `libncursesw6@6.1+20181013-2+deb10u3` (deb) | 6.1+20181013-2+deb10u5 | High con fix disponible |
| **P2** | 15 días | CVE-2021-39537 | High | 3.2% |  | `libtinfo6@6.1+20181013-2+deb10u3` (deb) | 6.1+20181013-2+deb10u5 | High con fix disponible |
| **P2** | 15 días | CVE-2021-39537 | High | 3.2% |  | `ncurses-base@6.1+20181013-2+deb10u3` (deb) | 6.1+20181013-2+deb10u5 | High con fix disponible |
| **P2** | 15 días | CVE-2021-39537 | High | 3.2% |  | `ncurses-bin@6.1+20181013-2+deb10u3` (deb) | 6.1+20181013-2+deb10u5 | High con fix disponible |
| **P2** | 15 días | GHSA-jh3w-4vvf-mjgr | High | 3.0% |  | `django@3.2` (python) | 3.2.20 | High con fix disponible |
| **P2** | 15 días | GHSA-w24h-v9qh-8gxj | Critical | 2.9% |  | `django@3.2` (python) | 3.2.13 | Critical con fix disponible |
| **P2** | 15 días | GHSA-38jv-5279-wg99 | High | 2.9% |  | `urllib3@1.23` (python) | 2.6.3 | High con fix disponible |
| **P2** | 15 días | GHSA-mh33-7rrq-662w | High | 2.9% |  | `urllib3@1.23` (python) | 1.24.2 | High con fix disponible |
| **P2** | 15 días | GHSA-r9hx-vwmv-q579 | High | 2.6% |  | `setuptools@57.5.0` (python) | 65.5.1 | High con fix disponible |
| **P2** | 15 días | CVE-2024-7592 ⚠️CPE | High | 2.3% |  | `python@3.8.17` (binary) | 3.8.20, 3.9.20, 3.10.15, 3.11.10, 3.12.6, 3.13.0rc2 | High con fix disponible |
| **P2** | 15 días | CVE-2024-6232 ⚠️CPE | High | 2.2% |  | `python@3.8.17` (binary) | 3.8.20, 3.9.20, 3.10.15, 3.11.10, 3.12.6, 3.13.0rc2 | High con fix disponible |
| **P2** | 15 días | GHSA-53qw-q765-4fww | High | 2.2% |  | `django@3.2` (python) | 3.2.11 | High con fix disponible |
| **P2** | 15 días | CVE-2023-52425 | High | 2.1% |  | `libexpat1@2.2.6-2+deb10u6` (deb) | 2.2.6-2+deb10u7 | High con fix disponible |
| **P2** | 15 días | GHSA-8c5j-9r9f-c6w8 | High | 2.0% |  | `django@3.2` (python) | 3.2.11 | High con fix disponible |
| **P2** | 15 días | GHSA-cx63-2mw6-8hw5 | High | 2.0% |  | `setuptools@57.5.0` (python) | 70.0.0 | High con fix disponible |
| **P2** | 15 días | GHSA-qw25-v68c-qjf3 | High | 1.9% |  | `django@3.2` (python) | 4.2.26 | High con fix disponible |
| **P2** | 15 días | CVE-2025-13836 ⚠️CPE | High | 1.7% |  | `python@3.8.17` (binary) | 3.10.20, 3.11.15, 3.12.13, 3.13.11, 3.14.1, 3.15.0a3 | High con fix disponible |
| **P2** | 15 días | CVE-2024-0553 | High | 1.7% |  | `libgnutls30@3.6.7-4+deb10u10` (deb) | 3.6.7-4+deb10u12 | High con fix disponible |
| **P2** | 15 días | GHSA-5rjg-fvgr-3xxf | High | 1.6% |  | `setuptools@57.5.0` (python) | 78.1.1 | High con fix disponible |
| **P2** | 15 días | GHSA-xxj9-f6rv-m3x4 | High | 1.6% |  | `django@3.2` (python) | 3.2.24 | High con fix disponible |
| **P2** | 15 días | CVE-2025-4138 ⚠️CPE | High | 1.5% |  | `python@3.8.17` (binary) | 3.9.23, 3.10.18, 3.11.13, 3.12.11, 3.13.4, 3.14.0b3 | High con fix disponible |
| **P2** | 15 días | CVE-2025-4517 ⚠️CPE | Critical | 1.5% |  | `python@3.8.17` (binary) | 3.9.23, 3.10.18, 3.11.13, 3.12.11, 3.13.4, 3.14.0b3 | Critical con fix disponible |
| **P2** | 15 días | GHSA-h8gc-pgj2-vjm3 | High | 1.5% |  | `django@3.2` (python) | 3.2.22 | High con fix disponible |
| **P2** | 15 días | GHSA-r3xc-prgr-mg9p | Critical | 1.4% |  | `django@3.2` (python) | 3.2.19 | Critical con fix disponible |
| **P2** | 15 días | GHSA-v845-jxx5-vc9f | High | 1.4% |  | `urllib3@1.23` (python) | 1.26.17 | High con fix disponible |
| **P2** | 15 días | CVE-2024-8088 ⚠️CPE | High | 1.3% |  | `python@3.8.17` (binary) | 3.8.20, 3.9.20, 3.10.15, 3.11.10, 3.12.6, 3.13.0rc2 | High con fix disponible |
| **P2** | 15 días | GHSA-wvqv-fj8w-qmhm | High | 1.1% |  | `django@3.2` (python) | 5.2.17 | High con fix disponible |
| **P2** | 15 días | CVE-2024-4032 ⚠️CPE | High | 1.1% |  | `python@3.8.17` (binary) | 3.8.20, 3.9.20, 3.10.15, 3.11.10, 3.12.4, 3.13.0a6 | High con fix disponible |
| **P2** | 15 días | CVE-2025-4330 ⚠️CPE | High | 1.0% |  | `python@3.8.17` (binary) | 3.9.23, 3.10.18, 3.11.13, 3.12.11, 3.13.4, 3.14.0b3 | High con fix disponible |
| **P2** | 15 días | CVE-2023-29491 | High | 1.0% |  | `libncursesw6@6.1+20181013-2+deb10u3` (deb) | 6.1+20181013-2+deb10u5 | High con fix disponible |
| **P2** | 15 días | CVE-2023-29491 | High | 1.0% |  | `libtinfo6@6.1+20181013-2+deb10u3` (deb) | 6.1+20181013-2+deb10u5 | High con fix disponible |
| **P2** | 15 días | CVE-2023-29491 | High | 1.0% |  | `ncurses-base@6.1+20181013-2+deb10u3` (deb) | 6.1+20181013-2+deb10u5 | High con fix disponible |
| **P2** | 15 días | CVE-2023-29491 | High | 1.0% |  | `ncurses-bin@6.1+20181013-2+deb10u3` (deb) | 6.1+20181013-2+deb10u5 | High con fix disponible |
| **P2** | 15 días | GHSA-8x94-hmjh-97hq | High | 0.9% |  | `django@3.2` (python) | 3.2.15 | High con fix disponible |
| **P2** | 15 días | CVE-2026-115557 ⚠️CPE | Critical | 0.9% |  | `python@3.8.17` (binary) | 3.11.18, 3.12.16, 3.13.18, 3.14.10, 3.15.2, 3.16.0 | Critical con fix disponible |
| **P2** | 15 días | CVE-2026-6100 ⚠️CPE | High | 0.9% |  | `python@3.8.17` (binary) | 3.10.21, 3.11.16, 3.12.14, 3.13.14, 3.14.5rc1, 3.15.0b1 | High con fix disponible |
| **P2** | 15 días | CVE-2024-0397 ⚠️CPE | High | 0.8% |  | `python@3.8.17` (binary) | 3.8.20, 3.9.20, 3.10.14, 3.11.9, 3.12.3, 3.13.0a5 | High con fix disponible |
| **P2** | 15 días | CVE-2026-15308 ⚠️CPE | High | 0.8% |  | `python@3.8.17` (binary) | 3.10.21, 3.11.16, 3.12.14, 3.13.15, 3.14.7, 3.15.0b4 | High con fix disponible |
| **P2** | 15 días | CVE-2026-4224 ⚠️CPE | High | 0.8% |  | `python@3.8.17` (binary) | 3.10.21, 3.11.16, 3.12.14, 3.13.13, 3.14.4, 3.15.0a8 | High con fix disponible |
| **P2** | 15 días | CVE-2025-8194 ⚠️CPE | High | 0.8% |  | `python@3.8.17` (binary) | 3.9.24, 3.10.19, 3.11.14, 3.12.12, 3.13.6, 3.14.0rc2 | High con fix disponible |
| **P2** | 15 días | CVE-2026-11940 ⚠️CPE | High | 0.8% |  | `python@3.8.17` (binary) | 3.10.21, 3.11.16, 3.12.14, 3.13.15, 3.14.7, 3.15.0b4 | High con fix disponible |
| **P2** | 15 días | GHSA-2xpw-w6gg-jr37 | High | 0.7% |  | `urllib3@1.23` (python) | 2.6.0 | High con fix disponible |
| **P2** | 15 días | CVE-2026-19445 ⚠️CPE | Critical | 0.7% |  | `python@3.8.17` (binary) | 3.10.22, 3.11.17, 3.12.15, 3.13.16, 3.14.8, 3.15.0rc3 | Critical con fix disponible |
| **P2** | 15 días | CVE-2026-7210 ⚠️CPE | High | 0.7% |  | `python@3.8.17` (binary) | 3.10.22, 3.11.16, 3.12.14, 3.13.14, 3.14.6, 3.15.0b2 | High con fix disponible |
| **P2** | 15 días | CVE-2024-9287 ⚠️CPE | High | 0.7% |  | `python@3.8.17` (binary) | 3.9.21, 3.10.16, 3.11.11, 3.12.8, 3.13.1, 3.14.0a2 | High con fix disponible |
| **P2** | 15 días | CVE-2025-4435 ⚠️CPE | High | 0.6% |  | `python@3.8.17` (binary) | 3.9.23, 3.10.18, 3.11.13, 3.12.11, 3.13.4, 3.14.0b3 | High con fix disponible |
| **P2** | 15 días | CVE-2026-19553 ⚠️CPE | High | 0.6% |  | `python@3.8.17` (binary) | 3.10.22, 3.11.17, 3.12.15, 3.13.16, 3.14.8, 3.15.0rc3 | High con fix disponible |
| **P2** | 15 días | CVE-2026-3644 ⚠️CPE | High | 0.5% |  | `python@3.8.17` (binary) | 3.10.21, 3.11.16, 3.12.14, 3.13.13, 3.14.4, 3.15.0a8 | High con fix disponible |
| **P2** | 15 días | CVE-2026-11972 ⚠️CPE | High | 0.4% |  | `python@3.8.17` (binary) | 3.10.21, 3.11.16, 3.12.14, 3.13.15, 3.14.7, 3.15.0b4 | High con fix disponible |
| **P2** | 15 días | GHSA-vxq7-64xx-v4gw | High | 0.4% |  | `urllib3@1.23` (python) | 2.8.0 | High con fix disponible |
| **P2** | 15 días | CVE-2026-9669 ⚠️CPE | High | 0.4% |  | `python@3.8.17` (binary) | 3.10.21, 3.11.16, 3.12.14, 3.13.14, 3.14.6, 3.15.0b3 | High con fix disponible |
| **P2** | 15 días | GHSA-qccp-gfcp-xxvc | High | 0.4% |  | `urllib3@1.23` (python) | 2.7.0 | High con fix disponible |
| **P2** | 15 días | GHSA-8rrh-rw8j-w5fx | High | 0.4% |  | `wheel@0.40.0` (python) | 0.46.2 | High con fix disponible |
| **P2** | 15 días | GHSA-prg7-hcfm-mfcr | High | 0.3% |  | `sqlparse@0.5.5` (python) | 0.6.0 | High con fix disponible |
| **P2** | 15 días | GHSA-pwgv-4x5q-6m9f | High | 0.3% |  | `sqlparse@0.5.5` (python) | 0.6.0 | High con fix disponible |
| **P2** | 15 días | CVE-2026-4786 ⚠️CPE | High | 0.3% |  | `python@3.8.17` (binary) | 3.10.21, 3.11.16, 3.12.14, 3.13.14, 3.14.5rc1, 3.15.0b1 | High con fix disponible |
| **P2** | 15 días | CVE-2023-6597 ⚠️CPE | High | 0.3% |  | `python@3.8.17` (binary) | 3.8.19, 3.9.19, 3.10.14, 3.11.8, 3.12.1, 3.13.0a3 | High con fix disponible |
| **P2** | 15 días | GHSA-f2ff-p2ww-7p4p | High | 0.3% |  | `sqlparse@0.5.5` (python) | 0.6.0 | High con fix disponible |
| **P2** | 15 días | CVE-2026-82049 ⚠️CPE | High | 0.2% |  | `python@3.8.17` (binary) | 3.10.22, 3.11.17, 3.12.15, 3.13.16, 3.14.0b1 | High con fix disponible |
| **P3** | 30 días | CVE-2023-3446 | Medium | 6.5% |  | `libssl1.1@1.1.1n-0+deb10u5` (deb) | 1.1.1n-0+deb10u6 | Medium con fix disponible |
| **P3** | 30 días | CVE-2023-3446 | Medium | 6.5% |  | `openssl@1.1.1n-0+deb10u5` (deb) | 1.1.1n-0+deb10u6 | Medium con fix disponible |
| **P3** | 30 días | GHSA-g3rq-g295-4j3m | Medium | 3.6% |  | `jinja2@2.10` (python) | 2.11.3 | Medium con fix disponible |
| **P3** | 30 días | GHSA-95rw-fx8r-36v6 | Medium | 3.5% |  | `django@3.2` (python) | 3.2.12 | Medium con fix disponible |
| **P3** | 30 días | CVE-2023-3817 | Medium | 3.0% |  | `libssl1.1@1.1.1n-0+deb10u5` (deb) | 1.1.1n-0+deb10u6 | Medium con fix disponible |
| **P3** | 30 días | CVE-2023-3817 | Medium | 3.0% |  | `openssl@1.1.1n-0+deb10u5` (deb) | 1.1.1n-0+deb10u6 | Medium con fix disponible |
| **P3** | 30 días | GHSA-j8r2-6x86-q33q | Medium | 3.0% |  | `requests@2.19.0` (python) | 2.31.0 | Medium con fix disponible |
| **P3** | 30 días | GHSA-qm57-vhq3-3fwf | Medium | 2.7% |  | `django@3.2` (python) | 3.2.2 | Medium con fix disponible |
| **P3** | 30 días | GHSA-jrh2-hc4r-7jwx | Medium | 2.6% |  | `django@3.2` (python) | 3.2.11 | Medium con fix disponible |
| **P3** | 30 días | CVE-2023-27043 ⚠️CPE | Medium | 2.5% |  | `python@3.8.17` (binary) | 3.8.20, 3.9.20, 3.10.15, 3.11.10, 3.12.6, 3.13.0a1 | Medium con fix disponible |
| **P3** | 30 días | GHSA-68w8-qjq3-2gfm | Medium | 2.5% |  | `django@3.2` (python) | 3.2.4 | Medium con fix disponible |
| **P3** | 30 días | GHSA-wqvq-5m8c-6g24 | Medium | 2.3% |  | `urllib3@1.23` (python) | 1.25.9 | Medium con fix disponible |
| **P3** | 30 días | GHSA-q238-5cxm-5c9h | Medium | 2.2% |  | `django@3.2` (python) | 5.2.17 | Medium con fix disponible |
| **P3** | 30 días | CVE-2020-19189 | Medium | 2.2% |  | `libncursesw6@6.1+20181013-2+deb10u3` (deb) | 6.1+20181013-2+deb10u4 | Medium con fix disponible |
| **P3** | 30 días | CVE-2020-19189 | Medium | 2.2% |  | `libtinfo6@6.1+20181013-2+deb10u3` (deb) | 6.1+20181013-2+deb10u4 | Medium con fix disponible |
| **P3** | 30 días | CVE-2020-19189 | Medium | 2.2% |  | `ncurses-base@6.1+20181013-2+deb10u3` (deb) | 6.1+20181013-2+deb10u4 | Medium con fix disponible |
| **P3** | 30 días | CVE-2020-19189 | Medium | 2.2% |  | `ncurses-bin@6.1+20181013-2+deb10u3` (deb) | 6.1+20181013-2+deb10u4 | Medium con fix disponible |
| **P3** | 30 días | GHSA-v6rh-hp5x-86rv | Medium | 2.1% |  | `django@3.2` (python) | 3.2.10 | Medium con fix disponible |
| **P3** | 30 días | GHSA-r64q-w8jr-g9qp | Medium | 2.1% |  | `urllib3@1.23` (python) | 1.24.3 | Medium con fix disponible |
| **P3** | 30 días | CVE-2024-27351 | Medium | 1.9% |  | `django@3.2` (python) | 3.2.25, 4.2.11, 5.0.3 | Medium con fix disponible |
| **P3** | 30 días | GHSA-vm8q-m57g-pff3 | Medium | 1.9% |  | `django@3.2` (python) | 3.2.25 | Medium con fix disponible |
| **P3** | 30 días | CVE-2023-36632 ⚠️CPE | High | 1.6% |  | `python@3.8.17` (binary) |  | High SIN fix → mitigar o aceptar riesgo |
| **P3** | 30 días | CVE-2025-0938 ⚠️CPE | Medium | 1.5% |  | `python@3.8.17` (binary) | 3.9.22, 3.10.17, 3.11.12, 3.12.9, 3.13.2, 3.14.0a5 | Medium con fix disponible |
| **P3** | 30 días | GHSA-7h4p-27mh-hmrw | Medium | 1.5% |  | `django@3.2` (python) | 3.2.21 | Medium con fix disponible |
| **P3** | 30 días | CVE-2023-5981 | Medium | 1.4% |  | `libgnutls30@3.6.7-4+deb10u10` (deb) | 3.6.7-4+deb10u11 | Medium con fix disponible |
| **P3** | 30 días | GHSA-jjg7-2v4v-x38h | Medium | 1.4% |  | `idna@2.7` (python) | 3.7 | Medium con fix disponible |
| **P3** | 30 días | CVE-2024-33599 | High | 1.3% |  | `libc-bin@2.28-10+deb10u2` (deb) | not-fixed | High SIN fix → mitigar o aceptar riesgo |
| **P3** | 30 días | CVE-2024-33599 | High | 1.3% |  | `libc6@2.28-10+deb10u2` (deb) | not-fixed | High SIN fix → mitigar o aceptar riesgo |
| **P3** | 30 días | CVE-2026-107784 ⚠️CPE | Medium | 1.2% |  | `python@3.8.17` (binary) | 3.16.0 | Medium con fix disponible |
| **P3** | 30 días | GHSA-3pxv-7cmr-fjr4 | Medium | 1.2% |  | `log4j-core@2.14.1` (java-archive) | 2.25.4 | Medium con fix disponible |
| **P3** | 30 días | GHSA-34jh-p97f-mpxf | Medium | 1.1% |  | `urllib3@1.23` (python) | 1.26.19 | Medium con fix disponible |
| **P3** | 30 días | CVE-2024-50602 ⚠️CPE | Medium | 1.1% |  | `python@3.8.17` (binary) | 3.9.21, 3.10.16, 3.11.11, 3.12.8, 3.13.1 | Medium con fix disponible |
| **P3** | 30 días | CVE-2024-6923 ⚠️CPE | Medium | 1.1% |  | `python@3.8.17` (binary) | 3.8.20, 3.9.20, 3.10.15, 3.11.10, 3.12.5, 3.13.0rc2 | Medium con fix disponible |
| **P3** | 30 días | CVE-2024-33601 | High | 1.1% |  | `libc-bin@2.28-10+deb10u2` (deb) | not-fixed | High SIN fix → mitigar o aceptar riesgo |
| **P3** | 30 días | CVE-2024-33601 | High | 1.1% |  | `libc6@2.28-10+deb10u2` (deb) | not-fixed | High SIN fix → mitigar o aceptar riesgo |
| **P3** | 30 días | GHSA-9hjg-9r4m-mvj7 | Medium | 1.0% |  | `requests@2.19.0` (python) | 2.32.4 | Medium con fix disponible |
| **P3** | 30 días | GHSA-h75v-3vvj-5mfj | Medium | 1.0% |  | `jinja2@2.10` (python) | 3.1.4 | Medium con fix disponible |
| **P3** | 30 días | GHSA-h5c8-rqwp-cp95 | Medium | 0.9% |  | `jinja2@2.10` (python) | 3.1.3 | Medium con fix disponible |
| **P3** | 30 días | CVE-2025-12781 ⚠️CPE | Medium | 0.9% |  | `python@3.8.17` (binary) | 3.13.10, 3.14.1, 3.15.0a2 | Medium con fix disponible |
| **P3** | 30 días | CVE-2025-12084 ⚠️CPE | Medium | 0.9% |  | `python@3.8.17` (binary) | 3.10.20, 3.11.15, 3.12.13, 3.13.11, 3.14.2, 3.15.0a3 | Medium con fix disponible |
| **P3** | 30 días | CVE-2024-12718 ⚠️CPE | Medium | 0.8% |  | `python@3.8.17` (binary) | 3.9.23, 3.10.18, 3.11.13, 3.12.11, 3.13.4, 3.14.0b3 | Medium con fix disponible |
| **P3** | 30 días | GHSA-7xr5-9hcq-chf9 | Medium | 0.8% |  | `django@3.2` (python) | 4.2.22 | Medium con fix disponible |
| **P3** | 30 días | GHSA-vc5p-v9hr-52mj | Medium | 0.8% |  | `log4j-core@2.14.1` (java-archive) | 2.25.3 | Medium con fix disponible |
| **P3** | 30 días | CVE-2023-40217 ⚠️CPE | Medium | 0.8% |  | `python@3.8.17` (binary) | 3.8.18, 3.9.18, 3.10.13, 3.11.5 | Medium con fix disponible |
| **P3** | 30 días | GHSA-rrqc-c2jx-6jgv | Medium | 0.8% |  | `django@3.2` (python) | 4.2.16 | Medium con fix disponible |
| **P3** | 30 días | CVE-2026-17084 ⚠️CPE | Medium | 0.8% |  | `python@3.8.17` (binary) | 3.10.22, 3.11.17, 3.12.15, 3.13.16, 3.14.8, 3.15.0rc2 | Medium con fix disponible |
| **P3** | 30 días | CVE-2024-5642 ⚠️CPE | Medium | 0.7% |  | `python@3.8.17` (binary) | 3.9.24, 3.10.0b1 | Medium con fix disponible |
| **P3** | 30 días | CVE-2021-37600 | Medium | 0.7% |  | `bsdutils@1:2.33.1-0.1` (deb) | 2.33.1-0.1+deb10u1 | Medium con fix disponible |
| **P3** | 30 días | CVE-2021-37600 | Medium | 0.7% |  | `fdisk@2.33.1-0.1` (deb) | 2.33.1-0.1+deb10u1 | Medium con fix disponible |
| **P3** | 30 días | CVE-2021-37600 | Medium | 0.7% |  | `libblkid1@2.33.1-0.1` (deb) | 2.33.1-0.1+deb10u1 | Medium con fix disponible |
| **P3** | 30 días | CVE-2021-37600 | Medium | 0.7% |  | `libfdisk1@2.33.1-0.1` (deb) | 2.33.1-0.1+deb10u1 | Medium con fix disponible |
| **P3** | 30 días | CVE-2021-37600 | Medium | 0.7% |  | `libmount1@2.33.1-0.1` (deb) | 2.33.1-0.1+deb10u1 | Medium con fix disponible |
| **P3** | 30 días | CVE-2021-37600 | Medium | 0.7% |  | `libsmartcols1@2.33.1-0.1` (deb) | 2.33.1-0.1+deb10u1 | Medium con fix disponible |
| **P3** | 30 días | CVE-2021-37600 | Medium | 0.7% |  | `libuuid1@2.33.1-0.1` (deb) | 2.33.1-0.1+deb10u1 | Medium con fix disponible |
| **P3** | 30 días | CVE-2021-37600 | Medium | 0.7% |  | `mount@2.33.1-0.1` (deb) | 2.33.1-0.1+deb10u1 | Medium con fix disponible |
| **P3** | 30 días | CVE-2021-37600 | Medium | 0.7% |  | `util-linux@2.33.1-0.1` (deb) | 2.33.1-0.1+deb10u1 | Medium con fix disponible |
| **P3** | 30 días | CVE-2026-1502 ⚠️CPE | Medium | 0.6% |  | `python@3.8.17` (binary) | 3.10.21, 3.11.16, 3.12.14, 3.13.14, 3.14.5rc1, 3.15.0b1 | Medium con fix disponible |
| **P3** | 30 días | CVE-2025-6069 ⚠️CPE | Medium | 0.6% |  | `python@3.8.17` (binary) | 3.9.24, 3.10.19, 3.11.14, 3.12.12, 3.13.6, 3.14.0b3 | Medium con fix disponible |
| **P3** | 30 días | CVE-2025-11468 ⚠️CPE | Medium | 0.6% |  | `python@3.8.17` (binary) | 3.10.20, 3.11.15, 3.12.13, 3.13.12, 3.14.3, 3.15.0a6 | Medium con fix disponible |
| **P3** | 30 días | GHSA-6hg6-v5c8-fphq | Medium | 0.6% |  | `log4j-core@2.14.1` (java-archive) | 2.25.4 | Medium con fix disponible |
| **P3** | 30 días | CVE-2026-87910 ⚠️CPE | Medium | 0.6% |  | `python@3.8.17` (binary) | 3.10.22, 3.11.17, 3.12.15, 3.13.16, 3.14.9, 3.15.0rc3 | Medium con fix disponible |
| **P3** | 30 días | CVE-2026-7774 ⚠️CPE | Medium | 0.6% |  | `python@3.8.17` (binary) | 3.10.21, 3.11.16, 3.12.14, 3.13.14, 3.14.6, 3.15.0b2 | Medium con fix disponible |
| **P3** | 30 días | GHSA-gwvm-45gx-3cf8 | Medium | 0.6% |  | `urllib3@1.23` (python) | 1.24.2 | Medium con fix disponible |
| **P3** | 30 días | GHSA-g4mx-q9vg-27p4 | Medium | 0.6% |  | `urllib3@1.23` (python) | 1.26.18 | Medium con fix disponible |
| **P3** | 30 días | GHSA-h383-gmxw-35v2 | Medium | 0.6% |  | `log4j-core@2.14.1` (java-archive) | 2.25.4 | Medium con fix disponible |
| **P3** | 30 días | GHSA-qv9r-c865-cp47 | Medium | 0.6% |  | `log4j-api@2.14.1` (java-archive) | 2.25.5 | Medium con fix disponible |
| **P3** | 30 días | CVE-2026-1299 ⚠️CPE | Medium | 0.6% |  | `python@3.8.17` (binary) | 3.10.20, 3.11.15, 3.12.13, 3.13.12, 3.14.3, 3.15.0a6 | Medium con fix disponible |
| **P3** | 30 días | CVE-2026-0865 ⚠️CPE | Medium | 0.6% |  | `python@3.8.17` (binary) | 3.10.20, 3.11.15, 3.12.13, 3.13.12, 3.14.3, 3.15.0a6 | Medium con fix disponible |
| **P3** | 30 días | CVE-2025-15282 ⚠️CPE | Medium | 0.5% |  | `python@3.8.17` (binary) | 3.10.20, 3.11.15, 3.12.13, 3.13.12, 3.14.3, 3.15.0a6 | Medium con fix disponible |
| **P3** | 30 días | GHSA-h35f-9h28-mq5c | Medium | 0.5% |  | `setuptools@57.5.0` (python) | 83.0.0 | Medium con fix disponible |
| **P3** | 30 días | GHSA-q2x7-8rv6-6q7h | Medium | 0.5% |  | `jinja2@2.10` (python) | 3.1.5 | Medium con fix disponible |
| **P3** | 30 días | GHSA-4xh5-x5gv-qwph | Medium | 0.5% |  | `pip@23.0.1` (python) | 25.3 | Medium con fix disponible |
| **P3** | 30 días | CVE-2025-8291 ⚠️CPE | Medium | 0.5% |  | `python@3.8.17` (binary) | 3.9.24, 3.10.19, 3.11.14, 3.12.12, 3.13.10, 3.14.1 | Medium con fix disponible |
| **P3** | 30 días | GHSA-cpwx-vrp4-4pq7 | Medium | 0.5% |  | `jinja2@2.10` (python) | 3.1.6 | Medium con fix disponible |
| **P3** | 30 días | CVE-2026-3276 ⚠️CPE | Medium | 0.5% |  | `python@3.8.17` (binary) | 3.10.21, 3.11.16, 3.12.14, 3.13.14, 3.14.6, 3.15.0b2 | Medium con fix disponible |
| **P3** | 30 días | GHSA-mq26-g339-26xf | Medium | 0.5% |  | `pip@23.0.1` (python) | 23.3 | Medium con fix disponible |
| **P3** | 30 días | GHSA-pq67-6m6q-mj2v | Medium | 0.5% |  | `urllib3@1.23` (python) | 2.5.0 | Medium con fix disponible |
| **P3** | 30 días | CVE-2026-15806 ⚠️CPE | Medium | 0.5% |  | `python@3.8.17` (binary) | 3.10.22, 3.11.17, 3.12.15, 3.13.16, 3.14.8, 3.15.0rc2 | Medium con fix disponible |
| **P3** | 30 días | CVE-2026-0672 ⚠️CPE | Medium | 0.5% |  | `python@3.8.17` (binary) | 3.10.20, 3.11.15, 3.12.13, 3.13.12, 3.14.3, 3.15.0a6 | Medium con fix disponible |
| **P3** | 30 días | CVE-2026-19672 ⚠️CPE | Medium | 0.5% |  | `python@3.8.17` (binary) | 3.10.22, 3.11.17, 3.12.15, 3.13.16, 3.14.8, 3.15.0rc2 | Medium con fix disponible |
| **P3** | 30 días | CVE-2022-3821 | Medium | 0.4% |  | `libsystemd0@241-7~deb10u9` (deb) | 241-7~deb10u10 | Medium con fix disponible |
| **P3** | 30 días | CVE-2022-3821 | Medium | 0.4% |  | `libudev1@241-7~deb10u9` (deb) | 241-7~deb10u10 | Medium con fix disponible |
| **P3** | 30 días | CVE-2026-8328 ⚠️CPE | Medium | 0.4% |  | `python@3.8.17` (binary) | 3.10.21, 3.11.16, 3.12.14, 3.13.14, 3.14.6, 3.15.0b2 | Medium con fix disponible |
| **P3** | 30 días | CVE-2025-15366 ⚠️CPE | Medium | 0.4% |  | `python@3.8.17` (binary) | 3.13.15, 3.14.7, 3.15.0a6 | Medium con fix disponible |
| **P3** | 30 días | GHSA-65pc-fj4g-8rjx | Medium | 0.4% |  | `idna@2.7` (python) | 3.15 | Medium con fix disponible |
| **P3** | 30 días | CVE-2024-33602 | High | 0.4% |  | `libc-bin@2.28-10+deb10u2` (deb) | not-fixed | High SIN fix → mitigar o aceptar riesgo |
| **P3** | 30 días | CVE-2024-33602 | High | 0.4% |  | `libc6@2.28-10+deb10u2` (deb) | not-fixed | High SIN fix → mitigar o aceptar riesgo |
| **P3** | 30 días | CVE-2025-15367 ⚠️CPE | Medium | 0.4% |  | `python@3.8.17` (binary) | 3.15.0a6 | Medium con fix disponible |
| **P3** | 30 días | CVE-2026-12345 ⚠️CPE | Medium | 0.4% |  | `python@3.8.17` (binary) | 3.12.15, 3.13.18, 3.14.9, 3.15.0rc3 | Medium con fix disponible |
| **P3** | 30 días | GHSA-9wx4-h78v-vm56 | Medium | 0.3% |  | `requests@2.19.0` (python) | 2.32.0 | Medium con fix disponible |
| **P3** | 30 días | GHSA-crhf-3pfg-w68w | Medium | 0.3% |  | `django@3.2` (python) | 5.2.16 | Medium con fix disponible |
| **P3** | 30 días | CVE-2024-0450 ⚠️CPE | Medium | 0.3% |  | `python@3.8.17` (binary) | 3.8.19, 3.9.19, 3.10.14, 3.11.8, 3.12.2, 3.13.0a3 | Medium con fix disponible |
| **P3** | 30 días | GHSA-wf93-45jw-7689 | Medium | 0.3% |  | `pip@23.0.1` (python) | 26.1.2 | Medium con fix disponible |
| **P3** | 30 días | GHSA-gc5v-m9x4-r6x2 | Medium | 0.3% |  | `requests@2.19.0` (python) | 2.33.0 | Medium con fix disponible |
| **P3** | 30 días | GHSA-qwm4-qh6w-59xr | Medium | 0.3% |  | `pip@23.0.1` (python) | 26.2.0 | Medium con fix disponible |
| **P3** | 30 días | CVE-2023-39804 | Medium | 0.3% |  | `tar@1.30+dfsg-6` (deb) | 1.30+dfsg-6+deb10u1 | Medium con fix disponible |
| **P3** | 30 días | CVE-2026-4360 ⚠️CPE | Medium | 0.3% |  | `python@3.8.17` (binary) | 3.10.21, 3.11.16, 3.12.14, 3.13.15, 3.14.7, 3.15.0b4 | Medium con fix disponible |
| **P3** | 30 días | CVE-2026-124249 ⚠️CPE | Medium | 0.3% |  | `python@3.8.17` (binary) | 3.16.0a2 | Medium con fix disponible |
| **P3** | 30 días | CVE-2026-116566 ⚠️CPE | Medium | 0.3% |  | `python@3.8.17` (binary) | 3.16.0 | Medium con fix disponible |
| **P3** | 30 días | CVE-2026-6019 ⚠️CPE | Medium | 0.3% |  | `python@3.8.17` (binary) | 3.13.14, 3.14.5rc1, 3.15.0b1 | Medium con fix disponible |
| **P3** | 30 días | CVE-2026-114583 ⚠️CPE | Medium | 0.3% |  | `python@3.8.17` (binary) | 3.11.18, 3.12.16, 3.13.18, 3.14.10, 3.15.2, 3.16.0 | Medium con fix disponible |
| **P3** | 30 días | CVE-2025-13837 ⚠️CPE | Medium | 0.2% |  | `python@3.8.17` (binary) | 3.10.20, 3.11.15, 3.12.13, 3.13.10, 3.14.1, 3.15.0a3 | Medium con fix disponible |
| **P3** | 30 días | CVE-2025-4516 ⚠️CPE | Medium | 0.2% |  | `python@3.8.17` (binary) | 3.9.23, 3.10.18, 3.11.13, 3.12.11, 3.13.4, 3.14.0b2 | Medium con fix disponible |
| **P3** | 30 días | CVE-2026-2297 ⚠️CPE | Medium | 0.2% |  | `python@3.8.17` (binary) | 3.10.21, 3.11.16, 3.12.14, 3.13.13, 3.14.4, 3.15.0a7 | Medium con fix disponible |
| **P3** | 30 días | GHSA-8qcx-xf44-272x | Medium | 0.2% |  | `django@3.2` (python) | 5.2.16 | Medium con fix disponible |
| **P3** | 30 días | CVE-2026-3446 ⚠️CPE | Medium | 0.2% |  | `python@3.8.17` (binary) | 3.13.13, 3.14.4, 3.15.0a8 | Medium con fix disponible |
| **P3** | 30 días | CVE-2026-115559 ⚠️CPE | Medium | 0.2% |  | `python@3.8.17` (binary) | 3.16.0 | Medium con fix disponible |
| **P3** | 30 días | GHSA-cfqr-cjx5-5jcm | Medium | 0.2% |  | `sqlparse@0.5.5` (python) | 0.6.0 | Medium con fix disponible |
| **P3** | 30 días | CVE-2026-115791 ⚠️CPE | Medium | 0.2% |  | `python@3.8.17` (binary) | 3.16.0 | Medium con fix disponible |
| **P3** | 30 días | CVE-2025-6075 ⚠️CPE | Medium | 0.1% |  | `python@3.8.17` (binary) | 3.9.25, 3.10.20, 3.11.15, 3.12.13, 3.13.10, 3.14.1, 3.15.0a2 | Medium con fix disponible |
| **P3** | 30 días | CVE-2026-12003 ⚠️CPE | Medium | 0.1% |  | `python@3.8.17` (binary) | 3.11.16, 3.12.14, 3.13.15, 3.14.7, 3.15.0b3 | Medium con fix disponible |
| **P3** | 30 días | GHSA-58qw-9mgm-455v | Medium | 0.1% |  | `pip@23.0.1` (python) | 26.1 | Medium con fix disponible |
| **P3** | 30 días | GHSA-jp4c-xjxw-mgf9 | Medium | 0.1% |  | `pip@23.0.1` (python) | 26.1 | Medium con fix disponible |
| **P3** | 30 días | GHSA-3496-9g83-7v6x | Medium | 0.1% |  | `sqlparse@0.5.5` (python) | 0.6.0 | Medium con fix disponible |
| **P3** | 30 días | CVE-2026-0864 ⚠️CPE | Medium | 0.1% |  | `python@3.8.17` (binary) | 3.10.21, 3.11.16, 3.12.14, 3.13.15, 3.14.7, 3.15.0b4 | Medium con fix disponible |
| **P4** | backlog | CVE-2011-3389 | Negligible | 73.3% |  | `libgnutls30@3.6.7-4+deb10u10` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 73.3% es alto) |
| **P4** | backlog | CVE-2022-35737 | Negligible | 23.6% |  | `libsqlite3-0@3.27.2-3+deb10u2` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 23.6% es alto) |
| **P4** | backlog | CVE-2013-0340 | Negligible | 19.4% |  | `libexpat1@2.2.6-2+deb10u6` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 19.4% es alto) |
| **P4** | backlog | CVE-2020-11656 | Negligible | 7.7% |  | `libsqlite3-0@3.27.2-3+deb10u2` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 7.7% es alto) |
| **P4** | backlog | CVE-2018-20796 | Negligible | 5.8% |  | `libc-bin@2.28-10+deb10u2` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 5.8% es alto) |
| **P4** | backlog | CVE-2018-20796 | Negligible | 5.8% |  | `libc6@2.28-10+deb10u2` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 5.8% es alto) |
| **P4** | backlog | CVE-2019-18276 | Negligible | 4.6% |  | `bash@5.0-4` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 4.6% es alto) |
| **P4** | backlog | CVE-2005-2541 | Negligible | 4.0% |  | `tar@1.30+dfsg-6` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 4.0% es alto) |
| **P4** | backlog | CVE-2021-36690 | Negligible | 3.9% |  | `libsqlite3-0@3.27.2-3+deb10u2` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 3.9% es alto) |
| **P4** | backlog | CVE-2019-19244 | Negligible | 3.3% |  | `libsqlite3-0@3.27.2-3+deb10u2` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 3.3% es alto) |
| **P4** | backlog | CVE-2019-1010022 | Negligible | 3.2% |  | `libc-bin@2.28-10+deb10u2` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 3.2% es alto) |
| **P4** | backlog | CVE-2019-1010022 | Negligible | 3.2% |  | `libc6@2.28-10+deb10u2` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 3.2% es alto) |
| **P4** | backlog | CVE-2019-1010024 | Negligible | 3.2% |  | `libc-bin@2.28-10+deb10u2` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 3.2% es alto) |
| **P4** | backlog | CVE-2019-1010024 | Negligible | 3.2% |  | `libc6@2.28-10+deb10u2` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 3.2% es alto) |
| **P4** | backlog | CVE-2019-9923 | Negligible | 3.2% |  | `tar@1.30+dfsg-6` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 3.2% es alto) |
| **P4** | backlog | CVE-2017-11164 | Negligible | 3.1% |  | `libpcre3@2:8.39-12` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 3.1% es alto) |
| **P4** | backlog | CVE-2019-1010023 | Negligible | 3.1% |  | `libc-bin@2.28-10+deb10u2` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 3.1% es alto) |
| **P4** | backlog | CVE-2019-1010023 | Negligible | 3.1% |  | `libc6@2.28-10+deb10u2` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 3.1% es alto) |
| **P4** | backlog | CVE-2019-9893 | Negligible | 3.1% |  | `libseccomp2@2.3.3-4` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 3.1% es alto) |
| **P4** | backlog | CVE-2019-20838 | Negligible | 2.9% |  | `libpcre3@2:8.39-12` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 2.9% es alto) |
| **P4** | backlog | CVE-2010-4756 | Negligible | 2.6% |  | `libc-bin@2.28-10+deb10u2` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 2.6% es alto) |
| **P4** | backlog | CVE-2010-4756 | Negligible | 2.6% |  | `libc6@2.28-10+deb10u2` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 2.6% es alto) |
| **P4** | backlog | CVE-2017-7246 | Negligible | 2.6% |  | `libpcre3@2:8.39-12` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 2.6% es alto) |
| **P4** | backlog | CVE-2019-1010025 | Negligible | 2.5% |  | `libc-bin@2.28-10+deb10u2` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 2.5% es alto) |
| **P4** | backlog | CVE-2019-1010025 | Negligible | 2.5% |  | `libc6@2.28-10+deb10u2` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 2.5% es alto) |
| **P4** | backlog | CVE-2019-9192 | Negligible | 2.4% |  | `libc-bin@2.28-10+deb10u2` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 2.4% es alto) |
| **P4** | backlog | CVE-2019-9192 | Negligible | 2.4% |  | `libc6@2.28-10+deb10u2` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 2.4% es alto) |
| **P4** | backlog | CVE-2017-7245 | Negligible | 2.4% |  | `libpcre3@2:8.39-12` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 2.4% es alto) |
| **P4** | backlog | CVE-2024-28085 | Low | 2.2% |  | `bsdutils@1:2.33.1-0.1` (deb) | 2.33.1-0.1+deb10u1 | Low |
| **P4** | backlog | CVE-2024-28085 | Low | 2.2% |  | `fdisk@2.33.1-0.1` (deb) | 2.33.1-0.1+deb10u1 | Low |
| **P4** | backlog | CVE-2024-28085 | Low | 2.2% |  | `libblkid1@2.33.1-0.1` (deb) | 2.33.1-0.1+deb10u1 | Low |
| **P4** | backlog | CVE-2024-28085 | Low | 2.2% |  | `libfdisk1@2.33.1-0.1` (deb) | 2.33.1-0.1+deb10u1 | Low |
| **P4** | backlog | CVE-2024-28085 | Low | 2.2% |  | `libmount1@2.33.1-0.1` (deb) | 2.33.1-0.1+deb10u1 | Low |
| **P4** | backlog | CVE-2024-28085 | Low | 2.2% |  | `libsmartcols1@2.33.1-0.1` (deb) | 2.33.1-0.1+deb10u1 | Low |
| **P4** | backlog | CVE-2024-28085 | Low | 2.2% |  | `libuuid1@2.33.1-0.1` (deb) | 2.33.1-0.1+deb10u1 | Low |
| **P4** | backlog | CVE-2024-28085 | Low | 2.2% |  | `mount@2.33.1-0.1` (deb) | 2.33.1-0.1+deb10u1 | Low |
| **P4** | backlog | CVE-2024-28085 | Low | 2.2% |  | `util-linux@2.33.1-0.1` (deb) | 2.33.1-0.1+deb10u1 | Low |
| **P4** | backlog | CVE-2024-28757 | Negligible | 2.0% |  | `libexpat1@2.2.6-2+deb10u6` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 2.0% es alto) |
| **P4** | backlog | CVE-2018-1000654 | Negligible | 2.0% |  | `libtasn1-6@4.13-3+deb10u1` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 2.0% es alto) |
| **P4** | backlog | CVE-2018-6829 | Negligible | 1.8% |  | `libgcrypt20@1.8.4-5+deb10u1` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 1.8% es alto) |
| **P4** | backlog | CVE-2023-31486 | Negligible | 1.7% |  | `perl-base@5.28.1-6+deb10u1` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 1.7% es alto) |
| **P4** | backlog | CVE-2021-45346 | Negligible | 1.6% |  | `libsqlite3-0@3.27.2-3+deb10u2` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 1.6% es alto) |
| **P4** | backlog | CVE-2022-48303 | Negligible | 1.5% |  | `tar@1.30+dfsg-6` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 1.5% es alto) |
| **P4** | backlog | CVE-2020-13529 | Negligible | 1.4% |  | `libsystemd0@241-7~deb10u9` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 1.4% es alto) |
| **P4** | backlog | CVE-2020-13529 | Negligible | 1.4% |  | `libudev1@241-7~deb10u9` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 1.4% es alto) |
| **P4** | backlog | CVE-2024-33600 | Medium | 1.2% |  | `libc-bin@2.28-10+deb10u2` (deb) | not-fixed | Medium |
| **P4** | backlog | CVE-2024-33600 | Medium | 1.2% |  | `libc6@2.28-10+deb10u2` (deb) | not-fixed | Medium |
| **P4** | backlog | CVE-2011-3374 | Negligible | 1.2% |  | `apt@1.8.2.3` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 1.2% es alto) |
| **P4** | backlog | CVE-2011-3374 | Negligible | 1.2% |  | `libapt-pkg5.0@1.8.2.3` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 1.2% es alto) |
| **P4** | backlog | CVE-2021-20193 | Negligible | 1.1% |  | `tar@1.30+dfsg-6` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 1.1% es alto) |
| **P4** | backlog | CVE-2007-5686 | Negligible | 0.9% |  | `login@1:4.5-1.1` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 0.9% es alto) |
| **P4** | backlog | CVE-2007-5686 | Negligible | 0.9% |  | `passwd@1:4.5-1.1` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 0.9% es alto) |
| **P4** | backlog | CVE-2024-11168 ⚠️CPE | Low | 0.7% |  | `python@3.8.17` (binary) | 3.9.21, 3.10.16, 3.11.4, 3.12.0b1 | Low |
| **P4** | backlog | CVE-2025-1795 ⚠️CPE | Low | 0.6% |  | `python@3.8.17` (binary) | 3.9.23, 3.10.17, 3.11.9, 3.12.3, 3.13.0a5 | Low |
| **P4** | backlog | CVE-2026-15310 ⚠️CPE | Low | 0.6% |  | `python@3.8.17` (binary) | 3.10.22, 3.11.17, 3.12.15, 3.13.16, 3.14.8, 3.15.0rc2 | Low |
| **P4** | backlog | CVE-2017-16231 | Negligible | 0.5% |  | `libpcre3@2:8.39-12` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 0.5% es alto) |
| **P4** | backlog | CVE-2011-4116 | Negligible | 0.5% |  | `perl-base@5.28.1-6+deb10u1` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 0.5% es alto) |
| **P4** | backlog | CVE-2019-19882 | Negligible | 0.5% |  | `login@1:4.5-1.1` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 0.5% es alto) |
| **P4** | backlog | CVE-2019-19882 | Negligible | 0.5% |  | `passwd@1:4.5-1.1` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 0.5% es alto) |
| **P4** | backlog | CVE-2013-4392 | Negligible | 0.5% |  | `libsystemd0@241-7~deb10u9` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 0.5% es alto) |
| **P4** | backlog | CVE-2013-4392 | Negligible | 0.5% |  | `libudev1@241-7~deb10u9` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 0.5% es alto) |
| **P4** | backlog | GHSA-6vgw-5pg2-w6jp | Low | 0.4% |  | `pip@23.0.1` (python) | 26.0 | Low |
| **P4** | backlog | CVE-2022-0563 | Negligible | 0.4% |  | `bsdutils@1:2.33.1-0.1` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 0.4% es alto) |
| **P4** | backlog | CVE-2022-0563 | Negligible | 0.4% |  | `fdisk@2.33.1-0.1` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 0.4% es alto) |
| **P4** | backlog | CVE-2022-0563 | Negligible | 0.4% |  | `libblkid1@2.33.1-0.1` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 0.4% es alto) |
| **P4** | backlog | CVE-2022-0563 | Negligible | 0.4% |  | `libfdisk1@2.33.1-0.1` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 0.4% es alto) |
| **P4** | backlog | CVE-2022-0563 | Negligible | 0.4% |  | `libmount1@2.33.1-0.1` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 0.4% es alto) |
| **P4** | backlog | CVE-2022-0563 | Negligible | 0.4% |  | `libsmartcols1@2.33.1-0.1` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 0.4% es alto) |
| **P4** | backlog | CVE-2022-0563 | Negligible | 0.4% |  | `libuuid1@2.33.1-0.1` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 0.4% es alto) |
| **P4** | backlog | CVE-2022-0563 | Negligible | 0.4% |  | `mount@2.33.1-0.1` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 0.4% es alto) |
| **P4** | backlog | CVE-2022-0563 | Negligible | 0.4% |  | `util-linux@2.33.1-0.1` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 0.4% es alto) |
| **P4** | backlog | CVE-2019-20386 | Negligible | 0.4% |  | `libsystemd0@241-7~deb10u9` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 0.4% es alto) |
| **P4** | backlog | CVE-2019-20386 | Negligible | 0.4% |  | `libudev1@241-7~deb10u9` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 0.4% es alto) |
| **P4** | backlog | CVE-2023-52426 | Negligible | 0.4% |  | `libexpat1@2.2.6-2+deb10u6` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 0.4% es alto) |
| **P4** | backlog | CVE-2026-103995 ⚠️CPE | Low | 0.4% |  | `python@3.8.17` (binary) | 3.16.0 | Low |
| **P4** | backlog | CVE-2026-16052 ⚠️CPE | Low | 0.4% |  | `python@3.8.17` (binary) | 3.16.0 | Low |
| **P4** | backlog | GHSA-923m-gv2p-w5qp | Low | 0.4% |  | `django@3.2` (python) | 5.2.15 | Low |
| **P4** | backlog | GHSA-3h9f-r86x-qvjx | Low | 0.4% |  | `django@3.2` (python) | 5.2.16 | Low |
| **P4** | backlog | CVE-2026-6879 ⚠️CPE | Low | 0.4% |  | `python@3.8.17` (binary) | 3.10.21, 3.11.16, 3.12.14, 3.13.15, 3.14.7, 3.15.0rc1 | Low |
| **P4** | backlog | CVE-2026-4519 ⚠️CPE | Low | 0.4% |  | `python@3.8.17` (binary) | 3.10.21, 3.11.16, 3.12.14, 3.13.13, 3.14.4, 3.15.0a8 | Low |
| **P4** | backlog | CVE-2023-31439 | Negligible | 0.3% |  | `libsystemd0@241-7~deb10u9` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 0.3% es alto) |
| **P4** | backlog | CVE-2023-31439 | Negligible | 0.3% |  | `libudev1@241-7~deb10u9` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 0.3% es alto) |
| **P4** | backlog | CVE-2017-18018 | Negligible | 0.3% |  | `coreutils@8.30-3` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 0.3% es alto) |
| **P4** | backlog | CVE-2023-31437 | Negligible | 0.3% |  | `libsystemd0@241-7~deb10u9` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 0.3% es alto) |
| **P4** | backlog | CVE-2023-31437 | Negligible | 0.3% |  | `libudev1@241-7~deb10u9` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 0.3% es alto) |
| **P4** | backlog | CVE-2023-31438 | Negligible | 0.3% |  | `libsystemd0@241-7~deb10u9` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 0.3% es alto) |
| **P4** | backlog | CVE-2023-31438 | Negligible | 0.3% |  | `libudev1@241-7~deb10u9` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 0.3% es alto) |
| **P4** | backlog | CVE-2013-4235 | Negligible | 0.3% |  | `login@1:4.5-1.1` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 0.3% es alto) |
| **P4** | backlog | CVE-2013-4235 | Negligible | 0.3% |  | `passwd@1:4.5-1.1` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 0.3% es alto) |
| **P4** | backlog | CVE-2022-3219 | Negligible | 0.3% |  | `gpgv@2.2.12-1+deb10u2` (deb) | not-fixed | Negligible según la fuente (revisar si EPSS 0.3% es alto) |
| **P4** | backlog | CVE-2026-19552 ⚠️CPE | Negligible | 0.3% |  | `python@3.8.17` (binary) | 3.16.0a2 | Negligible según la fuente (revisar si EPSS 0.3% es alto) |
| **P4** | backlog | GHSA-8cjm-8mp7-r2xf | Low | 0.3% |  | `django@3.2` (python) | 5.2.15 | Low |
| **P4** | backlog | CVE-2026-3479 ⚠️CPE | Negligible | 0.3% |  | `python@3.8.17` (binary) | 3.13.13, 3.14.4, 3.15.0a8 | Negligible según la fuente (revisar si EPSS 0.3% es alto) |
| **P4** | backlog | GHSA-h7pc-vwp9-298g | Low | 0.2% |  | `django@3.2` (python) | 5.2.15 | Low |
| **P4** | backlog | CVE-2025-13462 ⚠️CPE | Low | 0.2% |  | `python@3.8.17` (binary) | 3.10.21, 3.11.16, 3.12.14, 3.13.13, 3.14.4, 3.15.0a8 | Low |
| **P4** | backlog | CVE-2026-18503 ⚠️CPE | Low | 0.1% |  | `python@3.8.17` (binary) | 3.10.21, 3.11.16, 3.12.14, 3.13.15, 3.14.7, 3.15.0rc1 | Low |
| **P4** | backlog | GHSA-xmj3-9gf7-h52w | Low | 0.0% |  | `setuptools@57.5.0` (python) | 84.1.0 | Low |

⚠️CPE = el hallazgo solo viene por `cpe-match`; verificar antes de abrir ticket (ver docs/07).
