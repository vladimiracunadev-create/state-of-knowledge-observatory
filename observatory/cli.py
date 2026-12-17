"""Coordinación local sin dependencias; nunca postula, compra ni envía mensajes."""
from __future__ import annotations

import argparse
import csv
import hashlib
import html
import json
import re
import shutil
import sys
from datetime import date
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
STATES = {"accumulated", "current", "emerging", "required"}
KINDS = {"job", "service", "procurement", "grant", "partnership", "research"}
STATUS = {"identified", "reviewing", "qualified", "applied", "negotiating", "won", "lost", "closed"}
VERIFICATION = {"unverified", "verified"}
ID_RE = re.compile(r"^[A-Za-z0-9_.-]+$")
FIELDS = ("id","title","kind","organization","source_url","observed_on","deadline","verification","status","tags","requirements","blocking_requirements","next_action")


def read(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def write(path, data):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    tmp.replace(path)


def dates(value):
    return date.fromisoformat(value)


def valid_url(value):
    p = urlparse(value)
    return p.scheme == "https" and bool(p.hostname) and not p.username and not p.password


def tags(value):
    return sorted(set(s.strip().casefold() for s in (value.split(";") if isinstance(value,str) else value) if s.strip()))


def inventory(path):
    return read(path)["repositories"]


def unique(items, label):
    ids = [x["id"] for x in items]
    if len(ids) != len(set(ids)) or any(not ID_RE.fullmatch(i) for i in ids):
        raise ValueError(f"{label}: IDs inválidos o duplicados")
    return set(ids)


def validate_opp(o):
    missing = set(FIELDS)-o.keys()
    if missing:
        raise ValueError(f"Campos faltantes: {', '.join(sorted(missing))}")
    if not ID_RE.fullmatch(o["id"]) or not o["title"].strip() or not o["organization"].strip():
        raise ValueError("ID, título u organización inválidos")
    if o["kind"] not in KINDS or o["status"] not in STATUS or o["verification"] not in VERIFICATION:
        raise ValueError(f"{o['id']}: tipo, estado o verificación inválidos")
    observed = dates(o["observed_on"])
    if o["deadline"]:
        dates(o["deadline"])
    if o["source_url"] and not valid_url(o["source_url"]):
        raise ValueError("Solo se aceptan enlaces HTTPS sin credenciales")
    if o["verification"] == "verified" and (not o["source_url"] or urlparse(o["source_url"]).hostname in {"example.org","example.com","example.net"}):
        raise ValueError("La verificación requiere una fuente real, no una demo")
    if o["status"] in {"qualified","applied","negotiating","won"} and o["verification"] != "verified":
        raise ValueError("Verificar antes de marcar avance de una oportunidad")
    if not isinstance(o["tags"], (str,list)):
        raise ValueError("tags debe ser lista o texto separado por ;")
    return observed


def load_base(data):
    d = Path(data)
    return {k:read(d/(k+".json")) for k in ["github-inventory","preliminary","sources","capabilities","knowledge","needs"]}


def validate_base(base):
    repos = unique(base["github-inventory"]["repositories"], "repositorios")
    caps = unique(base["capabilities"], "capacidades")
    for k in ["preliminary","sources","knowledge","needs"]:
        unique(base[k], k)
    dates(base["github-inventory"]["observed_on"])
    for r in base["github-inventory"]["repositories"]:
        if not valid_url(r["url"]):
            raise ValueError(f"URL inválida: {r['id']}")
    for c in base["capabilities"]:
        if not set(c["repositories"]) <= repos:
            raise ValueError(f"Referencia desconocida: {c['id']}")
    for s in base["sources"]:
        if not valid_url(s["url"]):
            raise ValueError(f"Fuente inválida: {s['id']}")
    for n in base["knowledge"]:
        if n["state"] not in STATES or not set(n["capabilities"]) <= caps:
            raise ValueError(f"Estado o capacidad inválida: {n['id']}")
        dates(n["observed_on"])
        if n["source"] and not valid_url(n["source"]):
            raise ValueError("Fuente inválida")
        if n["review"] == "documentary" and not n["source"]:
            raise ValueError("Una revisión documental necesita fuente")
        if n["evidence"] in {"hypothesis","scenario"} and n["review"] != "pending":
            raise ValueError("Hipótesis/escenario no equivalen a hecho revisado")


def recommend(opp, caps, profile, as_of):
    """Índice de coincidencia, no probabilidad de contratación ni acreditación."""
    observed = validate_opp(opp)
    wanted = set(tags(opp["tags"]))
    matches = []
    for c in caps:
        common = wanted.intersection(tags(c["tags"]))
        if common:
            matches.append({"id":c["id"],"name":c["name"],"tags":sorted(common),"repositories":c["repositories"],"offer":c["offer"]})
    matches.sort(key=lambda m:(-len(m["tags"]),m["id"]))
    covered = set(t for m in matches for t in m["tags"])
    profile_cover = wanted.intersection(tags(profile.get("tags",[])))
    score = round(100*(0.6*len(covered)+0.4*len(profile_cover))/len(wanted)) if wanted else 0
    reasons = []
    expired = bool(opp["deadline"] and dates(opp["deadline"]) < as_of)
    if expired: reasons.append("plazo vencido")
    if observed>as_of: reasons.append("fecha de observación futura")
    if opp["verification"]!="verified": reasons.append("fuente sin verificar")
    if opp["blocking_requirements"].strip(): reasons.append("requisitos excluyentes sin resolver")
    if opp["kind"] in {"job","procurement","grant"} and not opp["deadline"]:
        reasons.append("plazo no registrado")
    if (as_of-observed).days>14: reasons.append("revalidar fuente: más de 14 días")
    if opp["status"] in {"closed","lost","won"}: reasons.append("proceso cerrado")
    if not wanted: reasons.append("sin etiquetas de necesidad")
    return {"id":opp["id"],"title":opp["title"],"kind":opp["kind"],"status":opp["status"],
            "score":score,"eligible_for_review":not reasons,"reasons":reasons,
            "matched":matches,"gaps":sorted(wanted-covered),"profile_gaps":sorted(wanted-profile_cover),
            "requirements":opp["requirements"],"deadline":opp["deadline"],"next_action":opp["next_action"],"source_url":opp["source_url"]}


def build_report(base, profile, opportunities, as_of):
    validate_base(base)
    unique(opportunities,"oportunidades")
    ranked = [recommend(o,base["capabilities"],profile,as_of) for o in opportunities]
    ranked.sort(key=lambda o:(not o["eligible_for_review"], -o["score"], o["deadline"] or "9999-12-31", o["id"]))
    needs = []
    for n in base["needs"]:
        nt = set(tags(n["tags"]))
        connected = [dict(id=c["id"],name=c["name"],offer=c["offer"],tags=sorted(nt.intersection(tags(c["tags"])))) for c in base["capabilities"] if nt.intersection(tags(c["tags"]))]
        needs.append(dict(n,capabilities=connected))
    return {"as_of":as_of.isoformat(),"repositories":len(base["github-inventory"]["repositories"]),
            "preliminary":base["preliminary"],"knowledge":base["knowledge"],"opportunities":ranked,
            "needs":needs,"sources":base["sources"],"capabilities":base["capabilities"],
            "inventory":base["github-inventory"],"notice":"Coincidencia orientativa; verificar requisitos, plazos, evidencia profesional y autorización."}


def render(report):
    e=lambda x:html.escape(str(x),quote=True)
    def cell(v):
        # The only allowed HTML cell is a safe HTTPS link; all other values are escaped.
        if isinstance(v,tuple) and len(v)==2 and valid_url(v[1]):
            return '<a href="'+e(v[1])+'" rel="noopener noreferrer">'+e(v[0])+'</a>'
        return e(v)
    def table(headers, rows):
        return "<table><thead><tr>"+"".join("<th>"+e(h)+"</th>" for h in headers)+"</tr></thead><tbody>"+"".join("<tr>"+"".join("<td>"+cell(v)+"</td>" for v in row)+"</tr>" for row in rows)+"</tbody></table>"
    parts = [f"<h1>Estado del Conocimiento</h1><p>Fecha de análisis: {e(report['as_of'])}. {e(report['notice'])}</p>",
        f"<div class='metrics'><article><strong>{report['repositories']}</strong>repositorios propios públicos</article><article><strong>{len(report['preliminary'])}</strong>programas preliminares</article><article><strong>{len(report['opportunities'])}</strong>oportunidades registradas</article></div>",
        "<nav><a href='#op'>Oportunidades</a><a href='#needs'>Chile</a><a href='#knowledge'>Conocimiento</a><a href='#repos'>Repositorios</a><a href='#sources'>Fuentes</a></nav>",
        "<h2 id='op'>Oportunidades laborales y comerciales</h2><p>Los registros bloqueados no se consideran postulables. No se postula ni contacta automáticamente.</p>",
        table(["Título","Tipo","Coincidencia","Revisión","Brechas","Próxima acción","Fuente"],[(o["title"],o["kind"],str(o["score"])+"%", "Revisar manualmente" if o["eligible_for_review"] else "; ".join(o["reasons"]),"; ".join(o["gaps"]),o["next_action"],("Abrir fuente",o["source_url"]) if o["source_url"] else "—") for o in report["opportunities"]]) if report["opportunities"] else "<p>No hay oportunidades ingresadas. Importa un CSV privado con fuentes reales.</p>",
        "<h2 id='needs'>Necesidades de Chile y servicios candidatos</h2><p>Hipótesis para validar, no demanda ni contrato confirmado.</p>",
        table(["Sector","Necesidad","Servicios posibles","Validación"],[(n["sector"],n["need"],"; ".join(c["offer"] for c in n["capabilities"]),n["validation"]) for n in report["needs"]]),
        "<h2 id='knowledge'>Estados del conocimiento</h2>",
        table(["Tema","Estado","Afirmación","Evidencia","Límite","Fuente"],[(k["topic"],k["state"],k["claim"],k["evidence"],k["limitations"],("Abrir fuente",k["source"]) if k["source"] else "Sin fuente: hipótesis") for k in report["knowledge"]]),
        "<h2>Programas preliminares</h2>",table(["Programa","Propósito","Estado"],[(p["name"],p["purpose"],p["state"]) for p in report["preliminary"]]),
        "<h2 id='repos'>Inventario federado</h2><p>Es un corte documental, no auditoría de cada repositorio.</p>",
        table(["Repositorio","URL","Rama"],[(r["id"],("Abrir en GitHub",r["url"]),r["default_branch"]) for r in report["inventory"]["repositories"]]),
        "<h2 id='sources'>Fuentes candidatas</h2>",table(["Fuente","URL","Uso","Estado"],[(s["name"],("Abrir portal",s["url"]),s["use"],s["state"]) for s in report["sources"]])]
    return """<!doctype html><html lang="es"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Estado del Conocimiento</title><style>
:root{color-scheme:light dark;font-family:system-ui,sans-serif}body{max-width:1100px;margin:auto;padding:24px;line-height:1.55}h1{font-size:2.3rem;letter-spacing:-.05em}h2{margin-top:3rem;border-bottom:1px solid #8a94a6;padding-bottom:10px}nav{display:flex;flex-wrap:wrap;gap:15px;margin:24px 0}a{color:#4384cc}.metrics{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px}.metrics article{padding:18px;border:1px solid #8294a7;border-radius:8px}.metrics strong{display:block;font-size:2rem}table{width:100%;border-collapse:collapse;display:block;overflow-x:auto}th,td{text-align:left;padding:10px;border-bottom:1px solid #8793a33d;vertical-align:top}th{background:#64748b22}td{overflow-wrap:anywhere}p{max-width:85ch}footer{margin-top:40px;font-size:.9rem}</style><body>"""+ "\n".join(parts)+"<footer>Local-first · v0.1.0 · No requiere red ni cuenta.</footer></body></html>"


def init(private):
    private.mkdir(parents=True,exist_ok=True)
    for name in ["profile.json","opportunities.json"]:
        dst=private/name
        if not dst.exists():
            shutil.copyfile(ROOT/"examples"/name,dst)


def ingest(file, dest):
    current = read(dest)
    with Path(file).open(encoding="utf-8-sig",newline="") as f:
        incoming = list(csv.DictReader(f))
    for o in incoming:
        validate_opp(o)
        o["tags"] = tags(o["tags"])
    unique(incoming,"CSV")
    # Never overwrite a reviewed opportunity silently.
    old = {o["id"]:o for o in current}
    for o in incoming:
        if o["id"] in old and o != old[o["id"]]:
            raise ValueError(f"ID existente {o['id']}; actualiza manualmente tras verificar")
        old[o["id"]]=o
    output=list(old.values())
    for o in output: validate_opp(o)
    write(dest,output)
    return len(output)


def diff(old,new):
    a={x["id"]:x for x in inventory(old)}
    b={x["id"]:x for x in inventory(new)}
    return {"added":sorted(b.keys()-a.keys()),"removed":sorted(a.keys()-b.keys()),
            "changed":sorted(k for k in a.keys()&b.keys() if a[k]!=b[k])}


def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data",type=Path,default=ROOT/"data")
    parser.add_argument("--private",type=Path,default=ROOT/"private")
    sub=parser.add_subparsers(dest="cmd",required=True)
    sub.add_parser("init")
    sub.add_parser("validate")
    i=sub.add_parser("import-csv");i.add_argument("file",type=Path)
    r=sub.add_parser("report");r.add_argument("--as-of",type=dates,default=date.today());r.add_argument("--demo",action="store_true");r.add_argument("--output",type=Path)
    s=sub.add_parser("snapshot");s.add_argument("--out",type=Path,required=True)
    d=sub.add_parser("diff");d.add_argument("old",type=Path);d.add_argument("new",type=Path)
    n=sub.add_parser("plan");n.add_argument("id");n.add_argument("--as-of",type=dates,default=date.today())
    args=parser.parse_args(argv)
    try:
        if args.cmd=="diff":
            print(json.dumps(diff(args.old,args.new),ensure_ascii=False,indent=2));return 0
        if args.cmd=="init":
            init(args.private);print(f"Espacio privado preparado: {args.private}");return 0
        base=load_base(args.data);validate_base(base)
        if args.cmd=="validate":
            if (args.private/"opportunities.json").exists():
                opps=read(args.private/"opportunities.json");unique(opps,"oportunidades")
                for o in opps:validate_opp(o)
            print(f"Válido: {len(base['github-inventory']['repositories'])} repositorios");return 0
        if args.cmd=="snapshot":
            if args.out.exists():raise ValueError("No se sobrescribe un corte histórico")
            write(args.out,base["github-inventory"]);print(args.out);return 0
        init(args.private)
        if args.cmd=="import-csv":
            print(f"Registros privados: {ingest(args.file,args.private/'opportunities.json')}");return 0
        profile=read(ROOT/"examples"/"profile.json" if getattr(args,"demo",False) else args.private/"profile.json")
        if getattr(args,"demo",False):
            with (ROOT/"examples"/"opportunities.csv").open(encoding="utf-8",newline="") as f:
                opps=list(csv.DictReader(f))
        else:opps=read(args.private/"opportunities.json")
        report=build_report(base,profile,opps,args.as_of)
        if args.cmd=="plan":
            selected=next((o for o in report["opportunities"] if o["id"]==args.id),None)
            if selected is None:raise ValueError("Oportunidad no encontrada")
            plan=dict(selected,steps=["Confirmar legitimidad y vigencia de fuente","Revisar bases y requisitos excluyentes",
                "Seleccionar evidencia propia relevante y verificar licencias","Preparar CV/propuesta específica sin inventar experiencia",
                "Validar alcance, viabilidad, presupuesto y permisos","Decidir personalmente si presentar y registrar resultado"])
            print(json.dumps(plan,ensure_ascii=False,indent=2));return 0
        out=args.output or args.private/"report"
        out.mkdir(parents=True,exist_ok=True)
        write(out/"report.json",report)
        (out/"index.html").write_text(render(report),encoding="utf-8")
        print(f"Informe local: {out/'index.html'}");return 0
    except (ValueError,KeyError,TypeError,OSError) as exc:
        print(f"Error: {exc}",file=sys.stderr);return 2

if __name__=="__main__":
    raise SystemExit(main())
