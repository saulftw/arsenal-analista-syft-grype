# 04 · Caso práctico: de una imagen heredada a un gate en CI

[⬅ Flujo de trabajo](03-flujo-de-trabajo.md) · [Índice](../README.md) · [Siguiente: Priorización avanzada ➡](05-priorizacion-epss-kev-vex.md)

## Escenario

> Un equipo de desarrollo hereda un servicio Python. La imagen se construyó hace años y nadie sabe bien qué lleva dentro. Antes de volver a desplegarla, seguridad tiene que: (1) inventariarla, (2) decir qué hay que arreglar **primero y por qué**, (3) documentar lo que no aplica, (4) verificar la corrección y (5) dejar un control automático para que no vuelva a pasar.

El laboratorio (`lab/vulnerable-app/`) reproduce el escenario con tres ecosistemas a la vez:

| Capa | Contenido | Qué quiero observar |
|---|---|---|
| SO | `python:3.8-slim-buster` (Debian 10, EOL) | Avisos de la distro, estados `wont-fix`, *backports* |
| Python | Django 3.2.0, PyYAML 5.3, requests 2.19, urllib3 1.23, Jinja2 2.10 | Matching por GitHub Advisories |
| Java | `log4j-core-2.14.1.jar` suelto en `/app/lib` | Un jar "olvidado" que **no está en ningún gestor de paquetes** → ¿lo ve Syft? |
| Repo | `package-lock.json` (lodash, minimist, axios) | Escaneo `dir:` sin imagen |

### Resultados reales de la ejecución (Syft 1.57.2 · Grype 0.122.1 · DB 2026-12-08)

| Métrica | Imagen vulnerable |
|---|---|
| Paquetes inventariados | 124 (93 `deb` · 16 `python` · 13 `binary` · 2 `java-archive`) |
| Hallazgos únicos (vuln + paquete + versión) | 294 |
| En CISA KEV | 2, ambos en `log4j-core 2.14.1` |
| Tipo de match | 109 `exact-direct` · 104 `exact-indirect` · **81 `cpe-match`** |
| Suprimidos por `wont-fix` | ~80 (ver la lección del paso 5b) |

Las cifras por prioridad (P1–P4), el diff y el gate están en [`evidencias/`](../evidencias/). Cambian cada día con la DB.

Todo el caso se reproduce con:

```bash
./scripts/run-lab.sh
```

y deja las salidas en [`evidencias/`](../evidencias/). Abajo explico cada paso y qué hay que mirar.

---

## Paso 0 · Trazabilidad

```bash
syft version; grype version; grype db status
```

**Por qué:** un informe de vulnerabilidades sin la fecha de la DB no se puede reproducir ni defender. Si alguien pregunta dentro de un mes "¿por qué no salió CVE-X?", la respuesta suele ser "porque no estaba en la DB de ese día". → `evidencias/00-versiones.txt`

## Paso 1-2 · Inventario

```bash
docker build -t arsenal-lab:vuln lab/vulnerable-app
syft docker:arsenal-lab:vuln --source-name arsenal-lab --source-version vuln \
  -o syft-json=evidencias/02-sbom.vuln.syft.json \
  -o cyclonedx-json=evidencias/02-sbom.vuln.cdx.json \
  -o table
```



**Qué mirar:**

```bash
jq -r '.artifacts[].type' evidencias/02-sbom.vuln.syft.json | sort | uniq -c | sort -rn
jq '.artifacts[] | select(.type=="java-archive") | {name, version, purl, locations: [.locations[].path]}' evidencias/02-sbom.vuln.syft.json
```

- Aparecen paquetes `deb` (SO), `python` (site-packages) y **`java-archive`**: Syft abre el jar y lee `META-INF/maven/.../pom.properties`, así que identifica `log4j-core 2.14.1` con su PURL Maven aunque nadie lo haya instalado con un gestor. Esto es lo que diferencia un inventario de verdad de un `pip freeze` o un `dpkg -l`.
- El jar se detecta por su contenido y no por el nombre del fichero: si alguien lo renombra a `utils.jar`, se sigue detectando.

## Paso 2b · El repositorio, sin imagen

```bash
syft dir:lab/vulnerable-app -o syft-json=evidencias/02-sbom.repo.syft.json
grype sbom:evidencias/02-sbom.repo.syft.json
```

Aquí aparecen lodash (*prototype pollution*), minimist y axios/follow-redirects, que **no están en la imagen** porque el Dockerfile no copia el frontend. Lección: **escanear el repo y escanear la imagen dan respuestas distintas**, y las dos hacen falta (el repo avisa antes, en la PR; la imagen dice lo que de verdad se despliega).

