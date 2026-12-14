#!/usr/bin/env python3
"""gera assets/heatmap.svg ("desfragmentador de disco") com dados reais de contribuicoes.

uso:
  GITHUB_TOKEN=... python .github/scripts/gen_heatmap.py --user d-olivr
  python .github/scripts/gen_heatmap.py --demo        # dados falsos, sem token
so biblioteca padrao.
"""
import argparse
import datetime as dt
import json
import os
import pathlib
import random
import sys
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixelkit import P, R, T, doc, kf, dly, window, sunk, panel, ptext  # noqa: E402

QUERY = ("query($login:String!){user(login:$login){"
         "repositories(ownerAffiliations:OWNER,first:100){totalCount nodes{stargazerCount}}"
         "contributionsCollection{totalCommitContributions totalPullRequestContributions contributionCalendar{"
         "totalContributions weeks{contributionDays{date contributionCount contributionLevel weekday}}}}}}")
LV = {"NONE": 0, "FIRST_QUARTILE": 1, "SECOND_QUARTILE": 2, "THIRD_QUARTILE": 3, "FOURTH_QUARTILE": 4}
COLORS = ['#2B3F27', '#4E7A3A', '#79A84A', '#A8D070', '#DDF5A8']  # nivel 0..4
PITCH, BLK = 15, 13
SWEEP = 21  # segundos por varredura


def fetch(login, token):
    body = json.dumps({"query": QUERY, "variables": {"login": login}}).encode()
    req = urllib.request.Request("https://api.github.com/graphql", data=body, headers={
        "Authorization": "bearer " + token, "Content-Type": "application/json", "User-Agent": "heatmap-gen"})
    with urllib.request.urlopen(req, timeout=30) as r:
        j = json.load(r)
    if j.get("errors") or not j.get("data", {}).get("user"):
        raise SystemExit("erro na api graphql: " + json.dumps(j.get("errors", j))[:400])
    u = j["data"]["user"]
    cc = u["contributionsCollection"]
    cal = cc["contributionCalendar"]
    extra = dict(commits=cc["totalCommitContributions"], prs=cc["totalPullRequestContributions"],
                 repos=u["repositories"]["totalCount"], stars=sum(n["stargazerCount"] for n in u["repositories"]["nodes"]))
    weeks = [[(d["date"], d["contributionCount"], LV[d["contributionLevel"]], d["weekday"])
              for d in w["contributionDays"]] for w in cal["weeks"]]
    return cal["totalContributions"], weeks, extra


def demo():
    rnd = random.Random(7)
    today = dt.date.today()
    start = today - dt.timedelta(days=(today.weekday() + 1) % 7 + 52 * 7)
    weeks, total, d = [], 0, start
    while d <= today:
        wk = []
        for wd in range(7):
            if d > today:
                break
            c = 0 if rnd.random() < 0.42 else int(rnd.expovariate(0.22)) + 1
            lvl = 0 if c == 0 else 1 if c <= 2 else 2 if c <= 5 else 3 if c <= 9 else 4
            wk.append((d.isoformat(), c, lvl, wd))
            total += c
            d += dt.timedelta(days=1)
        weeks.append(wk)
    return total, weeks, dict(commits=int(total * .8), prs=int(total * .1), repos=15, stars=5)


def stats(weeks):
    days = sorted((d[0], d[1]) for w in weeks for d in w)
    best_run = run = 0
    for _, c in days:
        run = run + 1 if c > 0 else 0
        best_run = max(best_run, run)
    cur, seq = 0, days[::-1]
    if seq and seq[0][1] == 0:  # hoje ainda pode estar zerado
        seq = seq[1:]
    for _, c in seq:
        if c == 0:
            break
        cur += 1
    bd = max(days, key=lambda x: (x[1], x[0]))
    return best_run, cur, bd


def fmt(v):
    return ('%d' % v).replace(',', '.') if v < 1000 else ('{:,}'.format(v)).replace(',', '.')


