#!/usr/bin/env bash
# Reproduce el caso práctico (docs/04) de principio a fin y deja todo en evidencias/.
# Requisitos: docker, syft, grype, jq, python3
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
LAB="$ROOT/lab/vulnerable-app"
OUT="$ROOT/evidencias"
CFG="$ROOT/config/.grype.yaml"
IMG_VULN="arsenal-lab:vuln"
IMG_FIX="arsenal-lab:fixed"

for bin in docker syft grype jq python3; do
  command -v "$bin" >/dev/null || { echo "Falta $bin" >&2; exit 2; }
done
mkdir -p "$OUT"

step() { printf '\n\033[1;34m==> %s\033[0m\n' "$*"; }

step "0 · Versiones y estado de la base de datos (trazabilidad del informe)"
{ syft version; echo; grype version; echo; grype db status; } | tee "$OUT/00-versiones.txt"

step "1 · Build de la imagen vulnerable"
docker build -q -t "$IMG_VULN" "$LAB" >/dev/null
docker image inspect "$IMG_VULN" --format '{{.Id}}' | tee "$OUT/01-image-id.txt"

step "2 · Inventario (SBOM) — se cataloga una sola vez"
syft "docker:$IMG_VULN" \
  --source-name arsenal-lab --source-version vuln \
  -o syft-json="$OUT/02-sbom.vuln.syft.json" \
  -o cyclonedx-json="$OUT/02-sbom.vuln.cdx.json" \
  -o table | tee "$OUT/02-sbom.vuln.table.txt"

echo "Paquetes por tipo:"
jq -r '.artifacts[].type' "$OUT/02-sbom.vuln.syft.json" | sort | uniq -c | sort -rn | tee "$OUT/02-paquetes-por-tipo.txt"

step "2b · Repo de código (lockfiles) — sin imagen"
# Se excluyen los ficheros de la versión corregida para que el escaneo refleje solo la app vulnerable
syft "dir:$LAB" --source-name arsenal-lab-repo --source-version vuln \
  --exclude './requirements.fixed.txt' --exclude './Dockerfile.fixed' \
  -o syft-json="$OUT/02-sbom.repo.syft.json"
grype "sbom:$OUT/02-sbom.repo.syft.json" -o table | tee "$OUT/02b-grype.repo.table.txt"

step "3 · Detección sobre el SBOM (sin gate: si falla aquí es un error real)"
# Nota: Grype usa el ID de la fuente más específica (GHSA para Python/Java); --by-cve lo normaliza a CVE en informes
grype "sbom:$OUT/02-sbom.vuln.syft.json" -c "$CFG" -o json  --file "$OUT/03-grype.vuln.json"
grype "sbom:$OUT/02-sbom.vuln.syft.json" -c "$CFG" -o sarif --file "$OUT/03-grype.vuln.sarif"
grype "sbom:$OUT/02-sbom.vuln.syft.json" -c "$CFG" --sort-by risk -o table | tee "$OUT/03-grype.vuln.risk.txt"

step "3b · Calidad del match: ¿cuánto viene por CPE?"
jq -r '.matches[].matchDetails[0].type' "$OUT/03-grype.vuln.json" | sort | uniq -c | tee "$OUT/03b-tipos-match.txt"

step "4 · Priorización con criterio propio (KEV > EPSS > severidad) + SLA"
python3 "$ROOT/scripts/triage.py" "$OUT/03-grype.vuln.json" --md "$OUT/04-triage.vuln.md" | tee "$OUT/04-triage.vuln.txt"

step "4b · Informe desde plantilla Go"
grype "sbom:$OUT/02-sbom.vuln.syft.json" -c "$CFG" -o template -t "$ROOT/templates/report.md.tmpl" --file "$OUT/04b-informe.vuln.md"
grype "sbom:$OUT/02-sbom.vuln.syft.json" -c "$CFG" -o template -t "$ROOT/templates/findings.csv.tmpl" --file "$OUT/04b-hallazgos.vuln.csv"