## Paso 3 · Detección

```bash
grype sbom:evidencias/02-sbom.vuln.syft.json -c config/.grype.yaml -o json --file evidencias/03-grype.vuln.json
grype sbom:evidencias/02-sbom.vuln.syft.json -c config/.grype.yaml --sort-by risk
```

![Grype ordenado por riesgo: Log4Shell arriba con KEV](../img/01-grype-risk.png)

**Qué mirar:**

1. **Arriba del todo, `GHSA-jfh8-c2jp-5v3q` (= CVE-2021-44228, Log4Shell) y `GHSA-7rjr-3q55-vv33` (= CVE-2021-45046)** sobre `log4j-core 2.14.1`, con EPSS del 100 % y la marca `(kev)`. Grype muestra el ID de GitHub Advisories porque es la fuente más específica para Maven; con `--by-cve` aparecen como CVE. De casi 300 hallazgos, estos dos son los que importan.
   Justo después viene `CVE-2024-2961` en `glibc` (EPSS 88 %, con fix de Debian): un buen ejemplo de vulnerabilidad del SO que sí merece P1.
2. **El volumen del SO**: Debian 10 aporta la mayoría de las filas. Muchas son `Low`/`Negligible` o `wont-fix`. Si se ordena por severidad o por cantidad, el ruido del SO tapa a Log4Shell.
3. **Tipo de match** (`evidencias/03b-tipos-match.txt`): con `match.java.using-cpes: false` en la config, log4j sale por GHSA (match exacto por coordenadas Maven) y no por CPE. Más fiable. Los 81 `cpe-match` vienen casi todos del **binario `python 3.8.17`** que Syft identifica por firma: Python 3.8 está EOL desde octubre de 2024 y acumula avisos sin parche en esa rama.
4. **Dependencias transitivas**: aparecen `sqlparse` y `asgiref` (las arrastra Django) y `setuptools`, `pip` y `wheel` (vienen con la imagen base). Ninguna está en `requirements.txt`, y aun así tienen avisos.

## Paso 4 · Priorización con criterio

```bash
python3 scripts/triage.py evidencias/03-grype.vuln.json --md evidencias/04-triage.vuln.md
```

`triage.py` aplica la regla de [docs/05](05-priorizacion-epss-kev-vex.md) (KEV → EPSS → severidad con fix) y le pone SLA a cada hallazgo. Lo que se espera:

| Prioridad | Qué cae aquí | Decisión |
|---|---|---|
| **P1 · 72 h** | Log4Shell (KEV), `CVE-2024-2961` de glibc y varios avisos de Django 3.2 con EPSS ≥ 10 % y fix | Bloquear despliegue. Mitigación inmediata si no se puede parchear ya |
| **P2 · 15 d** | Critical/High con fix en Django, PyYAML, requests, Jinja2 y paquetes del SO con fix | Ticket al equipo propietario |
| **P3 · 30 d** | Medium con fix · Critical/High del SO **sin fix** (Debian 10 está EOL) | El "sin fix" en una distro EOL es un mensaje en sí mismo: **cambiar la imagen base**, no parchear paquete a paquete |
| **P4** | Low/Negligible | Backlog. Se resuelven solos al cambiar de base |

La línea `Actualizar primero:` del resumen dice qué paquetes concentran más P1/P2. Es la lista que se le pasa a desarrollo: **pocas acciones que eliminan mucho riesgo**.

![Triage P1-P4 con SLA](../img/02-triage.png)

## Paso 5 · Lo que no aplica: VEX

PyYAML 5.3 tiene `GHSA-8q59-q68h-6hv4` (= `CVE-2020-14343`, Critical), que permite RCE con `full_load()`/`FullLoader`. Pero la app **solo** usa `yaml.safe_load()` ([`app.py`](../lab/vulnerable-app/app.py)). Compruebo antes de afirmarlo:

```bash
grep -rnE "full_load|FullLoader|yaml\.load\(" lab/vulnerable-app/ || echo "sin usos inseguros"
```

En lugar de un `ignore` silencioso, emito una declaración **OpenVEX** ([`vex/openvex.json`](../vex/openvex.json)) con estado `not_affected` y la justificación estándar `vulnerable_code_not_in_execute_path`. El nombre de la vulnerabilidad en el VEX es el **GHSA** (el ID con el que Grype reporta el hallazgo) y el CVE va como alias. Con solo el CVE, el VEX no se aplicaba: lo comprobé en la primera ejecución.

```bash
grype docker:arsenal-lab:vuln --vex evidencias/05-openvex.lab.json --show-suppressed
```

