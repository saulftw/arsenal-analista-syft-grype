# 02 · CheatSheet comentado

[⬅ Conceptos](01-conceptos-e-instalacion.md) · [Índice](../README.md) · [Siguiente: Flujo de trabajo ➡](03-flujo-de-trabajo.md)

> Leyenda: 🟢 uso diario · 🟡 uso avanzado · 🔴 cuidado (puede ocultar riesgo)

---

## SYFT — Inventario

### Generación básica

```bash
syft alpine:3.18                                   # 🟢 tabla legible: nombre, versión, tipo
syft alpine:3.18 -o syft-json=sbom.syft.json       # 🟢 formato nativo, el más completo (lo prefiero para Grype)
syft alpine:3.18 -o cyclonedx-json=sbom.cdx.json   # 🟢 estándar OWASP, el que pide Dependency-Track
syft alpine:3.18 -o spdx-json=sbom.spdx.json       # 🟢 estándar Linux Foundation / ISO 5962, el habitual en compliance
```

**Varios formatos en una sola pasada** (la imagen solo se cataloga una vez):

```bash
syft app:1.4.2 \
  -o syft-json=sbom/app-1.4.2.syft.json \
  -o cyclonedx-json=sbom/app-1.4.2.cdx.json \
  -o spdx-json=sbom/app-1.4.2.spdx.json \
  -o table          # además, resumen por pantalla
```

### Alcance y precisión

```bash
syft app:1.4.2 --scope all-layers      # 🟡 cataloga TODAS las capas, no solo el filesystem final
syft app:1.4.2 --platform linux/arm64  # 🟡 imagen multi-arch: elige la arquitectura que despliegas
syft dir:. --exclude './**/node_modules' --exclude './**/test/**'   # 🟡 quitar ruido (rutas relativas, empiezan por ./)
syft app:1.4.2 --source-name app --source-version 1.4.2              # 🟡 metadatos limpios en el SBOM (importante para Dependency-Track)
```

> 🔎 **`--scope all-layers` en análisis forense/hunting**: si alguien instala `curl` en una capa y lo borra en la siguiente, con `squashed` (por defecto) no se ve. Con `all-layers` sí, y el binario sigue estando en la imagen (en la capa). Para el *gate* de CI uso `squashed`; para investigar uso `all-layers`.

### Catalogadores

```bash
syft cataloger list                                     # 🟡 qué catalogadores existen y cuáles están activos
syft dir:. --select-catalogers "+sbom-cataloger"        # 🟡 añadir uno: ingiere SBOMs que vengan dentro del artefacto
syft dir:. --select-catalogers "-binary"                # 🟡 quitar uno (p. ej. si da falsos positivos)
syft dir:. --override-default-catalogers python,javascript   # 🟡 solo estos (escaneos rápidos y dirigidos)
```

### Utilidades

```bash
syft convert sbom.syft.json -o cyclonedx-json=sbom.cdx.json   # 🟡 convertir sin volver a catalogar
syft attest --key cosign.key app:1.4.2 -o cyclonedx-json      # 🟡 SBOM firmado como attestation in-toto (cosign)
syft app:1.4.2 -o json | jq '.artifacts[] | {name, version, type, purl}'    # 🟢 consultar el inventario
syft app:1.4.2 -o json | jq -r '.artifacts[].licenses[]?.value' | sort | uniq -c | sort -rn   # 🟡 inventario de licencias
```

---

## GRYPE — Vulnerabilidades

### Escaneo

```bash
grype alpine:3.18                   # 🟢 escaneo directo (cataloga + busca)
grype sbom:sbom.syft.json           # 🟢 ✅ modo recomendado: sobre SBOM guardado
syft app:1.4.2 -o json | grype      # 🟢 pipe (sin ficheros intermedios)
grype dir:.                         # 🟢 repo de código (lockfiles: requirements, package-lock, pom, go.sum…)
grype registry:ghcr.io/org/app:1.4.2   # 🟢 sin daemon de Docker
```

### Salidas

```bash
grype sbom:s.json -o table                           # 🟢 humano
grype sbom:s.json -o json --file grype.json          # 🟢 máquina (triage, SIEM, scripts)
grype sbom:s.json -o sarif --file grype.sarif        # 🟢 GitHub Code Scanning / IDEs
grype sbom:s.json -o cyclonedx-json --file vex.cdx.json  # 🟡 SBOM + vulnerabilidades en un solo documento
grype sbom:s.json -o template -t templates/report.md.tmpl --file informe.md   # 🟡 plantilla Go propia
```

### Filtrado y priorización

