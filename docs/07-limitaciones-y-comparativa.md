# 07 · Limitaciones y comparativa

[⬅ Integración CI/CD](06-integracion-ci.md) · [Índice](../README.md) · [Siguiente: Guía rápida ➡](08-guia-rapida-onboarding.md)

> Conocer una herramienta es, sobre todo, saber **dónde se equivoca**.

## 1. Falsos positivos: dónde y cómo detectarlos

| Causa | Síntoma | Cómo lo verifico | Cómo lo trato |
|---|---|---|---|
| **Matching por CPE** (sobre todo Java y binarios) | CVE de un producto con nombre parecido; versiones absurdas | `matchDetails[].type == "cpe-match"` · `grype explain` | `match.java.using-cpes: false`; VEX `component_not_present` |
| **Backports de la distro** (RHEL, Debian, Ubuntu) | La versión "upstream" parece vulnerable, pero la distro ya aplicó el parche | Changelog del paquete (`rpm -q --changelog`, `apt changelog`) y *tracker* de la distro | Normalmente Grype lo resuelve con los datos de la distro (match `exact-*`). Si sale por CPE, VEX `fixed` |
| **Jars sombreados / fat jars** | La misma librería aparece varias veces o con la versión del jar contenedor | `locations[].path` con rutas anidadas (`app.jar:BOOT-INF/lib/...`) | Verificar la versión real dentro del jar |
| **Dependencias de desarrollo** en lockfiles | Hallazgos en paquetes que no llegan a producción | ¿Aparece también al escanear la **imagen**? | Escanear la imagen para el gate; `--exclude` en `dir:` |
| **Código vulnerable no alcanzable** | El paquete está, pero no se usa la función afectada | Revisión de código / grep (caso PyYAML) | VEX `vulnerable_code_not_in_execute_path` |

## 2. Falsos negativos: lo que Grype **no** verá

| Hueco | Por qué | Qué usar además |
|---|---|---|
| Binarios **compilados estáticamente** (Go/Rust sin metadatos, C/C++) | Syft identifica binarios Go por `buildinfo` y algunos conocidos por firma; un C compilado sin más no tiene versión detectable | Mantener SBOM desde el build (no desde el binario); escáneres de binarios |
| Software **copiado a mano** sin metadatos (`/opt/tool`, `curl \| tar`) | No hay paquete que catalogar | Revisar el Dockerfile; `--scope all-layers` |
| **DB desactualizada** | Grype solo conoce lo que hay en la DB | `validate-age` + `max-allowed-built-age` |
| **Distro no soportada** o SBOM sin info de SO | Los paquetes de SO no se casan | `--distro` |
| Vulnerabilidades **del propio código** | Grype es SCA, no SAST | Semgrep / CodeQL |
| **Secretos, IaC, misconfiguraciones** | Fuera de su alcance | Trivy (`config`, `secret`), Checkov, gitleaks |
| **Reachability** (¿se llama de verdad a la función vulnerable?) | No hace análisis de código | Herramientas con reachability (algunas comerciales) o revisión manual + VEX |
| **Runtime** (lo que se instala o descarga al arrancar) | Analiza el artefacto estático | Escaneo en runtime / EDR / Amazon Inspector sobre instancias |

## 3. Comparativa

| | **Syft + Grype** | **Trivy** | **OSV-Scanner** | **Amazon Inspector** | **Snyk (Open Source / Container)** |
|---|---|---|---|---|---|
| Licencia / coste | OSS (Apache-2.0) | OSS (Apache-2.0) | OSS (Apache-2.0) | Servicio AWS de pago | Comercial (plan gratuito limitado) |
| Separación SBOM ↔ escaneo | ✅ **Nativa** (dos herramientas) | ✅ (`trivy sbom`) | ✅ (lee SBOMs) | ⚠️ Exporta SBOM | ⚠️ |
| Imágenes de contenedor | ✅ | ✅ | ✅ (más reciente) | ✅ (ECR) | ✅ |
| Lenguajes / lockfiles | ✅ Amplio | ✅ Amplio | ✅ Amplio | ✅ | ✅ |
| Secretos / IaC / misconfig | ❌ | ✅ | ❌ | ⚠️ Parcial | ⚠️ (otros productos) |
| EPSS / KEV en la salida | ✅ | ⚠️ (según versión / vía integraciones) | ❌ | ✅ | ✅ (señales propias) |
| VEX | ✅ OpenVEX | ✅ OpenVEX / CycloneDX VEX | ⚠️ | ❌ | ⚠️ |
| Re-escaneo continuo | Con scripts / Dependency-Track | Con scripts / Trivy Operator | Con scripts | ✅ Automático en AWS | ✅ Automático |
| Offline / air-gapped | ✅ `db import` | ✅ | ✅ | ❌ | ❌ |
| Fuente de datos | Propia agregada (distros + GHSA + NVD + …) | Propia agregada | OSV.dev | AWS | Propia (curada) |

*Las capacidades evolucionan rápido: revisa la documentación de cada una antes de decidir.*

### ¿Cuándo elijo cuál?

- **Syft + Grype**: quiero el **SBOM como artefacto de primera clase** (supply chain, clientes que lo piden, re-escaneo retroactivo, entornos offline) y priorizar con EPSS/KEV/VEX desde la CLI.
- **Trivy**: quiero **una sola herramienta** que cubra vulnerabilidades, secretos e IaC en el mismo paso de CI. En la práctica es la alternativa directa, y muchos equipos usan Trivy en el pipeline y Syft para el SBOM formal.
- **OSV-Scanner**: proyectos de código abierto centrados en dependencias de lenguaje, con datos de OSV.dev y su *guided remediation*.
- **Amazon Inspector**: carga en AWS (ECR, EC2, Lambda) con escaneo **continuo y gestionado**, sin mantener nada.
- **Snyk**: cuando se quiere plataforma comercial con PRs automáticas de fix y soporte.

> **Doble escáner**: cruzar Grype y Trivy (`--by-cve` en Grype para normalizar IDs) es una buena forma de encontrar huecos de cobertura. Lo que solo detecta uno de los dos casi siempre es un falso positivo por CPE o un falso negativo por falta de datos en una de las DBs. Merece la pena investigar ambos.
