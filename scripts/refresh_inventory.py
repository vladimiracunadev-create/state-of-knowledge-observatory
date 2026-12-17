"""Consulta pública de GitHub, solo lectura; salida nueva para revisión."""
import argparse
import json
from datetime import date
from pathlib import Path
from urllib.request import Request,urlopen
from urllib.parse import quote
import re

def fetch(owner, get=urlopen):
    if not re.fullmatch(r"[A-Za-z0-9-]+",owner):raise ValueError("Owner inválido")
    all_rows=[]
    for page in range(1,101):
        url=f"https://api.github.com/users/{quote(owner)}/repos?type=owner&per_page=100&page={page}&sort=full_name"
        req=Request(url,headers={"User-Agent":"state-of-knowledge-observatory/0.1","Accept":"application/vnd.github+json"})
        with get(req,timeout=25) as result:
            records=json.load(result)
        if not isinstance(records,list):raise ValueError("Respuesta inesperada")
        for r in records:
            if not r["fork"] and not r["private"] and r["owner"]["login"].lower()==owner.lower():
                all_rows.append({"id":r["name"],"repo":r["full_name"],"url":r["html_url"],"default_branch":r["default_branch"],"archived":r["archived"],"visibility":"public"})
        if len(records)<100:break
    else:raise RuntimeError("Paginación incompleta; no se guarda un corte parcial")
    if len({x["id"] for x in all_rows})!=len(all_rows):raise RuntimeError("Inventario inconsistente, reintenta")
    return {"owner":owner,"observed_on":date.today().isoformat(),"scope":"repositorios públicos no forks consultados mediante API GitHub","repositories":sorted(all_rows,key=lambda x:x["id"])}

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--owner",required=True);p.add_argument("--out",type=Path,required=True)
    args=p.parse_args()
    if args.out.exists():p.error("No se sobrescribe un corte")
    data=fetch(args.owner)
    args.out.parent.mkdir(parents=True,exist_ok=True)
    with args.out.open("x",encoding="utf-8") as f:json.dump(data,f,ensure_ascii=False,indent=2)
    print(f"{len(data['repositories'])} repositorios → {args.out}")