El hallazgo pasa a *suppressed* **con trazabilidad**: quién lo dice, por qué y cómo se comprobó. Ojo: **la dependencia se actualiza igualmente** en el paso 6. El VEX sirve para que no bloquee mientras tanto y para que no aparezca en el informe que va al cliente como "Critical abierto".

## Paso 5b · Auditoría de supresiones

```bash
grype sbom:evidencias/02-sbom.vuln.syft.json -c config/.grype.yaml -o json \
  | jq -r '.ignoredMatches[] | "\(.vulnerability.epss[0].epss // 0)\t\(.vulnerability.id)\t\(.artifact.name)"' | sort -gr | head
```

La regla de `.grype.yaml` que suprime lo marcado como `wont-fix` por Debian parecía razonable. Al ordenar lo suprimido por EPSS, arriba aparecen **`CVE-2023-50387` (KeyTrap, EPSS ~100 %)** en `libsystemd0` y **`CVE-2024-2511`** en OpenSSL (EPSS ~59 %). Es decir, la supresión escondía justo lo que más se explota. Lección: las supresiones se auditan, y "la distro no lo va a arreglar" es otro motivo más para cambiar de imagen base, no para dejar de mirarlo.

![Supresiones ordenadas por EPSS](../img/03-suprimidos.png)

## Paso 6-7 · Remediación y verificación

`Dockerfile.fixed`: base `python:3.12-slim-bookworm` + `apt-get upgrade`, dependencias actualizadas (Django 5.2 LTS, urllib3 2.8…), log4j 2.25.x.

> 🔁 **Lo que aprendí en la primera ejecución**: mi primera versión "corregida" (Django 5.1.4, urllib3 2.3.0, log4j 2.24.3, sin `apt-get upgrade`) **seguía bloqueada** por el gate: 22 hallazgos P1/P2. Eran versiones de hace un año, y desde entonces han salido avisos nuevos. Arreglar no es "subir de versión" una vez: es subir a la versión **que hoy no tiene avisos**, y verificarlo con un re-escaneo. Por eso existe el paso 7.

```bash
docker build -f lab/vulnerable-app/Dockerfile.fixed -t arsenal-lab:fixed lab/vulnerable-app
syft docker:arsenal-lab:fixed -o syft-json=evidencias/06-sbom.fixed.syft.json
grype sbom:evidencias/06-sbom.fixed.syft.json -o json --file evidencias/06-grype.fixed.json
python3 scripts/triage.py evidencias/06-grype.fixed.json --diff evidencias/03-grype.vuln.json
```

La salida `Corregidos: N · Nuevos: M · Persisten: K` (`evidencias/07-diff.txt`) es **la evidencia de cierre**. El diff compara por *(vulnerabilidad, paquete)* sin tener en cuenta la versión: si se actualiza Django y un aviso sigue afectando a la versión nueva, aparece como **persistente**, no como "corregido + nuevo". Que salgan `Nuevos` no es raro: una base nueva trae otras versiones de paquetes con sus propios avisos (normalmente Low/sin fix). Lo que hay que comprobar es que **no persista ningún P1/P2**.

![Antes y después: diff y gate](../img/04-antes-despues.png)

## Paso 8 · Que no vuelva a pasar

El workflow [`.github/workflows/sbom-grype.yml`](../.github/workflows/sbom-grype.yml) repite los pasos 2-4 en cada PR:

- El SBOM se guarda como artefacto (lo usa el re-escaneo nocturno).
- Los hallazgos con fix van a **GitHub Code Scanning** (SARIF).
- El **gate** lo decide `triage.py --gate --gate-on P1,P2`, no un umbral CVSS: la imagen vulnerable queda **bloqueada** y la corregida **pasa** (`evidencias/08-gate.txt`).



---

## Conclusiones del caso

1. **El riesgo real estaba en un jar que no gestionaba nadie**, no en los cientos de avisos del SO. Sin un inventario a nivel de contenido (Syft) no se habría visto. Ordenando por severidad o volumen, se habría perdido entre el ruido.
2. **"Sin fix" en una distro EOL quiere decir "cambia la base"**. Gestionar hallazgo a hallazgo es perder el tiempo.
3. **VEX > ignore**: lo que no aplica se documenta con un estándar y se justifica con evidencia, y la dependencia se actualiza igualmente.
4. **El SBOM es el activo**: con él guardado, la próxima vez que salga un Log4Shell la pregunta "¿nos afecta?" se responde con [`cve-hunt.sh`](../scripts/cve-hunt.sh) en segundos.