```bash
grype sbom:s.json --only-fixed              # 🟢 solo lo que SE PUEDE arreglar hoy (accionable)
grype sbom:s.json --only-notfixed           # 🟡 lo que no tiene fix → mitigación/aceptación de riesgo
grype sbom:s.json --ignore-states wont-fix  # 🟡 ocultar lo que la distro ha marcado como "no se arreglará"
grype sbom:s.json --sort-by risk            # 🟢 ordenar por riesgo (combina severidad + EPSS + KEV)
grype sbom:s.json --sort-by epss            # 🟡 ordenar por probabilidad de explotación
grype sbom:s.json --sort-by kev             # 🟡 primero lo explotado activamente (CISA KEV)
grype sbom:s.json --by-cve                  # 🟡 normaliza IDs a CVE (GHSA-xxxx → CVE-xxxx) para cruzar con otras fuentes
```

### Gate (romper el build)

```bash
grype sbom:s.json --fail-on high                     # 🟢 exit code 1 si hay High o Critical
grype sbom:s.json --fail-on critical --only-fixed    # 🟢 mi gate por defecto: crítico Y arreglable
echo $?                                              # 0 = pasa · distinto de 0 = hallazgos ≥ umbral O error
```

> ⚠️ Con `--fail-on`, tanto "hay hallazgos" como "la herramienta ha fallado" (DB no descargada, imagen no encontrada…) dan código distinto de 0. En el pipeline separo las dos cosas: **primero** genero el JSON sin `--fail-on` (si falla, es un error real) y **después** decido el gate sobre el JSON con `triage.py --gate` o `jq`. Así un fallo de red no se confunde con una vulnerabilidad, y un `|| true` no se traga los errores.

### Supresión y VEX

```bash
grype sbom:s.json --vex vex/openvex.json             # 🟡 aplica declaraciones OpenVEX (not_affected / fixed)
grype sbom:s.json --show-suppressed                  # 🟡 muestra también lo suprimido (auditoría)
grype sbom:s.json -c config/.grype.yaml              # 🟢 config con reglas ignore documentadas
```

### Investigación de un hallazgo

```bash
grype sbom:s.json -o json | grype explain --id CVE-2023-44487   # 🟡 por qué ha hecho match: paquete, ubicación, tipo de match
grype db search CVE-2021-44228                       # 🟡 qué paquetes/versiones afecta según la DB local
grype sbom:s.json -o json | jq -r '.matches[] | select(.vulnerability.id=="CVE-2023-44487") | .artifact.locations[].path'
```

### Forzar / ayudar al matching

```bash
grype file:./bin/app --add-cpes-if-none              # 🟡 genera CPEs si el paquete no trae ninguno (más cobertura, más ruido)
grype sbom:s.json --distro debian:12                 # 🟡 fuerza la distro (SBOMs de terceros sin metadato de SO)
grype app:1.4.2 --scope all-layers                   # 🟡 incluye capas intermedias
```

### Base de datos

```bash
grype db status | check | update | list | import <archivo>
GRYPE_DB_AUTO_UPDATE=false grype sbom:s.json         # 🟡 reproducible (auditoría)
```

### 🔴 Cosas que NO hago

| Comando | Por qué no |
|---|---|
| `grype img --fail-on low` | El pipeline queda siempre en rojo, el equipo se acostumbra y deja de mirarlo |
| `grype img ... \|\| true` | Se traga también los errores (`exit 2`). Si no quieres bloquear, quita `--fail-on` |
| Poner `ignore:` sin `reason` | Supresión sin dueño ni fecha = riesgo aceptado que nadie aceptó |
| `--only-fixed` en el informe de auditoría | Esconde riesgo real sin parche. Solo vale para el gate, no para el inventario de riesgo |
| Escanear con la DB de hace semanas | Falso negativo garantizado. Usar `validate-age` |

---

## jq — consultas que uso a diario

```bash
# Recuento por severidad
jq -r '.matches[].vulnerability.severity' grype.json | sort | uniq -c | sort -rn

# Top paquetes que más vulnerabilidades concentran (¿qué actualizar primero?)
jq -r '.matches[] | "\(.artifact.name)@\(.artifact.version)"' grype.json | sort | uniq -c | sort -rn | head

# Solo lo que está en el catálogo KEV de CISA
jq -r '.matches[] | select((.vulnerability.knownExploited // []) | length > 0) | .vulnerability.id' grype.json | sort -u

# EPSS > 10 %
jq -r '.matches[] | . as $m | .vulnerability.epss[]? | select(.epss > 0.1) | "\($m.vulnerability.id)\t\(.epss)\t\($m.artifact.name)"' grype.json

# Versión a la que actualizar para cada paquete
jq -r '.matches[] | select(.vulnerability.fix.state=="fixed") | "\(.artifact.name) \(.artifact.version) -> \(.vulnerability.fix.versions | join(","))"' grype.json | sort -u
```

> Para la priorización completa con SLA está [`scripts/triage.py`](../scripts/triage.py).
