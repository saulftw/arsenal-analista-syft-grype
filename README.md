# 🛡️ Arsenal del Analista — Syft + Grype

> **Gestión de vulnerabilidades basada en SBOM**: del inventario de componentes a una decisión priorizada (EPSS + KEV + VEX) y un *gate* en CI/CD.

Recurso técnico escrito como documentación interna para un analista que entra nuevo en un equipo de seguridad cloud-native. No es un resumen de la documentación oficial: explica **cuándo** usar la herramienta, **cómo** integrarla en una metodología y **en qué falla**.

---

## ¿Por qué Syft + Grype?

| Pregunta del día a día | Respuesta |
|---|---|
| *"¿Qué hay dentro de esta imagen / repo / binario?"* | **Syft** genera el SBOM (CycloneDX / SPDX / syft-json) |
| *"¿Qué de todo eso es vulnerable?"* | **Grype** cruza el SBOM con su base de datos (NVD, GHSA, avisos de las distros, OSV…) |
| *"¿Qué arreglo primero?"* | Grype + **EPSS** (probabilidad de explotación) + **KEV** de CISA (explotación confirmada) |
| *"Esto no nos afecta, ¿cómo lo documento?"* | **OpenVEX** + reglas `ignore` con justificación |
| *"¿Y cuando salga un CVE nuevo dentro de 3 meses?"* | Re-escaneas **el SBOM guardado** sin reconstruir nada |

La idea central que defiendo en este recurso: **el SBOM es el activo y el escaneo es una consulta**. Si separas las dos cosas (Syft por un lado, Grype por otro), puedes responder a un *"¿estamos afectados por CVE-X?"* en segundos, sobre todo el histórico de despliegues.

---

## 📚 Índice

| # | Documento | Para qué sirve |
|---|---|---|
| 01 | [Conceptos e instalación](docs/01-conceptos-e-instalacion.md) | SBOM, fuentes de datos, tipos de *match*, instalación verificada |
| 02 | [CheatSheet comentado](docs/02-cheatsheet.md) | Comandos y flags que se usan de verdad, explicados |
| 03 | [Flujo de trabajo](docs/03-flujo-de-trabajo.md) | Diagrama de la metodología de principio a fin + mapa mental |
| 04 | [Caso práctico](docs/04-caso-practico.md) | Laboratorio reproducible: imagen vulnerable → informe → corrección → re-escaneo |
| 05 | [Priorización avanzada](docs/05-priorizacion-epss-kev-vex.md) | EPSS, KEV, `--sort-by risk`, VEX, reglas de supresión auditables |
| 06 | [Integración CI/CD](docs/06-integracion-ci.md) | GitHub Actions, SARIF, *quality gate*, re-escaneo periódico de SBOMs |
| 07 | [Limitaciones y comparativa](docs/07-limitaciones-y-comparativa.md) | Falsos positivos/negativos, Grype vs Trivy vs OSV-Scanner vs Inspector |
| 08 | [Guía rápida para nuevos analistas](docs/08-guia-rapida-onboarding.md) | Qué hacer, qué evitar, combinaciones que funcionan |

## 🧰 Material práctico

```
.
├── config/
│   ├── .grype.yaml              # Configuración de equipo (gate, supresiones auditables, DB)
│   └── .syft.yaml               # Configuración de catalogación
├── lab/vulnerable-app/          # App deliberadamente vulnerable (Python + Node + Java + base antigua)
├── scripts/
│   ├── run-lab.sh               # Reproduce el caso práctico completo y guarda evidencias
│   ├── triage.py                # Prioriza la salida JSON de Grype (KEV > EPSS > severidad) y aplica SLA
│   ├── rescan-sboms.sh          # Re-escanea un histórico de SBOMs (respuesta a "¿estamos afectados?")
│   └── cve-hunt.sh              # Busca un CVE concreto en todos los SBOMs guardados
├── templates/
│   ├── report.md.tmpl           # Plantilla Go para informe Markdown
│   └── findings.csv.tmpl        # Plantilla Go para CSV (Excel / ticketing)
├── vex/openvex.json             # Ejemplo de documento OpenVEX
├── tests/                       # Tests de la regla de priorización (python3 -m unittest discover -s tests)
├── sboms/                       # Almacén de SBOMs que re-escanea el workflow nocturno
├── .github/workflows/
│   ├── sbom-grype.yml           # Pipeline: SBOM + escaneo + SARIF + gate
│   └── nightly-rescan.yml       # Re-escaneo nocturno de SBOMs ya publicados
├── evidencias/                  # Salidas reales del laboratorio (las genera run-lab.sh)
└── img/                         # Capturas de pantalla
```

## ⚡ Quickstart (30 segundos)

```bash
# 1. Inventario
syft alpine:3.18 -o cyclonedx-json=sbom.cdx.json

# 2. Vulnerabilidades sobre el SBOM, ordenadas por riesgo real
grype sbom:sbom.cdx.json --sort-by risk

# 3. Gate: falla si hay algo High+ con fix disponible
grype sbom:sbom.cdx.json --only-fixed --fail-on high
```

Laboratorio completo:

```bash
./scripts/run-lab.sh          # genera evidencias/ con SBOMs, JSON, SARIF e informe priorizado
```

## 🎯 Lo que aporta este recurso más allá de la documentación oficial

- **Separar inventario y escaneo** (SBOM como artefacto versionado) y re-escanear de forma retroactiva → [06](docs/06-integracion-ci.md), [`rescan-sboms.sh`](scripts/rescan-sboms.sh)
- **Criterio de priorización explícito**: la severidad CVSS sola no decide nada → [05](docs/05-priorizacion-epss-kev-vex.md), [`triage.py`](scripts/triage.py)
- **Supresiones auditables**: cada `ignore` lleva motivo, responsable y caducidad. No hay "ignorar porque molesta" → [`.grype.yaml`](config/.grype.yaml)
- **Dónde miente la herramienta**: *backports* de distro, *matching* por CPE en Java, binarios estáticos → [07](docs/07-limitaciones-y-comparativa.md)
- **Modo offline / air-gapped** y fijado de la base de datos para auditorías reproducibles → [01](docs/01-conceptos-e-instalacion.md)

---

**Autor:** Saúl Cantó Carrión
Las herramientas son de [Anchore](https://github.com/anchore) (Apache-2.0).
