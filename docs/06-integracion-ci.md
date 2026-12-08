# 06 · Integración en CI/CD

[⬅ Priorización](05-priorizacion-epss-kev-vex.md) · [Índice](../README.md) · [Siguiente: Limitaciones y comparativa ➡](07-limitaciones-y-comparativa.md)

## 1. Arquitectura

```mermaid
flowchart LR
    subgraph PR["En cada PR / push"]
        B[Build] --> S[Syft → SBOM]
        S --> G[Grype → JSON + SARIF]
        G --> T{"triage.py --gate"}
        T -- P1/P2 --> X[❌ Bloquear]
        T -- OK --> OK[✅ Merge / deploy]
        G --> CS[GitHub Code Scanning]
    end
    S --> ST[("SBOMs<br/>artefactos / release /<br/>attestation OCI")]
    subgraph N["Cada noche"]
        ST --> R[rescan-sboms.sh<br/>DB del día]
        R --> AL[Alerta si hay P1 nuevos]
    end
    ST --> DT["Dependency-Track<br/>(opcional)"]
```

## 2. Decisiones de diseño (y por qué)

| Decisión | Motivo |
|---|---|
| **SBOM primero, escaneo después** | El SBOM se reutiliza (re-escaneo nocturno, `cve-hunt.sh`, Dependency-Track). Escanear la imagen directamente obliga a tenerla y a volver a hacer pull |
| **`fail-build: false` en el escaneo** | Separar "la herramienta ha fallado" de "hay vulnerabilidades". El gate se decide en otro paso |
| **Gate con `triage.py`, no con `severity-cutoff`** | El gate por CVSS bloquea por ruido y deja pasar un Medium que está en KEV. El gate por KEV/EPSS/fix bloquea lo que importa |
| **SARIF con `only-fixed`** | Code Scanning es para el desarrollador: le enseño lo que puede arreglar. Lo que no tiene fix va al informe de riesgo, no a su bandeja |
| **Re-escaneo nocturno** | La mayoría de CVEs relevantes se publican **después** del despliegue. Un pipeline que solo escanea en el build se queda ciego al día siguiente |
| **Cache de la DB** (`GRYPE_DB_CACHE_DIR` + `actions/cache`) | Menos tiempo y menos dependencia de la red en cada job |

## 3. Workflows incluidos

- [`.github/workflows/sbom-grype.yml`](../.github/workflows/sbom-grype.yml): build → SBOM → SARIF → JSON → triage + gate → resumen en la ejecución.
- [`.github/workflows/nightly-rescan.yml`](../.github/workflows/nightly-rescan.yml): re-escanea `sboms/` con la DB del día.

Resultado del gate en el *job summary* (lo que ve quien revisa la PR): la tabla de `triage.md` con prioridad, SLA y motivo de cada hallazgo.

## 4. Fuera de GitHub

**GitLab CI**

```yaml
grype:
  image: alpine:3.20
  stage: test
  variables:
    GRYPE_DB_CACHE_DIR: "$CI_PROJECT_DIR/.grype-db"
  cache:
    key: grype-db
    paths: [.grype-db]
  before_script:
    - apk add --no-cache syft grype python3   # o instalar desde release verificada
  script:
    - syft "$CI_REGISTRY_IMAGE:$CI_COMMIT_SHA" -o syft-json=sbom.syft.json -o cyclonedx-json=gl-sbom.cdx.json
    - grype sbom:sbom.syft.json -o json --file grype.json
    - python3 scripts/triage.py grype.json --md triage.md --gate
  artifacts:
    when: always
    paths: [sbom.syft.json, grype.json, triage.md]
    reports:
      cyclonedx: gl-sbom.cdx.json
```

**Pre-commit / local** (aviso temprano en lockfiles, sin bloquear):

```bash
grype dir:. --only-fixed --fail-on high -q || echo "⚠️ dependencias con High/Critical arreglables"
```

## 5. Hacia dónde llevarlo

- **Firmar el SBOM** y publicarlo junto a la imagen: `syft attest` / `cosign attest --type cyclonedx`. Así el consumidor puede verificar que el SBOM corresponde a esa imagen y no a otra.
- **Dependency-Track**: subir el CycloneDX de cada release para tener inventario + vulnerabilidades + políticas en un portal, con re-evaluación continua.
- **SIEM**: la salida JSON de `triage.py --json` se puede ingerir directamente (un documento por hallazgo, con `priority`, `sla` y `kev`) para hacer dashboards de tiempo de remediación (MTTR) por equipo.
