# 08 · Guía rápida para analistas que se incorporan

[⬅ Limitaciones](07-limitaciones-y-comparativa.md) · [Índice](../README.md)

> Una página. Si solo vas a leer un documento de este repo, que sea este.

## ✅ Cuándo usar Syft + Grype

| Situación | Comando |
|---|---|
| Me pasan una imagen y me preguntan "¿es segura?" | `grype <img> --sort-by risk` → y luego `triage.py` |
| Va a salir una release | `syft <img> -o syft-json=… -o cyclonedx-json=…` → guardar el SBOM con la release |
| Sale un 0-day mediático: "¿nos afecta?" | `scripts/cve-hunt.sh CVE-XXXX-YYYY ./sboms` |
| Un cliente pide el SBOM | `syft <img> -o spdx-json` o `cyclonedx-json` (pregunta cuál) |
| Revisar una PR que toca dependencias | `grype dir:. --only-fixed` |
| Entorno sin Internet | `grype db import` + `GRYPE_DB_AUTO_UPDATE=false` |

## ❌ Cuándo NO (o no solo)

- **Secretos, IaC, misconfiguración** → Trivy / Checkov / gitleaks.
- **Bugs en nuestro código** → SAST (Semgrep / CodeQL).
- **Pentest / explotabilidad real de un servicio** → Nuclei, Burp, etc. Grype dice "la versión es vulnerable", no "es explotable aquí".
- **Cumplimiento cloud** → Prowler / Security Hub.

## 🧭 Procedimiento estándar (5 pasos)

1. **Inventario**: `syft` → guardar SBOM (`syft-json` + `cyclonedx-json`).
2. **Detección**: `grype sbom:… -c config/.grype.yaml -o json`.
3. **Validar** lo raro: `grype explain`, mirar `matchDetails` (¿`cpe-match`?).
4. **Priorizar**: `scripts/triage.py` → P1 (72 h) / P2 (15 d) / P3 (30 d) / P4.
5. **Cerrar con evidencia**: re-escaneo + `triage.py --diff` (sin P1/P2 persistentes).

## ⚠️ Errores típicos (los he visto todos)

| Error | Consecuencia | Lo correcto |
|---|---|---|
| Ordenar por severidad y atacar "los Critical" | Se pierde el KEV que era "High" | `--sort-by risk` / `triage.py` |
| `--fail-on low` en el pipeline | Pipeline siempre rojo → nadie lo mira | Gate en P1/P2 |
| Suprimir por CVE a secas | Se oculta el mismo CVE en otro paquete | Acotar por paquete/versión + `reason` |
| No mirar la fecha de la DB | "No hay vulnerabilidades" con una DB de hace un mes | `grype db status` en cada informe |
| Escanear solo el repo | Se escapa la imagen base y lo copiado en el Dockerfile | Repo **y** imagen |
| Escanear solo la imagen | El aviso llega tarde, después del merge | Repo en la PR, imagen en el build |
| Usar `--only-fixed` en el informe de riesgo | Se esconde lo que no tiene parche | `--only-fixed` solo para el gate |
| Parchear paquete a paquete una base EOL | Trabajo infinito | Cambiar la imagen base |

## 🔗 Combinaciones que funcionan

| Combinación | Para qué |
|---|---|
| **Syft → Dependency-Track** | Inventario centralizado, re-evaluación continua y políticas por proyecto |
| **Grype + `triage.py` + SIEM** | Métricas de MTTR por prioridad y por equipo |
| **Grype + Trivy** (`--by-cve`) | Cruce de cobertura entre dos DBs distintas |
| **Syft + cosign** (`syft attest`) | SBOM firmado y verificable junto a la imagen (cadena de suministro / SLSA) |
| **Grype + vexctl** | Ciclo de "no nos afecta" documentado y estándar |
| **Grype + Nuclei** | Grype dice "versión vulnerable" → Nuclei comprueba si es **explotable** en el servicio desplegado |

## 📎 Chuleta mínima

```bash
syft IMG -o syft-json=sbom.json                     # inventario
grype sbom:sbom.json --sort-by risk                 # qué importa
grype sbom:sbom.json -o json --file g.json          # para procesar
python3 scripts/triage.py g.json --md triage.md     # decisión con SLA
grype sbom:sbom.json --only-fixed --fail-on high    # gate rápido
grype db status                                     # ¿DB fresca?
```