step "5 · VEX: PyYAML CVE-2020-14343 no explotable (la app solo usa safe_load)"
DIGEST_PURL="$(jq -r '.source.metadata.imageID' "$OUT/02-sbom.vuln.syft.json")"
PYYAML_PURL="$(jq -r '.artifacts[] | select((.name|ascii_downcase)=="pyyaml") | .purl' "$OUT/02-sbom.vuln.syft.json" | head -1)"
jq --arg img "$IMG_VULN" --arg sub "$PYYAML_PURL" \
   '.statements[0].products[0]["@id"]=$img | .statements[0].products[0].subcomponents[0]["@id"]=$sub' \
   "$ROOT/vex/openvex.json" > "$OUT/05-openvex.lab.json"
echo "imageID: $DIGEST_PURL · subcomponente: $PYYAML_PURL"
grype "docker:$IMG_VULN" -c "$CFG" --vex "$OUT/05-openvex.lab.json" -o json --file "$OUT/05-grype.vuln.vex.json"
N_VEX="$(jq '[.ignoredMatches[]? | select(.vulnerability.id=="GHSA-8q59-q68h-6hv4")] | length' "$OUT/05-grype.vuln.vex.json")"
echo "Hallazgos de PyYAML suprimidos por VEX: $N_VEX" | tee "$OUT/05-vex-resultado.txt"
grype "docker:$IMG_VULN" -c "$CFG" --vex "$OUT/05-openvex.lab.json" --show-suppressed -o table \
  | grep -E 'NAME|GHSA-8q59-q68h-6hv4' | tee -a "$OUT/05-vex-resultado.txt" || true

step "5b · Auditoría de supresiones: ¿qué escondía la regla wont-fix?"
# Lección: una supresión general puede ocultar vulnerabilidades con EPSS muy alto
grype "sbom:$OUT/02-sbom.vuln.syft.json" -c "$CFG" -o json \
  | jq -r '.ignoredMatches[] | [(.vulnerability.epss[0].epss // 0), .vulnerability.id, .vulnerability.severity, "\(.artifact.name)@\(.artifact.version)"] | @tsv' \
  | sort -t$'\t' -k1,1 -gr | awk -F'\t' '{printf "%6.1f%%  %-16s %-10s %s\n", $1*100, $2, $3, $4}' | head -10 \
  | tee "$OUT/05b-suprimidos-por-epss.txt" || true

step "6 · Remediación: build de la imagen corregida"
docker build -q --no-cache -f "$LAB/Dockerfile.fixed" -t "$IMG_FIX" "$LAB" >/dev/null
syft "docker:$IMG_FIX" --source-name arsenal-lab --source-version fixed -o syft-json="$OUT/06-sbom.fixed.syft.json"
grype "sbom:$OUT/06-sbom.fixed.syft.json" -c "$CFG" -o json --file "$OUT/06-grype.fixed.json"
python3 "$ROOT/scripts/triage.py" "$OUT/06-grype.fixed.json" --md "$OUT/06-triage.fixed.md" | tee "$OUT/06-triage.fixed.txt"

step "7 · Verificación: diff antes/después"
python3 "$ROOT/scripts/triage.py" "$OUT/06-grype.fixed.json" --diff "$OUT/03-grype.vuln.json" | tee "$OUT/07-diff.txt"

step "8 · Gate (lo que haría el pipeline)"
if python3 "$ROOT/scripts/triage.py" "$OUT/03-grype.vuln.json" --gate >/dev/null; then echo "vuln:  PASA"; else echo "vuln:  BLOQUEADA"; fi | tee "$OUT/08-gate.txt"
if python3 "$ROOT/scripts/triage.py" "$OUT/06-grype.fixed.json" --gate >/dev/null; then echo "fixed: PASA"; else echo "fixed: BLOQUEADA"; fi | tee -a "$OUT/08-gate.txt"

step "Hecho. Evidencias en $OUT"
ls -1 "$OUT"
