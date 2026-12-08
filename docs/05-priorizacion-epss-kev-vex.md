# 05 · Priorización avanzada: EPSS, KEV, VEX y supresiones auditables

[⬅ Caso práctico](04-caso-practico.md) · [Índice](../README.md) · [Siguiente: Integración CI/CD ➡](06-integracion-ci.md)

## 1. Por qué la severidad no basta

CVSS mide **lo grave que sería** si se explota. No dice **lo probable que es** que se explote, ni si **ya se está explotando**. En una imagen normal hay decenas de "High"; si todo es urgente, nada lo es.

| Señal | Qué responde | Fuente | En Grype |
|---|---|---|---|
| **Severidad (CVSS)** | ¿Cuánto daño haría? | NVD / proveedor | `vulnerability.severity`, `cvss[]` |
| **EPSS** | ¿Qué probabilidad hay de que se explote en los próximos 30 días? (0-1) | FIRST.org, diario | `vulnerability.epss[]`, `--sort-by epss` |
| **KEV** | ¿Hay explotación activa **confirmada**? | CISA, catálogo KEV | `vulnerability.knownExploited[]`, `--sort-by kev` |
| **Risk** | Combinación que calcula Grype | Grype | `vulnerability.risk`, `--sort-by risk` |
| **Fix disponible** | ¿Se puede actuar hoy? | Fuentes de la DB | `fix.state`, `fix.versions`, `--only-fixed` |
| **Contexto del activo** | ¿Está expuesto? ¿Datos sensibles? | **Tú** (no lo sabe ninguna herramienta) | — |

## 2. La regla que aplico (y que codifica `triage.py`)

```mermaid
flowchart TD
    A[Hallazgo] --> K{¿En CISA KEV?}
    K -- Sí --> P1["P1 · 72 h"]
    K -- No --> N{"¿Negligible / Unknown<br/>según la distro?"}
    N -- Sí --> P4["P4 · backlog"]
    N -- No --> E{"EPSS ≥ 10 %?"}
    E -- "Sí, con fix" --> P1
    E -- "Sí, sin fix" --> P3m["P3 · 30 días<br/>mitigar"]
    E -- No --> S{"Critical/High?"}
    S -- "Sí, con fix" --> P2["P2 · 15 días"]
    S -- "Sí, sin fix" --> P3a["P3 · 30 días<br/>mitigar / aceptar riesgo"]
    S -- No --> M{"Medium con fix?"}
    M -- Sí --> P3["P3 · 30 días"]
    M -- No --> P4
```

**Por qué estos umbrales:**

- **KEV siempre P1**: es el único dato que confirma explotación real. Para la administración federal de EE. UU. es obligatorio por la BOD 22-01, y es buena práctica para todos los demás.
- **Negligible/Unknown a P4 antes de mirar EPSS**: el EPSS se calcula por CVE, no por paquete. En el laboratorio, `CVE-2011-3389` (BEAST, de 2011) tiene un EPSS del 73 % y Debian la marca como *Negligible* en `libgnutls30`: el ataque es contra TLS 1.0 en navegadores y no aplica a una librería de un contenedor. Si EPSS mandara por sí solo, esto saldría como P1. **Este caso lo descubrí ejecutando el laboratorio**, y por eso la regla tiene este orden.
- **EPSS 10 %**: la mayoría de CVEs tiene un EPSS muy bajo (<1 %). Un 10 % deja fuera casi todo el ruido y conserva lo que de verdad se está atacando. Se puede ajustar con `--epss-p1`.
- **EPSS alto sin fix → P3 "mitigar"**: es urgente, pero un ticket de "actualiza" no lo resuelve. Hay que mitigar (WAF, quitar el paquete, aislar) o cambiar de base. Si fuera P1, el gate bloquearía sin que el desarrollador pudiera hacer nada.
- **"Critical sin fix" a P3 y no a P2**: por el mismo motivo. Tiene otro dueño y otro plazo.
- **Ajuste por contexto** (manual): un P2 en un servicio expuesto a Internet con datos personales sube a P1. Un P1 en una herramienta interna de build, sin red, puede bajar con justificación.

> 🧪 Comparar `--sort-by severity` con `--sort-by risk` sobre la imagen del laboratorio es la mejor demostración: con la primera, Log4Shell queda mezclado con decenas de "Critical/High" del SO; con la segunda, queda arriba.

## 3. VEX: documentar "no nos afecta" de forma estándar

**VEX** (*Vulnerability Exploitability eXchange*) es un documento en el que el **productor** declara el estado de una vulnerabilidad en su producto. Grype consume **OpenVEX**.

