#!/usr/bin/env bash
# Re-escanea un histórico de SBOMs con la DB más reciente.
# Caso de uso: "ha salido un CVE nuevo, ¿qué de lo que tenemos desplegado está afectado?"
# No necesita las imágenes ni acceso a los registries: solo los SBOMs guardados.
#
# Uso: rescan-sboms.sh <dir_sboms> [salida_dir]
set -euo pipefail

SBOM_DIR="${1:?Uso: $0 <dir_sboms> [salida_dir]}"
OUT="${2:-rescan-$(date +%Y%m%d)}"
TRIAGE="$(dirname "$0")/triage.py"
mkdir -p "$OUT"

grype db update >/dev/null
grype db status | tee "$OUT/db-status.txt"

shopt -s nullglob globstar
total=0; blocked=0
for sbom in "$SBOM_DIR"/**/*.syft.json "$SBOM_DIR"/**/*.cdx.json; do
  name="$(basename "${sbom%.*.json}")"
  grype "sbom:$sbom" -o json --file "$OUT/$name.grype.json"
  total=$((total+1))
  if ! python3 "$TRIAGE" "$OUT/$name.grype.json" --gate --gate-on P1 >/dev/null 2>&1; then
    blocked=$((blocked+1))
    echo "⚠️  $name tiene hallazgos P1 (KEV / EPSS alto)"
  fi
done
echo "SBOMs re-escaneados: $total · con P1: $blocked · resultados en $OUT/"
