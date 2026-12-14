#!/usr/bin/env python3
"""gera assets/linguagens.svg (janela "linguagens mais usadas") com dados reais da api do github.

uso:
  GITHUB_TOKEN=... python .github/scripts/gen_langs.py --user d-olivr
  python .github/scripts/gen_langs.py --demo        # dados falsos, sem token
so biblioteca padrao.

ajustes rapidos (logo abaixo): EXCLUIR (linguagens que voce nao quer contar),
TOP (quantas linguagens aparecem antes do "outros") e PALETA.
"""
import argparse
import datetime as dt
import json
import os
import pathlib
import sys
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixelkit import P, R, T, doc, kf, dly, window, sunk, panel  # noqa: E402

# --- ajustes -----------------------------------------------------------------------------
EXCLUIR = set()  # nomes que voce nao quer contar, ex.: {"Jupyter Notebook", "HTML"}
TOP = 7                          # + "outros" = 8 linhas
PALETA = ['#98B850', '#60B080', '#D9A441', '#C9794F', '#6F8F3A', '#8DB8A6', '#B58A5A', '#A5C46A']
OUTROS = '#B9B29C'
NSEG, SEG, GAP = 59, 12, 2       # blocos da barra: quantidade, largura, espaco
# ------------------------------------------------------------------------------------------

QUERY = ("query($login:String!){user(login:$login){repositories(ownerAffiliations:OWNER,isFork:false,first:100){"
         "totalCount nodes{languages(first:12,orderBy:{field:SIZE,direction:DESC}){edges{size node{name}}}}}}}")
TT = 8  # segundos do loop


def fetch(login, token):
    body = json.dumps({"query": QUERY, "variables": {"login": login}}).encode()
    req = urllib.request.Request("https://api.github.com/graphql", data=body, headers={
        "Authorization": "bearer " + token, "Content-Type": "application/json", "User-Agent": "langs-gen"})
    with urllib.request.urlopen(req, timeout=30) as r:
        j = json.load(r)
    if j.get("errors") or not j.get("data", {}).get("user"):
        raise SystemExit("erro na api graphql: " + json.dumps(j.get("errors", j))[:400])
    repos = j["data"]["user"]["repositories"]
    tot = {}
    for rp in repos["nodes"]:
        for e in rp["languages"]["edges"]:
            nm = e["node"]["name"]
            if nm not in EXCLUIR:
                tot[nm] = tot.get(nm, 0) + e["size"]
    return tot, repos["totalCount"]


def demo():
    return {"Python": 61000, "SQL": 14000, "Go": 9000, "JavaScript": 7000, "HTML": 5200, "CSS": 3100, "C": 2400,
            "Java": 1500, "Shell": 600}, 12


def prep(tot):
    """lista [(nome, pct, cor)] ordenada, com o resto agrupado em 'outros'."""
    s = sum(tot.values()) or 1
    ordem = sorted(tot.items(), key=lambda kv: -kv[1])
    top, resto = ordem[:TOP], ordem[TOP:]
    out = [(nm, 100.0 * v / s, PALETA[i % len(PALETA)]) for i, (nm, v) in enumerate(top)]
    if resto:
        out.append(("outros", 100.0 * sum(v for _, v in resto) / s, OUTROS))
    return out


def segmentos(itens):
    """distribui NSEG blocos entre as linguagens (maior resto), cada uma com pelo menos 1."""
    q = [max(1.0, p * NSEG / 100.0) for _, p, _ in itens]
    base = [int(x) for x in q]
    while sum(base) < NSEG:
        i = max(range(len(q)), key=lambda k: q[k] - base[k])
        base[i] += 1
        q[i] -= 1
    while sum(base) > NSEG:
        i = max(range(len(base)), key=lambda k: base[k])
        base[i] -= 1
    return base


