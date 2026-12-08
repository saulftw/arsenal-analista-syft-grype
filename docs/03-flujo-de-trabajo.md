# 03 · Flujo de trabajo

[⬅ CheatSheet](02-cheatsheet.md) · [Índice](../README.md) · [Siguiente: Caso práctico ➡](04-caso-practico.md)

## 1. Metodología de principio a fin

Las fases siguen el ciclo clásico de gestión de vulnerabilidades (identificar → evaluar → tratar → verificar → informar), aplicado a artefactos de software.

```mermaid
flowchart TD
    A([Nuevo artefacto:<br/>imagen, release, repo]) --> B["<b>1 · Inventario</b><br/>syft → SBOM<br/>(cyclonedx + syft-json)"]
    B --> B2[("Almacén de SBOMs<br/>versionado por release")]
    B2 --> C["<b>2 · Detección</b><br/>grype sbom:… -o json"]
    C --> D{"<b>3 · Validación</b><br/>¿match fiable?"}
    D -- "cpe-match dudoso /<br/>backport de distro" --> D1["Verificar: grype explain,<br/>changelog del paquete,<br/>aviso de la distro"]
    D1 -- "Falso positivo" --> V["Documentar:<br/>OpenVEX not_affected<br/>o ignore con reason + caducidad"]
    D1 -- "Real" --> E
    D -- "exact-match" --> E{"<b>4 · Priorización</b><br/>KEV · EPSS · severidad ·<br/>exposición del activo"}
    E -- "P1: KEV o EPSS alto<br/>en activo expuesto" --> F1["Parchear < 72 h<br/>o mitigar ya"]
    E -- "P2: Critical/High<br/>con fix" --> F2["Ticket con SLA 15 días"]
    E -- "P3: sin fix /<br/>bajo riesgo" --> F3["Backlog / aceptación<br/>de riesgo formal"]
    F1 --> G["<b>5 · Remediación</b><br/>actualizar base, dependencia<br/>o reconstruir"]
    F2 --> G
    G --> H["<b>6 · Verificación</b><br/>nuevo SBOM + re-escaneo<br/>(diff antes/después)"]
    H --> I["<b>7 · Informe</b><br/>triage.py → Markdown/CSV<br/>SARIF → Code Scanning"]
    V --> I
    F3 --> I
    B2 -. "nightly: DB nueva,<br/>mismos SBOMs" .-> C

    classDef phase fill:#e8f0fe,stroke:#1a73e8,color:#000;
    class B,C,G,H,I phase;
```

La flecha punteada del almacén de SBOMs a la detección es lo que diferencia esta metodología de "escanear al hacer build". **Los CVE se publican después del despliegue.** Con SBOMs guardados, el re-escaneo nocturno detecta el CVE nuevo en lo que **ya está en producción**, sin reconstruir ni volver a tocar los registries.

## 2. Qué herramienta en qué fase

| Fase | Herramienta / comando | Entregable |
|---|---|---|
| 1 Inventario | `syft <img> -o cyclonedx-json=… -o syft-json=…` | SBOM versionado |
| 2 Detección | `grype sbom:… -o json` | `grype.json` |
| 3 Validación | `grype explain`, `jq '.matchDetails'`, `grype db search` | Lista de FP con justificación |
| 4 Priorización | `--sort-by risk`, `scripts/triage.py` | Lista P1/P2/P3 con SLA |
| 5 Remediación | (fuera de la herramienta) actualización de imagen base / deps | PR / nueva imagen |
| 6 Verificación | `scripts/run-lab.sh` → diff de JSONs | Evidencia antes/después |
| 7 Informe | `-o sarif`, `-o template`, `triage.py --md` | Informe + Code Scanning |
| Continuo | `scripts/rescan-sboms.sh`, `.github/workflows/nightly-rescan.yml` | Alertas de CVEs nuevos |

## 3. Mapa mental

```mermaid
mindmap
  root((Syft + Grype))
    Inventario · Syft
      Fuentes
        registry: / docker: / oci-archive:
        dir: lockfiles
        file: jar · binario
      Formatos
        CycloneDX
        SPDX
        syft-json
      Precisión
        --scope all-layers
        --platform
        catalogadores
    Detección · Grype
      sbom: recomendado
      DB
        frescura validate-age
        offline db import
        reproducible auto-update=false
      Tipos de match
        exact-direct
        exact-indirect
        cpe ⚠
    Priorización
      KEV CISA
      EPSS
      --sort-by risk
      --only-fixed para el gate
      Contexto del activo
    Supresión
      OpenVEX
      ignore + reason + caducidad
      --show-suppressed
    Integración
      GitHub Actions
      SARIF · Code Scanning
      Dependency-Track
      SIEM JSON
    Límites
      backports distro
      binarios estáticos
      sin reachability
      no secretos · no IaC
```

## 4. Decisión rápida: ¿escaneo la imagen o el SBOM?

```mermaid
flowchart LR
    Q{¿Ya existe SBOM<br/>del artefacto?} -- Sí --> S1["grype sbom:…<br/>(segundos, sin pull)"]
    Q -- No --> Q2{¿Vas a volver a<br/>escanearlo?}
    Q2 -- "Sí (release, prod)" --> S2["syft → guardar SBOM<br/>→ grype sbom:…"]
    Q2 -- "No (prueba puntual)" --> S3["grype &lt;imagen&gt;<br/>directo"]
```