| Estado | Efecto en Grype | Cuándo |
|---|---|---|
| `not_affected` | Suprime el hallazgo | El código vulnerable no se usa / no es alcanzable / hay mitigación |
| `fixed` | Suprime el hallazgo | El proveedor lo ha parcheado (*backport*) aunque la versión no lo diga |
| `affected` | Lo mantiene / lo **añade** (con `--vex-add`) | Confirmación explícita |
| `under_investigation` | Lo mantiene | Análisis en curso |

**Justificaciones estándar para `not_affected`** (hay que usar una de estas):
`component_not_present` · `vulnerable_code_not_present` · `vulnerable_code_not_in_execute_path` · `vulnerable_code_cannot_be_controlled_by_adversary` · `inline_mitigations_already_exist`

```bash
grype docker:arsenal-lab:vuln --vex vex/openvex.json                    # aplica
grype docker:arsenal-lab:vuln --vex vex/openvex.json --show-suppressed  # auditoría: qué se ha suprimido
```

Para crear y mantener documentos VEX sin escribir el JSON a mano está [`vexctl`](https://github.com/openvex/vexctl):

```bash
vexctl create --product="arsenal-lab:vuln" --subcomponents="pkg:pypi/pyyaml@5.3" \
  --vuln="CVE-2020-14343" --status="not_affected" \
  --justification="vulnerable_code_not_in_execute_path" > vex/openvex.json
```

> ⚠️ El `@id` del producto tiene que coincidir con cómo Grype identifica la imagen escaneada (nombre, digest o PURL `pkg:oci/...`). Si el VEX "no hace nada", lo primero es revisar eso. `run-lab.sh` rellena el producto y el PURL del subcomponente directamente desde el SBOM para evitar este error.

## 4. VEX vs `ignore` en `.grype.yaml`

| | OpenVEX | `ignore:` en config |
|---|---|---|
| Estándar | ✅ Sí (lo leen otras herramientas) | ❌ Solo Grype |
| Viaja con el artefacto | ✅ Se puede adjuntar como attestation | ❌ Vive en el repo del consumidor |
| Justificación estructurada | ✅ Obligatoria | ⚠️ Campo `reason` libre |
| Granularidad | Producto + subcomponente + CVE | CVE, paquete (nombre/versión/tipo/ubicación), `fix-state`, namespace… |
| Uso típico | "No nos afecta" (análisis técnico) | Política de equipo (p. ej. `wont-fix` como riesgo aceptado) |

**Mis reglas para supresiones:**

1. Nunca suprimir solo por CVE: siempre acotado a **paquete** (y versión si se puede). Si mañana aparece el mismo CVE en otro paquete, tiene que salir.
2. Siempre `reason`, más responsable y fecha de revisión en un comentario.
3. Revisar periódicamente con `--show-suppressed`: si un componente cambia de versión, la supresión puede haber quedado obsoleta.
4. `fix-state: wont-fix` solo con un riesgo aceptado registrado. No es lo mismo "no se arreglará" que "no importa".
5. **Auditar lo suprimido ordenado por EPSS** (paso 5b del laboratorio). En la imagen del caso práctico, la regla general de `wont-fix` ocultaba `CVE-2023-50387` (KeyTrap, DoS en DNSSEC, EPSS ~100 %) en `libsystemd0` y `CVE-2024-2511` (OpenSSL, EPSS ~59 %). Una supresión general esconde riesgo que nadie ha aceptado de forma explícita.

## 5. Funciones poco conocidas que uso

| Función | Comando | Para qué |
|---|---|---|
| Explicar un match | `grype … -o json \| grype explain --id CVE-…` | Ver qué paquete, en qué ruta y por qué tipo de match. Imprescindible antes de declarar un falso positivo |
| Normalizar a CVE | `--by-cve` | Cruzar con otras herramientas (Trivy, Inspector, Dependency-Track) que usan otros IDs |
| Escanear PURLs | `grype purl:lista.txt` | Evaluar un inventario de un proveedor o una lista de dependencias sin tener el artefacto |
| Forzar distro | `--distro debian:12` | SBOMs de terceros sin metadato de SO (si no, los paquetes `deb` no se casan con nada → falsos negativos) |
| Plantillas | `-o template -t x.tmpl` | Informes Markdown/CSV/HTML a medida sin post-procesado |
| CycloneDX con vulns | `-o cyclonedx-json` | Un solo documento SBOM + vulnerabilidades (formato VDR) |
| Capas intermedias | `--scope all-layers` | Encontrar lo que se "borró" en una capa posterior pero sigue en la imagen |