def render(tot, nrepos, user='d-olivr'):
    itens = prep(tot)
    if not itens:
        itens = [("sem dados", 100.0, OUTROS)]
    segs = segmentos(itens)
    W, ROWS = 880, (len(itens) + 1) // 2
    sy = 118 + ROWS * 40 + 4
    H = sy + 18 + 16
    s, _ = window(10, 8, 860, sy + 18, "LINGUAGENS MAIS USADAS", ["File", "Edit", "View", "Help"], tb='A')
    s += T(18, 63, "analisando o código de %s... (1 bloco = %.1f%% do total)" % (user, 100.0 / NSEG), 12)
    # barra empilhada em blocos
    s += sunk(14, 70, 852, 30, P['paper'])
    css = kf('pop', [("0%,8%", "opacity:0"), ("14%,86%", "opacity:1"), ("94%,100%", "opacity:0")])
    x, k = 20, 0
    for i, ((nm, pct, cor), nseg) in enumerate(zip(itens, segs)):
        d = ''
        for _ in range(nseg):
            d += 'M%d 76h%dv%dh-%dz' % (x, SEG, 18, SEG)
            x += SEG + GAP
        s += '<path class="pop" style="%s" d="%s" fill="%s"/>' % (dly(i, 0.35, TT), d, cor)
    css += '.pop{animation:pop %ds linear infinite}' % TT
    # lista em duas colunas
    y0 = 118
    CW = 420
    for i, (nm, pct, cor) in enumerate(itens):
        col, row = i % 2, i // 2
        gx, gy = 22 + col * CW, y0 + row * 40
        s += R(gx, gy, 12, 12, P['dk']) + R(gx + 1, gy + 1, 10, 10, cor) + R(gx + 1, gy + 1, 10, 2, '#FFFFFF', ' fill-opacity=".3"')
        s += T(gx + 20, gy + 11, nm.lower(), 13, P['ink'], True)
        s += T(gx + CW - 36, gy + 11, "%.1f%%" % pct, 13, P['dk'], True, 'end')
        bw = CW - 56
        s += sunk(gx, gy + 18, bw + 20, 10, P['paper'])
        fw = max(2, int((bw + 16) * pct / 100.0))
        s += '<g class="bar" style="%s">%s</g>' % (dly(i, 0.35, TT), R(gx + 2, gy + 20, fw, 6, cor) + R(gx + 2, gy + 20, fw, 2, '#FFFFFF', ' fill-opacity=".28"'))
    css += (kf('grow', [("0%,8%", "opacity:0;transform:scaleX(.02)"), ("22%,86%", "opacity:1;transform:scaleX(1)"), ("94%,100%", "opacity:0;transform:scaleX(.02)")]) +
            '.bar{transform-box:fill-box;transform-origin:left center;animation:grow %ds ease-out infinite}' % TT)
    css += '@media (prefers-reduced-motion:reduce){.pop,.bar{animation:none!important;opacity:1!important;transform:none!important}}'
    # barra de status
    hoje = dt.date.today()
    s += panel(14, sy, 560, 20) + T(22, sy + 14, "%d linguagens · %d repositórios analisados" % (len(itens) - (1 if itens[-1][0] == 'outros' else 0), nrepos), 11.5)
    s += panel(578, sy, 288, 20) + T(586, sy + 14, "atualizado em %s" % hoje.strftime('%d/%m/%Y'), 11.5)
    desc = "; ".join("%s %.1f%%" % (nm, p) for nm, p, _ in itens)
    return doc(W, H, s, css, "Linguagens mais usadas por %s nos repositórios do github" % user, desc)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--user', default=os.environ.get('GH_USER') or os.environ.get('GITHUB_REPOSITORY_OWNER') or 'd-olivr')
    ap.add_argument('--out', default=str(pathlib.Path(__file__).resolve().parents[2] / 'assets' / 'linguagens.svg'))
    ap.add_argument('--demo', action='store_true', help='usa dados falsos (sem token)')
    a = ap.parse_args()
    if a.demo:
        tot, nrepos = demo()
    else:
        tok = os.environ.get('GITHUB_TOKEN')
        if not tok:
            raise SystemExit('defina GITHUB_TOKEN ou use --demo')
        tot, nrepos = fetch(a.user, tok)
    out = pathlib.Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    svg = render(tot, nrepos, a.user)
    old = out.read_text(encoding='utf-8') if out.exists() else ''
    if svg != old:
        out.write_text(svg, encoding='utf-8')
    print('ok: %s (%d bytes, %d linguagens)' % (out, len(svg.encode()), len(tot)))


if __name__ == '__main__':
    main()
