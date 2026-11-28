#!/usr/bin/env python3
"""Placar 2027 — as 10 previsões de IA para 2027, cada uma com o sinal, a data de conferir e o que fazer agora.

Uso:
  python3 placar.py ver                      # o placar inteiro, com o seu status
  python3 placar.py ver 4                    # uma previsão em detalhe
  python3 placar.py para <perfil>            # as 3 previsões que mais mexem com o perfil e o que fazer
  python3 placar.py marcar 4 aconteceu --nota "vi a vaga X"   # status: aconteceu | parcial | ainda-nao | nao-vai
  python3 placar.py relatorio [--saida meu-placar.md]         # placar em Markdown, com a conta dos acertos
  python3 placar.py perfis                   # lista os perfis

Tudo local: lê placar.json e grava o seu status em meu-placar.json (ou --meu <arquivo>). Nada sai da máquina.
"""
import argparse
import datetime as dt
import json
import pathlib
import sys

AQUI = pathlib.Path(__file__).resolve().parent
STATUS = {"aconteceu": "✅", "parcial": "🟡", "ainda-nao": "⏳", "nao-vai": "❌"}


def carregar(caminho):
    dados = json.loads(pathlib.Path(caminho).read_text(encoding="utf-8"))
    ids = [p["id"] for p in dados["previsoes"]]
    if sorted(ids) != list(range(1, len(ids) + 1)):
        sys.exit("placar.json: ids das previsões precisam ser 1..N sem repetir")
    return dados


def carregar_meu(caminho):
    p = pathlib.Path(caminho)
    if not p.exists():
        return {}
    return json.loads(p.read_text(encoding="utf-8"))


def gravar_meu(caminho, meu):
    pathlib.Path(caminho).write_text(json.dumps(meu, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def achar(dados, pid):
    for p in dados["previsoes"]:
        if p["id"] == pid:
            return p
    sys.exit(f"não existe a previsão {pid} (são 1 a {len(dados['previsoes'])})")


def status_de(meu, pid):
    return meu.get(str(pid), {}).get("status", "ainda-nao")


def linha(p, meu):
    s = status_de(meu, p["id"])
    return f"{STATUS[s]} {p['id']:>2}. {p['titulo']}  (conferir até {p['conferir_ate']})"


def detalhe(p, meu):
    s = meu.get(str(p["id"]), {})
    out = [f"{p['id']}. {p['titulo']}", "",
           f"A previsão: {p['previsao']}",
           f"O sinal que prova: {p['sinal']}",
           f"Onde conferir: {p['onde_conferir']}",
           f"Conferir até: {p['conferir_ate']}",
           f"Onde estamos (lido em {p['estado_em']}): {p['estado']}",
           f"O que fazer agora: {p['fazer_agora']}"]
    if p.get("cautela"):
        out.append(f"Cuidado: {p['cautela']}")
    out.append(f"Seu status: {STATUS[s.get('status', 'ainda-nao')]} {s.get('status', 'ainda-nao')}"
               + (f" — {s['nota']} ({s.get('data', '')})" if s.get("nota") else ""))
    return "\n".join(out)


def conta(dados, meu):
    n = len(dados["previsoes"])
    c = {k: 0 for k in STATUS}
    for p in dados["previsoes"]:
        c[status_de(meu, p["id"])] += 1
    pontos = c["aconteceu"] + 0.5 * c["parcial"]
    return n, c, pontos


def relatorio(dados, meu, hoje):
    n, c, pontos = conta(dados, meu)
    out = [f"# Meu Placar 2027 — {hoje}", "",
           f"Pontos: **{pontos:g} de {n}** (aconteceu = 1, parcial = 0,5)", "",
           " · ".join(f"{STATUS[k]} {k}: {v}" for k, v in c.items()), "",
           "| # | previsão | status | nota |", "|---|---|---|---|"]
    for p in dados["previsoes"]:
        s = meu.get(str(p["id"]), {})
        st = s.get("status", "ainda-nao")
        out.append(f"| {p['id']} | {p['titulo']} | {STATUS[st]} {st} | {s.get('nota', '')} |")
    out += ["", "Previsão não é fato: o placar mede o que aconteceu, não o que foi prometido."]
    return "\n".join(out) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description="Placar 2027: previsões de IA com sinal, data e o que fazer agora")
    ap.add_argument("--placar", default=str(AQUI / "placar.json"))
    ap.add_argument("--meu", default=str(AQUI / "meu-placar.json"))
    sub = ap.add_subparsers(dest="cmd", required=True)
    v = sub.add_parser("ver"); v.add_argument("id", nargs="?", type=int)
    pa = sub.add_parser("para"); pa.add_argument("perfil")
    sub.add_parser("perfis")
    m = sub.add_parser("marcar"); m.add_argument("id", type=int); m.add_argument("status", choices=list(STATUS))
    m.add_argument("--nota", default=""); m.add_argument("--data", default=None)
    r = sub.add_parser("relatorio"); r.add_argument("--saida"); r.add_argument("--data", default=None)
    a = ap.parse_args(argv)

    dados = carregar(a.placar)
    meu = carregar_meu(a.meu)

    if a.cmd == "ver":
        if a.id:
            print(detalhe(achar(dados, a.id), meu))
        else:
            n, c, pontos = conta(dados, meu)
            print(f"Placar 2027 · {pontos:g} de {n} pontos\n")
            for p in dados["previsoes"]:
                print(linha(p, meu))
            print("\nDetalhe: python3 placar.py ver <número> · Seu perfil: python3 placar.py para <perfil>")
    elif a.cmd == "perfis":
        for k, pf in dados["perfis"].items():
            print(f"{k:12} {pf['nome']}")
    elif a.cmd == "para":
        pf = dados["perfis"].get(a.perfil)
        if not pf:
            sys.exit(f"perfil desconhecido: {a.perfil}. Use: {', '.join(dados['perfis'])}")
        print(f"Para {pf['nome']}: as {len(pf['previsoes'])} previsões que mais mexem com você\n")
        for pid in pf["previsoes"]:
            p = achar(dados, pid)
            print(f"{pid}. {p['titulo']}\n   Sinal: {p['sinal']}\n   Agora: {p['fazer_agora']}\n")
        print(f"Plano de 30 dias: {pf['plano_30_dias']}")
    elif a.cmd == "marcar":
        achar(dados, a.id)
        meu[str(a.id)] = {"status": a.status, "nota": a.nota, "data": a.data or dt.date.today().isoformat()}
        gravar_meu(a.meu, meu)
        print(f"{STATUS[a.status]} previsão {a.id} marcada como {a.status}")
    elif a.cmd == "relatorio":
        txt = relatorio(dados, meu, a.data or dt.date.today().isoformat())
        if a.saida:
            pathlib.Path(a.saida).write_text(txt, encoding="utf-8")
            print(f"gravado: {a.saida}")
        else:
            print(txt, end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
