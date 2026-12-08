#!/usr/bin/env python3
"""
triage.py — Priorización de hallazgos de Grype con criterio explícito y SLA.

Grype ya ordena por riesgo (--sort-by risk), pero en un equipo hace falta algo más:
una regla de prioridad escrita, igual para todos, que convierta hallazgos en
decisiones con plazo. Este script aplica esa regla sobre `grype -o json`.

Regla (de mayor a menor prioridad, gana la primera que se cumpla):
  P1 · 72 h   → en el catálogo CISA KEV
  P4 · backlog→ Negligible/Unknown (la distro ya lo ha evaluado como irrelevante)
  P1 · 72 h   → EPSS ≥ --epss-p1 (por defecto 0.10) CON fix disponible
  P3 · 30 d   → EPSS ≥ --epss-p1 SIN fix (mitigar: no se arregla con un ticket de "actualiza")
  P2 · 15 d   → Critical/High con fix disponible
  P3 · 30 d   → Medium con fix, o Critical/High SIN fix (mitigar / aceptar riesgo formalmente)
  P4 · backlog→ resto (Low…)

Además marca como "baja confianza" los hallazgos que solo vienen por cpe-match.

Uso:
  triage.py grype.json                       # resumen por consola
  triage.py grype.json --md informe.md       # informe Markdown
  triage.py grype.json --json triage.json    # salida estructurada (SIEM, ticketing)
  triage.py grype.json --gate                # exit 1 si hay P1 o P2 (configurable con --gate-on)
  triage.py nuevo.json --diff anterior.json  # qué se ha corregido / qué es nuevo

Solo usa la biblioteca estándar.
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from dataclasses import asdict, dataclass, field
from pathlib import Path

SEV_ORDER = ["Critical", "High", "Medium", "Low", "Negligible", "Unknown"]
SLA = {"P1": "72 h", "P2": "15 días", "P3": "30 días", "P4": "backlog"}


@dataclass
class Finding:
    vuln: str
    severity: str
    package: str
    version: str
    pkg_type: str
    fix_state: str
    fix_versions: list[str]
    epss: float
    epss_percentile: float
    kev: bool
    risk: float
    match_types: list[str]
    locations: list[str]
    aliases: list[str] = field(default_factory=list)
    priority: str = ""
    reason: str = ""

    @property
    def key(self) -> tuple[str, str, str]:
        return (self.vuln, self.package, self.version)

    @property
    def low_confidence(self) -> bool:
        return bool(self.match_types) and all(t == "cpe-match" for t in self.match_types)

    @property
    def has_fix(self) -> bool:
        return self.fix_state == "fixed" and bool(self.fix_versions)


def _epss_of(vuln: dict) -> tuple[float, float]:
    best = (0.0, 0.0)
    for e in vuln.get("epss") or []:
        score = float(e.get("epss") or 0)
        if score > best[0]:
            best = (score, float(e.get("percentile") or 0))
    return best


def _kev_of(vuln: dict) -> bool:
    return bool(vuln.get("knownExploited") or vuln.get("kev"))


def parse(path: Path) -> list[Finding]:
    data = json.loads(path.read_text(encoding="utf-8"))
    findings: dict[tuple[str, str, str], Finding] = {}
    for m in data.get("matches", []):
        v = m.get("vulnerability", {})
        a = m.get("artifact", {})
        related = m.get("relatedVulnerabilities") or []

        # EPSS/KEV pueden venir en el registro principal (CVE) o en el relacionado (si el principal es GHSA)
        epss, pct = _epss_of(v)
        kev = _kev_of(v)
        for r in related:
            e2, p2 = _epss_of(r)
            if e2 > epss:
                epss, pct = e2, p2
            kev = kev or _kev_of(r)

        fix = v.get("fix") or {}
        f = Finding(
            vuln=v.get("id", "?"),
            severity=(v.get("severity") or "Unknown").capitalize(),
            package=a.get("name", "?"),
            version=a.get("version", "?"),
            pkg_type=a.get("type", "?"),
            fix_state=fix.get("state", "unknown"),
            fix_versions=list(fix.get("versions") or []),
            epss=epss,
            epss_percentile=pct,
            kev=kev,
            risk=float(v.get("risk") or 0),
            match_types=[d.get("type", "") for d in m.get("matchDetails") or []],
            locations=[loc.get("path", "") for loc in a.get("locations") or []],
            aliases=sorted({r.get("id") for r in related if r.get("id") and r.get("id") != v.get("id")}),
        )
        if f.key in findings:  # mismo CVE+paquete+versión en varias ubicaciones → fusionar
            prev = findings[f.key]
            prev.locations = sorted(set(prev.locations) | set(f.locations))
            prev.match_types = sorted(set(prev.match_types) | set(f.match_types))
        else:
            findings[f.key] = f
    return list(findings.values())


def prioritize(f: Finding, epss_p1: float) -> None:
    sev = f.severity
    if f.kev:
        f.priority, f.reason = "P1", "CISA KEV: explotación activa confirmada"
    elif sev in ("Negligible", "Unknown"):
        f.priority, f.reason = "P4", f"{sev} según la fuente (revisar si EPSS {f.epss:.1%} es alto)"
    elif f.epss >= epss_p1 and f.has_fix:
        f.priority, f.reason = "P1", f"EPSS {f.epss:.1%} (≥ {epss_p1:.0%}) con fix"
    elif f.epss >= epss_p1:
        f.priority, f.reason = "P3", f"EPSS {f.epss:.1%} SIN fix → mitigar"
    elif sev in ("Critical", "High") and f.has_fix:
        f.priority, f.reason = "P2", f"{sev} con fix disponible"
    elif sev == "Medium" and f.has_fix:
        f.priority, f.reason = "P3", "Medium con fix disponible"
    elif sev in ("Critical", "High"):
        f.priority, f.reason = "P3", f"{sev} SIN fix → mitigar o aceptar riesgo"
    else:
        f.priority, f.reason = "P4", f"{sev}"


def sort_key(f: Finding):
    return (f.priority, not f.kev, -f.epss, SEV_ORDER.index(f.severity) if f.severity in SEV_ORDER else 99, f.package)


def summary(findings: list[Finding]) -> str:
    by_p = Counter(f.priority for f in findings)
    by_s = Counter(f.severity for f in findings)
    lines = [
        f"Hallazgos únicos (CVE+paquete+versión): {len(findings)}",
        "Por prioridad: " + " · ".join(f"{p}={by_p.get(p, 0)} ({SLA[p]})" for p in SLA),
        "Por severidad: " + " · ".join(f"{s}={by_s[s]}" for s in SEV_ORDER if by_s.get(s)),
        f"En CISA KEV: {sum(f.kev for f in findings)} · Con fix: {sum(f.has_fix for f in findings)} · "
        f"Baja confianza (solo CPE): {sum(f.low_confidence for f in findings)}",
    ]
    # Paquetes que más reducen riesgo si se actualizan
    top = Counter(f"{f.package}@{f.version}" for f in findings if f.priority in ("P1", "P2")).most_common(5)
    if top:
        lines.append("Actualizar primero: " + ", ".join(f"{k} ({n})" for k, n in top))
    return "\n".join(lines)


def table(findings: list[Finding], limit: int | None = None) -> str:
    rows = [f"{'PRIO':4} {'VULN':20} {'SEV':9} {'EPSS':>6} {'KEV':3} {'PAQUETE':38} {'FIX':18}"]
    for f in findings[:limit]:
        pkg = f"{f.package}@{f.version}"[:38]
        fix = (",".join(f.fix_versions) or f.fix_state)[:18]
        flag = "*" if f.low_confidence else ""
        rows.append(f"{f.priority:4} {f.vuln + flag:20} {f.severity:9} {f.epss:6.1%} {'✔' if f.kev else '':3} {pkg:38} {fix:18}")
    return "\n".join(rows)


def markdown(findings: list[Finding], source: str) -> str:
    out = [f"# Informe de triage — `{source}`", "", "```", summary(findings), "```", ""]
    out += ["| Prioridad | SLA | Vulnerabilidad | Severidad | EPSS | KEV | Paquete | Fix | Motivo |",
            "|---|---|---|---|---|---|---|---|---|"]
    for f in findings:
        vid = f.vuln + (" ⚠️CPE" if f.low_confidence else "")
        fix = ", ".join(f.fix_versions) or f.fix_state
        out.append(f"| **{f.priority}** | {SLA[f.priority]} | {vid} | {f.severity} | {f.epss:.1%} | "
                   f"{'✔' if f.kev else ''} | `{f.package}@{f.version}` ({f.pkg_type}) | {fix} | {f.reason} |")
    out += ["", "⚠️CPE = el hallazgo solo viene por `cpe-match`; verificar antes de abrir ticket (ver docs/07).", ""]
    return "\n".join(out)


def diff(new: list[Finding], old: list[Finding]) -> str:
    # Se compara por (vulnerabilidad, paquete) sin versión: si se actualiza el paquete y el CVE sigue, "persiste"
    nk = {(f.vuln, f.package): f for f in new}
    ok = {(f.vuln, f.package): f for f in old}
    fixed = [ok[k] for k in ok.keys() - nk.keys()]
    added = [nk[k] for k in nk.keys() - ok.keys()]
    kept = [nk[k] for k in nk.keys() & ok.keys()]
    out = [f"Corregidos: {len(fixed)} · Nuevos: {len(added)} · Persisten: {len(kept)}"]
    for label, group in (("NUEVOS", added), ("PERSISTEN P1/P2", [f for f in kept if f.priority in ("P1", "P2")])):
        if group:
            out += ["", f"-- {label} --", table(sorted(group, key=sort_key))]
    return "\n".join(out)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("grype_json", type=Path)
    ap.add_argument("--epss-p1", type=float, default=0.10, help="umbral EPSS para P1 (0-1, por defecto 0.10)")
    ap.add_argument("--md", type=Path, help="escribir informe Markdown")
    ap.add_argument("--json", dest="json_out", type=Path, help="escribir salida JSON")
    ap.add_argument("--gate", action="store_true", help="exit 1 si hay hallazgos en --gate-on")
    ap.add_argument("--gate-on", default="P1,P2", help="prioridades que bloquean (por defecto P1,P2)")
    ap.add_argument("--diff", type=Path, metavar="ANTERIOR_JSON", help="comparar con un escaneo anterior")
    ap.add_argument("--limit", type=int, default=25, help="filas en la tabla de consola")
    args = ap.parse_args()

    findings = parse(args.grype_json)
    for f in findings:
        prioritize(f, args.epss_p1)
    findings.sort(key=sort_key)

    if args.diff:
        old = parse(args.diff)
        for f in old:
            prioritize(f, args.epss_p1)
        print(diff(findings, old))
        return 0

    print(summary(findings))
    print()
    print(table(findings, args.limit))
    if len(findings) > args.limit:
        print(f"... {len(findings) - args.limit} más (usa --md o --json para el listado completo)")

    if args.md:
        args.md.write_text(markdown(findings, args.grype_json.name), encoding="utf-8")
    if args.json_out:
        payload = [asdict(f) | {"sla": SLA[f.priority], "low_confidence": f.low_confidence} for f in findings]
        args.json_out.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")

    if args.gate:
        blocking = {p.strip() for p in args.gate_on.split(",")}
        hits = [f for f in findings if f.priority in blocking]
        if hits:
            print(f"\nGATE: BLOQUEADO — {len(hits)} hallazgo(s) en {sorted(blocking)}", file=sys.stderr)
            return 1
        print("\nGATE: OK", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