def render(total, weeks, extra, user='d-olivr'):
    weeks = weeks[-53:]
    cols = len(weeks)
    best_run, cur, (bday, bcnt) = stats(weeks)
    bd = '%s/%s' % (bday[8:10], bday[5:7])
    W, H = 880, 284
    s, cy = window(10, 8, 860, 268, "MAPA DE CALOR DE CONTRIBUIÇÕES", ["File", "Edit", "View", "Help"], tb='B')
    s += T(18, 63, "desfragmentando contribuições de %s... (1 bloco = 1 dia)" % user, 12)
    gw = cols * PITCH - (PITCH - BLK)
    sx, sy, sw, sh = 14, 70, 852, 123
    s += sunk(sx, sy, sw, sh, '#1B2B17')
    gx, gy = sx + (sw - gw) // 2, sy + 10
    paths = {k: [] for k in range(5)}
    glow = []
    for c, wk in enumerate(weeks):
        gl = []
        for (_, cnt, lvl, wd) in wk:
            x, y = gx + c * PITCH, gy + wd * PITCH
            seg = 'M%d %dh%dv%dh-%dz' % (x, y, BLK, BLK, BLK)
            paths[lvl].append(seg)
            if lvl:
                gl.append(seg)
        glow.append(gl)
    for k in range(5):
        if paths[k]:
            s += '<path d="%s" fill="%s"/>' % (' '.join(paths[k]), COLORS[k])
    for c, gl in enumerate(glow):
        if gl:
            s += '<path class="gl" opacity="0" d="%s" fill="#FFFFFF" style="%s"/>' % (' '.join(gl), dly(c, SWEEP / cols, SWEEP))
    # cabeca de leitura
    s += ('<g class="hd"><rect x="%d" y="%d" width="%d" height="%d" fill="%s" fill-opacity=".28"/>'
          '<rect x="%d" y="%d" width="%d" height="3" fill="%s"/><rect x="%d" y="%d" width="%d" height="3" fill="%s"/></g>') % (
        gx - 1, sy + 3, BLK + 2, sh - 6, P['lime'], gx - 1, sy + 3, BLK + 2, P['lime'], gx - 1, sy + sh - 6, BLK + 2, P['lime'])
    # legenda
    ly = 201
    s += T(18, ly + 11, "legenda:", 11, P['sh'])
    lx = 866 - 8 - (5 * PITCH) - 44 - 40
    s += T(lx + 34, ly + 11, "menos", 11, anchor='end')
    for k in range(5):
        s += R(lx + 40 + k * PITCH, ly, BLK, BLK, COLORS[k]) + R(lx + 40 + k * PITCH, ly, BLK, 1, P['dk'], ' fill-opacity=".25"')
    s += T(lx + 40 + 5 * PITCH + 4, ly + 11, "mais", 11)
    # barra de status
    items = ["total no último ano: %s" % fmt(total), "maior sequência: %d dias" % best_run,
             "sequência atual: %d dias" % cur, "dia mais ativo: %s (%d)" % (bd, bcnt)]
    pw = 210
    for i, t in enumerate(items):
        px = 14 + i * (pw + 4)
        s += panel(px, 224, pw, 20) + T(px + 8, 238, t, 11.5)
    items2 = ["commits (último ano): %s" % fmt(extra['commits']), "pull requests: %s" % fmt(extra['prs']),
              "repositórios: %s" % fmt(extra['repos']), "estrelas: %s" % fmt(extra['stars'])]
    for i, t in enumerate(items2):
        px = 14 + i * (pw + 4)
        s += panel(px, 248, pw, 20) + T(px + 8, 262, t, 11.5)
    css = (kf('gl', [("0%", "opacity:.45"), ("26%,100%", "opacity:0")]) + '.gl{animation:gl %ds linear infinite}' % SWEEP +
           kf('sw', [("0%", "transform:translateX(0)"), ("100%", "transform:translateX(%dpx)" % (cols * PITCH))]) +
           '.hd{animation:sw %ds steps(%d) infinite}' % (SWEEP, cols))
    return doc(W, H, s, css, "Mapa de calor: contribuições de %s no último ano" % user,
               "grade de contribuições do github gerada em %s; total %s" % (dt.date.today().isoformat(), total))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--user', default=os.environ.get('GH_USER') or os.environ.get('GITHUB_REPOSITORY_OWNER') or 'd-olivr')
    ap.add_argument('--out', default=str(pathlib.Path(__file__).resolve().parents[2] / 'assets' / 'heatmap.svg'))
    ap.add_argument('--demo', action='store_true', help='usa dados falsos (sem token)')
    a = ap.parse_args()
    if a.demo:
        total, weeks, extra = demo()
    else:
        tok = os.environ.get('GITHUB_TOKEN')
        if not tok:
            raise SystemExit('defina GITHUB_TOKEN ou use --demo')
        total, weeks, extra = fetch(a.user, tok)
    out = pathlib.Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    svg = render(total, weeks, extra, a.user)
    old = out.read_text(encoding='utf-8') if out.exists() else ''
    if svg != old:
        out.write_text(svg, encoding='utf-8')
    print('ok: %s (%d bytes, %d semanas, total %d)' % (out, len(svg.encode()), len(weeks), total))


if __name__ == '__main__':
    main()
