# 01 · Conceptos e instalación

[⬅ Índice](../README.md) · [Siguiente: CheatSheet ➡](02-cheatsheet.md)

## 1. Qué hace cada pieza

```mermaid
flowchart LR
    subgraph Fuente["Fuente a analizar"]
        I[Imagen OCI / Docker]
        D[Directorio / repo]
        A[Archivo: jar, binario, tar]
    end
    S["Syft<br/>catalogadores"] --> SB[("SBOM<br/>CycloneDX / SPDX / syft-json")]
    I --> S
    D --> S
    A --> S
    SB --> G["Grype<br/>matcher"]
    DB[("Grype DB<br/>NVD · GHSA · distros · OSV<br/>+ EPSS + KEV")] --> G
    G --> R["Hallazgos<br/>table · json · sarif · cyclonedx · template"]
```

| Pieza | Rol | Nota de analista |
|---|---|---|
| **Syft** | Inventario: detecta paquetes del SO (apk, dpkg, rpm) y de lenguaje (pip, npm, gem, go modules, jar, cargo, nuget…) y también binarios conocidos por firma | Es la mitad que más se olvida. Si Syft no ve un componente, **Grype no podrá decir nada de él** |
| **Grype** | *Matching* de paquetes contra la base de datos de vulnerabilidades | También puede escanear directamente (internamente llama a Syft), pero en producción conviene darle el SBOM |
| **Grype DB** | Base de datos SQLite que se descarga y actualiza sola (por defecto) | Agrega fuentes de vulnerabilidades de **distros** (Alpine secdb, Debian, Ubuntu, RHEL, Amazon Linux…) y de **lenguajes** (GitHub Advisories), más NVD. Las versiones recientes añaden **EPSS** y **KEV** |

## 2. Los tres tipos de *match* (y por qué importa)

Cada hallazgo en el JSON de Grype trae `matchDetails[].type`. Es lo primero que miro cuando un hallazgo "huele raro":

| Tipo | Qué significa | Fiabilidad |
|---|---|---|
| `exact-direct-match` | El paquete coincide por nombre/versión con un aviso de su propio ecosistema (p. ej. `apk` contra Alpine secdb) | ✅ Alta |
| `exact-indirect-match` | El paquete binario se asocia a su paquete fuente (p. ej. `libssl3` → `openssl`) y se casa por ahí | ✅ Alta |
| `cpe-match` | Coincidencia por CPE (cadena tipo NVD). Se usa cuando no hay fuente específica del ecosistema | ⚠️ **Fuente nº 1 de falsos positivos**, sobre todo en Java |

```bash
# ¿Cuántos hallazgos vienen solo por CPE?
grype sbom:sbom.json -o json | jq '[.matches[] | select(.matchDetails[0].type=="cpe-match")] | length'
```

## 3. Instalación (verificada, sin `curl | sh` a ciegas)

En entornos corporativos no ejecuto scripts remotos sin revisarlos. Lo que hago es descargar el *release*, verificar el checksum y, si hace falta, la firma.

```bash
# macOS / Linux con Homebrew
brew install syft grype

# Linux: release oficial + verificación de checksum
VER_G=$(curl -s https://api.github.com/repos/anchore/grype/releases/latest | jq -r .tag_name | tr -d v)
curl -sSLO "https://github.com/anchore/grype/releases/download/v${VER_G}/grype_${VER_G}_linux_amd64.tar.gz"
curl -sSLO "https://github.com/anchore/grype/releases/download/v${VER_G}/grype_${VER_G}_checksums.txt"
sha256sum -c --ignore-missing "grype_${VER_G}_checksums.txt"
tar -xzf "grype_${VER_G}_linux_amd64.tar.gz" grype && sudo install grype /usr/local/bin/
# (igual para syft cambiando grype → syft)

# Contenedor (sin instalar nada; útil en CI o en una máquina ajena)
docker run --rm -v /var/run/docker.sock:/var/run/docker.sock anchore/grype:latest alpine:3.18
```

Comprobación:

```bash
syft version && grype version
grype db status          # ubicación, fecha de construcción, esquema y si es válida
```

## 4. La base de datos: frescura, caché y modo offline

```bash
grype db status                 # ¿cuándo se construyó la DB que estoy usando?
grype db check                  # ¿hay una más nueva?
grype db update                 # forzar actualización
grype db list                   # DBs disponibles para descargar (para mirror offline)
grype db import ./vulnerability-db.tar.zst   # cargar una DB descargada previamente
```

**Variables que uso en CI y en auditorías:**

| Variable / config | Uso |
|---|---|
| `GRYPE_DB_CACHE_DIR=/ruta` | Cachear la DB entre jobs (evita descargar cada vez) |
| `GRYPE_DB_AUTO_UPDATE=false` | **Reproducibilidad**: el informe de auditoría se rehace con *la misma* DB |
| `GRYPE_DB_VALIDATE_AGE=true` + `max-allowed-built-age` | Fallar si la DB está demasiado vieja. Un escaneo con DB caducada da una falsa sensación de seguridad |
| `GRYPE_CHECK_FOR_APP_UPDATE=false` | Silenciar el aviso de versión nueva en pipelines |

> 💡 **Air-gapped**: en una máquina con Internet, `grype db list` + descarga del archivo; se lleva el `.tar.zst` a la red aislada y se hace `grype db import`. Junto con `GRYPE_DB_AUTO_UPDATE=false`, ya tienes escaneo offline completo.

## 5. Fuentes (`source`) que aceptan ambas herramientas

| Esquema | Ejemplo | Cuándo |
|---|---|---|
| *(sin esquema)* | `syft nginx:1.25` | Imagen: prueba daemon local y, si no, registry |
| `registry:` | `grype registry:ghcr.io/org/app:1.2.3` | Sin Docker instalado (CI, runners mínimos) |
| `docker:` / `podman:` | `syft docker:app:dev` | Imagen construida en local que aún no está en el registry |
| `docker-archive:` / `oci-archive:` | `syft docker-archive:img.tar` | Imagen exportada (`docker save`), evidencias forenses |
| `oci-dir:` | `syft oci-dir:./layout` | Salidas de buildkit / skopeo |
| `dir:` | `syft dir:.` | Repositorio de código (lockfiles) |
| `file:` | `syft file:app.jar` | Un artefacto suelto |
| `sbom:` (solo Grype) | `grype sbom:sbom.cdx.json` | **El modo recomendado**: escanear un SBOM ya generado |
| `purl:` (solo Grype) | `grype purl:purls.txt` | Lista de PURLs, p. ej. exportada de un inventario o de un proveedor |
