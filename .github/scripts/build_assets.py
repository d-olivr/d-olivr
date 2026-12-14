#!/usr/bin/env python3
"""gera os svgs estaticos em assets/ (rode: python .github/scripts/build_assets.py). so biblioteca padrao."""
import os
import pathlib
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixelkit import *  # noqa: F401,F403
import gen_heatmap  # noqa: E402
from icons_data import ICONS  # noqa: E402
from milestone_icons import icon as mil_icon, CSS as MIL_CSS  # noqa: E402
import cozy  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / 'assets'


def gif(name, x, y, w, h):
    """embute um gif animado (base64) no svg; sem recursos externos."""
    import base64
    b = base64.b64encode((ROOT / 'gifs' / name).read_bytes()).decode()
    return '<image x="%s" y="%s" width="%s" height="%s" href="data:image/gif;base64,%s" preserveAspectRatio="xMidYMid meet"/>' % (x, y, w, h, b)
USER = 'd-olivr'

TECH = [("Python", "PY"), ("Go", "GO"), ("C", "C"), ("Java", "JV"), ("HTML", "H5"), ("CSS", "C3"), ("JavaScript", "JS"),
        ("Pandas", "PD"), ("NumPy", "NP"), ("Power BI", "PB"), ("Scikit-learn", "SK"), ("PyTorch", "PT"),
        ("LangChain", "LC"), ("Keras", "KR"), ("Docker", "DK"), ("Git", "GT"), ("SQL", "SQ"), ("MySQL", "MY"),
        ("Databricks", "DB")]
CODE = dict(TECH)
CATS = [("Linguagens", ["Python", "Go", "C", "Java", "HTML", "CSS", "JavaScript"]),
        ("Data & Analytics", ["Pandas", "NumPy", "Power BI"]),
        ("Machine Learning", ["Scikit-learn", "PyTorch", "LangChain", "Keras"]),
        ("Engenharia & Cloud", ["Docker", "Git", "SQL", "MySQL", "Databricks"])]
TILE = [P['lime'], P['mint'], P['tb2']]
PULSE = kf('pulse', [("0%,100%", "opacity:1"), ("50%", "opacity:.3")]) + '.pulse{animation:pulse 1.8s ease-in-out infinite}'
BLINK = kf('bk', [("0%,49%", "opacity:1"), ("50%,100%", "opacity:0")]) + '.bk{animation:bk 1s steps(1) infinite}'


def btn(x, y, w, h, inner, pressed=False):
    """botao win98; inner(dx) devolve o conteudo (deslocado 1px quando pressionado)."""
    return (sunk(x, y, w, h, P['gray']) if pressed else raised(x, y, w, h)) + inner(1 if pressed else 0)


# ---------------------------------------------------------------- typing
def typing():
    lines = ["estudo ciência da computação na ufrrj", "gosto de entender como as coisas realmente funcionam",
             "amo unir criatividade e tecnologia :-)"]
    BG = '#1B2B17'  # mesma cor de fundo de tecnologias.svg
    k = len(lines)
    TT, X, PW = 7 * k, 160, 11
    u = (100.0 / k) / 25

    def pc(v):
        return '%.2f%%' % (v * u)
    s, _ = window(10, 8, 860, 84, "PROMPT DE COMANDO", tb='B')
    s += sunk(14, 29, 852, 59, BG)
    s += '<clipPath id="cc"><rect x="16" y="31" width="848" height="55"/></clipPath>'
    s += '<text class="m" x="28" y="64" font-size="18" fill="%s" textLength="121" lengthAdjust="spacing">C:\\d-olivr&gt;</text>' % P['mint']
    css = BLINK + kf('vis', [("0%," + pc(24), "opacity:1"), (pc(24.1) + ",100%", "opacity:0")]) + '.v{animation:vis %ds linear infinite}' % TT
    for i, l in enumerate(lines):
        nn = len(l) * PW
        d = dly(i, TT / k, TT)
        s += '<g class="v" clip-path="url(#cc)" opacity="%d" style="%s">' % (1 if i == 0 else 0, d)
        s += ('<text class="m" x="%d" y="64" font-size="18" fill="%s" textLength="%d" lengthAdjust="spacing" '
              'xml:space="preserve">%s</text>') % (X, P['lime'], nn, escape(l))
        s += '<g class="c%d" style="%s">' % (i, d) + R(X, 42, nn + 16, 26, BG, ' class="cv"') + \
             R(X, 45, 10, 19, P['lime'], ' class="cu bk"') + '</g></g>'
        css += kf('c%d' % i, [("0%," + pc(2), "transform:translateX(0)"), (pc(10) + "," + pc(19), "transform:translateX(%dpx)" % nn),
                              (pc(23) + ",100%", "transform:translateX(0)")])
        css += '.c%d{animation:c%d %ds steps(%d) infinite}' % (i, i, TT, len(l))
    return doc(880, 100, s, css, "texto digitando e apagando em um prompt de comando: apresentação da d-olivr",
               " | ".join(lines))


# ---------------------------------------------------------------- banner
def banner():
    s, cy = window(10, 8, 860, 234, "D-OLIVR - BLOCO DE NOTAS", ["File", "Edit", "Search", "Help"], tb='A')
    s += sunk(14, 47, 852, 165, P['paper'])
    nm = '<text class="m" x="%d" y="%d" font-size="60" font-weight="700" fill="%s">d-olivr%s</text>'
    s += nm % (40, 112, P['lime'], '') + nm % (36, 108, P['d2'], '<tspan class="bkf">_</tspan>')
    s += T(36, 142, "oi! sou estudante de ciência da computação na ufrrj.", 14, P['ink'], True)
    s += T(36, 166, "gosto de criar soluções, entender como as coisas funcionam por dentro", 14, P['dk'])
    s += T(36, 188, "e unir criatividade e tecnologia. :)", 14, P['dk'])
    s += gif('pinguim.gif', 664, 58, 190, 139)
    for x, w, t in ((14, 560, "Ln 1, Col 8"), (578, 140, "UTF-8"), (722, 144, "pt-BR")):
        s += panel(x, 216, w, 20) + T(x + 8, 230, t, 11.5)
    return doc(880, 250, s, BLINK + kf('bkf', [("0%,49%", "fill:%s" % P['d2']), ("50%,100%", "fill:transparent")]) + '.bkf{animation:bkf 1s steps(1) infinite}', "janela do bloco de notas com o nome d-olivr",
               "estudante de ciência da computação na ufrrj")


# ---------------------------------------------------------------- ficha
MON = ["kkkkkkkkkkkkkkkk", "kbbbbbbbbbbbbbbk", "kbkkkkkkkkkkkkbk", "kbkggggggggggkbk", "kbkggggggggggkbk",
       "kbkggggggggggkbk", "kbkggggggggggkbk", "kbkkkkkkkkkkkkbk", "kbbbbbbbbbbbbbbk", "kkkkkkkkkkkkkkkk",
       "......kbbbbk....", "...kkkkkkkkkkkk.", "...kbbbbbbbbbbk.", "...kkkkkkkkkkkk."]


def ficha():
    s, _ = window(10, 8, 860, 256, "PROPRIEDADES DO SISTEMA", tb='A')
    for i, t in enumerate(("Desempenho", "Sobre")):
        x = 104 + i * 92
        s += raised(x, 36, 88, 19) + R(x + 2, 54, 84, 2, P['gray']) + T(x + 44, 50, t, 12, P['sh'], anchor='middle')
    s += raised(14, 55, 852, 168)
    s += raised(18, 33, 82, 23) + R(20, 54, 78, 4, P['gray']) + T(59, 49, "Geral", 12, anchor='middle')
    s += sunk(30, 70, 92, 76, '#E8EFD5')
    s += pmap(MON, {'k': P['dk'], 'b': '#D8D8CA', 'g': P['tb']}, 44, 80, 4)
    s += R(60, 96, 8, 4, P['hi'], ' class="bk"')
    rows = [("nome", "d-olivr"), ("curso", "ciência da computação — ufrrj"),
            ("foco", "dados · machine learning · engenharia"), ("localização", "brasil"),
            ("status", "estagiária de dados · construindo e aprendendo")]
    for i, (a, b) in enumerate(rows):
        y = 90 + i * 24
        s += T(160, y, a + ":", 12, P['dk'], True)
        if a == "status":
            s += R(282, y - 8, 9, 9, P['mint'], ' class="pulse"') + T(298, y, b, 12)
        else:
            s += T(282, y, b, 12)
    s += R(150, 196, 700, 1, P['sh']) + R(150, 197, 700, 1, P['hi'])
    s += T(160, 214, "copyright (c) d-olivr 2026. todos os direitos reservados ao café.", 10.5, P['sh'])
    cz, czcss = cozy.corner(736, 120, 3)
    s += cz
    for x, t in ((610, "OK"), (690, "Cancelar"), (770, "Aplicar")):
        s += raised(x, 229, 74, 22) + T(x + 37, 244, t, 12, anchor='middle')
    return doc(880, 272, s, BLINK + PULSE + czcss, "janela propriedades do sistema com a ficha da d-olivr",
               "nome d-olivr; ciência da computação na ufrrj; foco em dados, machine learning e engenharia; brasil")


# ---------------------------------------------------------------- arsenal
def arsenal():
    TT, STEP = 14, 0.3
    s, _ = window(10, 8, 860, 396, "TECH STACK", ["File", "Edit", "View", "Help"], tb='B')
    css, idx = '', 0
    for gi, (cat, items) in enumerate(CATS):
        gx, gy = 24, 57 + gi * 80
        s += etched(gx, gy, 832, 70) + R(gx + 10, gy - 8, len(cat) * 8 + 16, 17, P['gray']) + T(gx + 18, gy + 5, cat, 13, P['d2'], True)
        cx, cy = gx + 18, gy + 18
        for it in items:
            cw = 36 + 10 + int(len(it) * 8.4) + 24
            p = idx * STEP / TT * 100
            css += kf('a%d' % idx, [("0%%,%.2f%%" % p, "opacity:0;transform:translateY(6px)"),
                                    ("%.2f%%,90%%" % (p + 1.3), "opacity:1;transform:translateY(0)"),
                                    ("95%,100%", "opacity:0;transform:translateY(6px)")])
            css += '.a%d{animation:a%d %ds ease-out infinite}' % (idx, idx, TT)
            s += '<g class="a%d">' % idx + tile_icon(cx, cy, 36, ICONS[it], TILE[idx % 3]) + T(cx + 46, cy + 24, it, 14) + '</g>'
            cx += cw
            idx += 1
    s += panel(14, 376, 852, 22) + T(22, 391, "4 categorias · 19 tecnologias", 11.5)
    return doc(880, 412, s, css, "tech stack: tecnologias por categoria, com ícones pixelados",
               "; ".join("%s: %s" % (c, ", ".join(i)) for c, i in CATS))


# ---------------------------------------------------------------- tecnologias
def tecnologias():
    TT = 17.1
    s, _ = window(10, 8, 860, 248, "ÁREA DE TRABALHO", tb='A')
    s += sunk(14, 29, 852, 218, '#1B2B17')
    css = kf('hl', [("0%,5.2%", "opacity:1"), ("5.3%,100%", "opacity:0")]) + '.hl{animation:hl %gs linear infinite}' % TT
    cw = 85.2
    for i, (name, code) in enumerate(TECH):
        row, col = (0, i) if i < 10 else (1, i - 10)
        x0 = 18 + (col + (0.5 if row else 0)) * cw
        cx, ty = int(x0 + cw / 2), 40 + row * 104
        tx = cx - 20
        s += tile_icon(tx, ty, 40, ICONS[name], TILE[i % 3])
        s += T(cx, ty + 58, name, 11, '#F3F6E8', anchor='middle')
        lw = len(name) * 7 + 10
        s += ('<g class="hl" opacity="0" style="%s"><rect x="%s" y="%d" width="46" height="46" fill="none" stroke="%s" stroke-width="2"/>'
              '%s%s</g>') % (dly(i, TT / 19, TT), n(tx - 3), ty - 3, P['lime'],
                             R(cx - lw / 2, ty + 47, lw, 16, P['lime']), T(cx, ty + 58, name, 11, P['ink'], anchor='middle'))
    return doc(880, 264, s, css, "área de trabalho com ícones de tecnologias; o destaque verde percorre os ícones",
               ", ".join(t for t, _ in TECH))


# ---------------------------------------------------------------- jornada

# ---- icones pixelados dos marcos (16x16, estilo win98; desenhados por codigo)
MCOL = {'k': '#2E2E27', 'w': '#FFFFFF', 'g': '#C7C7B9', 's': '#8C8C7E', 'y': '#F2D45C', 'Y': '#C79A2A', 'b': '#3A6FD8',
        'B': '#9CC4F2', 'N': '#233B8E', 'r': '#D6403A', 'G': '#4FA64F', 'L': '#98B850', 'c': '#5CC8D6', 'o': '#E8892B'}


def _gray(h):
    r, g, b = int(h[1:3], 16), int(h[3:5], 16), int(h[5:7], 16)
    v = int(0.3 * r + 0.59 * g + 0.11 * b)
    return '#6E6E64' if h == MCOL['k'] else '#%02X%02X%02X' % ((int(150 + v * 0.3),) * 3)


MGRAY = {c: _gray(h) for c, h in MCOL.items()}


class Cv:
    def __init__(self):
        self.g = [['.'] * 16 for _ in range(16)]

    def p(self, x, y, c):
        if 0 <= x < 16 and 0 <= y < 16:
            self.g[y][x] = c

    def r(self, x0, y0, x1, y1, c):
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                self.p(x, y, c)

    def o(self, x0, y0, x1, y1, c):
        self.r(x0, y0, x1, y0, c); self.r(x0, y1, x1, y1, c); self.r(x0, y0, x0, y1, c); self.r(x1, y0, x1, y1, c)

    def rows(self):
        return [''.join(r) for r in self.g]


def ic_books():
    c = Cv()
    c.o(1, 3, 4, 12, 'k'); c.r(2, 4, 3, 11, 'r'); c.p(2, 5, 'w')
    c.o(6, 2, 9, 12, 'k'); c.r(7, 3, 8, 11, 'b'); c.p(7, 4, 'B')
    c.o(11, 4, 14, 12, 'k'); c.r(12, 5, 13, 11, 'G'); c.p(12, 6, 'w')
    c.r(0, 13, 15, 13, 'k'); c.r(0, 14, 15, 14, 'y'); c.r(1, 15, 14, 15, 'k')
    return c.rows()


def ic_beaker():
    c = Cv()
    sp = [(1, 5, 10), (2, 5, 10), (3, 5, 10), (4, 5, 10), (5, 4, 11), (6, 3, 12), (7, 2, 13), (8, 1, 14),
          (9, 1, 14), (10, 1, 14), (11, 1, 14), (12, 1, 14)]
    c.r(4, 0, 11, 0, 'k')
    for y, a, b in sp:
        c.p(a, y, 'k'); c.p(b, y, 'k'); c.r(a + 1, y, b - 1, y, 'L' if y >= 8 else 'w')
    c.r(1, 13, 14, 13, 'k')
    c.p(3, 10, 'w'); c.p(4, 10, 'w'); c.p(8, 9, 'w'); c.p(10, 11, 'w'); c.p(6, 7, 'w')
    c.r(2, 8, 13, 8, 'L')
    return c.rows()


def ic_cert():
    c = Cv()
    c.o(1, 1, 14, 13, 'k'); c.r(2, 2, 13, 12, 'w')
    c.r(4, 3, 11, 3, 'N'); c.r(3, 6, 12, 6, 's'); c.r(3, 8, 8, 8, 's'); c.r(3, 10, 7, 10, 's')
    c.r(12, 12, 13, 15, 'b'); c.r(9, 12, 10, 15, 'b'); c.p(10, 15, 'N'); c.p(13, 15, 'N')
    c.r(10, 8, 12, 8, 'k'); c.r(9, 9, 13, 12, 'k'); c.r(10, 13, 12, 13, 'k')
    c.r(10, 9, 12, 12, 'r'); c.p(11, 10, 'y'); c.p(10, 9, 'o')
    return c.rows()


def ic_monitor():
    c = Cv()
    c.o(0, 1, 15, 11, 'k'); c.r(1, 2, 14, 10, 'g'); c.r(1, 2, 14, 2, 'w')
    c.o(2, 3, 13, 9, 'k'); c.r(3, 4, 12, 8, 'N')
    c.r(4, 6, 5, 8, 'L'); c.r(7, 4, 8, 8, 'y'); c.r(10, 5, 11, 8, 'c')
    c.r(6, 12, 9, 12, 'g'); c.r(2, 13, 13, 14, 'k'); c.r(3, 13, 12, 13, 'g')
    return c.rows()


def ic_cloud():
    c = Cv()
    m = set()
    for cx, cy, rad in ((5, 8, 3.6), (9, 6, 3.9), (12, 9, 3.0)):
        for y in range(16):
            for x in range(16):
                if (x - cx) ** 2 + (y - cy) ** 2 <= rad * rad:
                    m.add((x, y))
    for y in range(9, 13):
        for x in range(3, 15):
            m.add((x, y))
    for (x, y) in m:
        edge = any((x + dx, y + dy) not in m for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))
        c.p(x, y, 'k' if edge else ('w' if (x, y - 1) not in m or c.g[y - 1][x] == 'k' else 'B'))
    for (x, y) in sorted(m, key=lambda t: t[1]):
        if c.g[y][x] != 'k':
            c.p(x, y, 'w' if (y == 0 or c.g[y - 1][x] == 'k' or c.g[y - 1][x] == '.') else 'B')
    c.r(4, 14, 11, 14, 'o'); c.p(12, 13, 'o'); c.p(12, 14, 'o'); c.p(13, 14, 'o')
    return c.rows()


def ic_cap():
    c = Cv()
    for y, a, b in ((2, 7, 8), (3, 5, 10), (4, 3, 12), (5, 1, 14), (6, 3, 12), (7, 5, 10), (8, 7, 8)):
        c.r(a, y, b, y, 'N'); c.p(a, y, 'k'); c.p(b, y, 'k')
    c.r(4, 9, 11, 12, 'N'); c.o(4, 8, 11, 13, 'k'); c.r(5, 13, 10, 13, 'k')
    c.r(7, 4, 8, 4, 'B'); c.r(6, 5, 9, 5, 'B'); c.p(7, 5, 'y'); c.p(8, 5, 'y')
    c.r(14, 6, 14, 11, 'y'); c.r(13, 12, 14, 13, 'Y'); c.p(13, 13, 'y')
    return c.rows()


MICON = [ic_books(), ic_beaker(), ic_cert(), ic_monitor(), ic_cloud(), ic_cap()]

MIL = [("[ANO]", ["início da", "graduação"], "done", 0), ("[ANO]", ["iniciação", "científica"], "done", 1),
       ("2026", ["estágio em", "dados (deloitte)"], "now", 3), ("[ANO]", ["formatura", "(em breve)"], "next", 5)]


def jornada():
    TT, N, BX, BW = 12, 41, 176, 676
    s, _ = window(10, 8, 860, 306, "MARCOS IMPORTANTES", tb='B')
    s += sunk(14, 29, 144, 241, '#DCDCCF')  # espaco reservado para um gif
    cz, czcss = cozy.desk(20, 74, 3)
    s += cz
    s += T(172, 52, "instalando a carreira de d-olivr...", 15, P['ink'], True)
    s += T(172, 72, "aguarde enquanto os marcos são carregados. isso pode levar alguns anos.", 12)
    s += sunk(BX, 88, BW, 24, P['paper'])
    x0 = BX + 11
    css = PULSE + MIL_CSS + czcss
    cw = BW / len(MIL)
    cur = [i for i, m in enumerate(MIL) if m[2] == 'now'][0]
    done = int((BX + cw * (cur + .5) - x0) / 16) + 1
    for k in range(N):
        s += R(x0 + k * 16, 93, 14, 14, '#D6D6C9')
    for k in range(done):
        p = (0.5 + k * 0.15) / TT * 100
        css += kf('g%d' % k, [("0%%,%.2f%%" % p, "opacity:0"), ("%.2f%%,88%%" % (p + 0.4), "opacity:1"), ("94%,100%", "opacity:0")])
        css += '.g%d{animation:g%d %ds linear infinite}' % (k, k, TT)
        s += '<g class="g%d">' % k + R(x0 + k * 16, 93, 14, 14, P['lime']) + R(x0 + k * 16, 93, 14, 3, P['l1']) + '</g>'
    for i, (yr, lab, st, ic) in enumerate(MIL):
        mx = int(BX + cw * (i + .5))
        cls = ' class="pulse"' if st == 'now' else ''
        s += '<g%s>' % cls + mil_icon(ic, mx - 32, 118, 2, st != 'next', st == 'next') + '</g>'
        col = P['sh'] if st == 'next' else P['ink']
        s += T(mx, 204, yr, 13, col, True, 'middle', extra=cls)
        for j, l in enumerate(lab):
            s += T(mx, 220 + j * 14, l, 11, col, anchor='middle')
        stt = {'done': 'concluído', 'now': 'em andamento...', 'next': 'aguardando...'}[st]
        s += T(mx, 266, stt, 10.5, P['d2'] if st != 'next' else P['sh'], st == 'now', 'middle', extra=cls)
    s += R(14, 276, 852, 1, P['sh']) + R(14, 277, 852, 1, P['hi'])
    for x, t, dis in ((594, "< Voltar", False), (678, "Avançar >", True), (770, "Cancelar", False)):
        s += raised(x, 284, 84, 24)
        if dis:
            s += T(x + 43, 301, t, 12, P['hi'], anchor='middle') + T(x + 42, 300, t, 12, P['sh'], anchor='middle')
        else:
            s += T(x + 42, 300, t, 12, anchor='middle')
    return doc(880, 324, s, css, "marcos importantes: barra de progresso da jornada e marcos da carreira",
               "marcos: início da graduação, iniciação científica, estágio em dados (atual), formatura")


# ---------------------------------------------------------------- certificacoes
CERTS = [dict(icon=2, lines=["oracle one tech foundation g9", "data science"], st=("concluída", "done"), yr="[ANO]"),
         dict(icon=4, lines=["aws cloud practitioner", "(clf-c02)"], st=("em preparação...", "next"), yr="previsto: [ANO]")]


def certificacoes():
    s, _ = window(10, 8, 860, 190, "CERTIFICAÇÕES", tb='A')
    css = kf('pop', [("0%", "opacity:0;transform:scale(.94)"), ("100%", "opacity:1;transform:scale(1)")]) + PULSE + MIL_CSS
    for i, c in enumerate(CERTS):
        gx, gy = 24 + i * 420, 40
        css += '.cp%d{animation:pop .5s ease-out both;animation-delay:%gs}' % (i, i * 0.3)
        txt, kind = c['st']
        dim = kind == 'next'  # ainda nao conquistada: card apagado
        g = sunk(gx, gy, 412, 120, '#EAEAE0' if dim else P['paper']) + etched(gx + 8, gy + 8, 396, 104)
        g += mil_icon(c['icon'], gx + 24, gy + 28, 2, not dim, dim)
        for j, l in enumerate(c['lines']):
            col = P['sh'] if dim else (P['ink'] if j == 0 else P['dk'])
            g += T(gx + 108, gy + 46 + j * 20, l, 15 if j == 0 else 13, col, j == 0)
        dot = '#B5B5A8' if dim else (P['mint'] if kind == 'now' else P['lime'])
        g += R(gx + 108, gy + 79, 9, 9, dot, ' class="pulse"' if kind == 'now' else '')
        g += T(gx + 124, gy + 88, txt, 12, P['sh'] if dim else P['d2'], not dim) + T(gx + 108, gy + 104, c['yr'], 11.5, '#A8A89A' if dim else P['sh'])
        s += '<g class="pop cp%d">%s</g>' % (i, g)
    s += panel(14, 172, 852, 22) + T(22, 187, "2 certificações · 1 concluída, 1 em preparação", 11.5)
    return doc(880, 210, s, css, "certificações: oracle one tech foundation g9 data science e aws cloud practitioner",
               "oracle one tech foundation g9 - data science (concluída); aws cloud practitioner (em preparação)")


# ---------------------------------------------------------------- projetos
PROJ = [
    dict(name="Tutor Inteligente", tag="iniciação científica", path="c:\\projetos\\tutor-inteligente",
         chips=["Python", "Scikit-Learn", "Pandas", "Google Colab"],
         desc=["coleta e manipulação de dados do sigaa/ufrrj", "para desenvolver e treinar um agente", "inteligente."],
         st=("em desenvolvimento", "now")),
    dict(name="Telecom X", tag="ciência de dados", path="c:\\projetos\\telecom-x",
         chips=["Python", "Pandas", "Scikit-Learn", "Matplotlib", "Seaborn"],
         desc=["análise exploratória e modelagem preditiva de", "churn para identificar clientes com risco de", "cancelamento."],
         st=("concluído", "done")),
    dict(name="Steam Analisis", tag="machine learning", path="c:\\projetos\\steam-analisis",
         chips=["Python", "PyTorch", "Keras"],
         desc=["análise exploratória e modelagem preditiva dos", "atributos de jogos da steam associados a", "avaliações positivas."],
         st=("concluído", "done")),
    dict(name="AluraStore", tag="análise de dados", path="c:\\projetos\\alurastore",
         chips=["Python", "Pandas", "Matplotlib", "Jupyter"],
         desc=["desempenho de 4 lojas por faturamento,", "avaliações e vendas por categoria para apoiar", "decisão estratégica."],
         st=("concluído", "done")),
]


def projeto(i):
    p, TT = PROJ[i], 16
    d = dly(i, 4, TT)
    s, _ = window(6, 6, 418, 224, p['name'].upper(), tb='ABBA'[i], icon='folder')
    s += T(16, 44, "endereço", 11, P['sh']) + sunk(70, 30, 340, 20, P['paper']) + T(76, 44, p['path'], 11, P['dk'], cls='m')
    s += sunk(12, 54, 406, 138, P['paper']) + T(24, 74, p['tag'], 12, P['d2'], True)
    cx, cy = 24, 84
    for k, c in enumerate(p['chips']):
        w = int(len(c) * 6.6 + 14)
        if cx + w > 410:
            cx, cy = 24, cy + 20
        s += raised(cx, cy, w, 16, TILE[k % 3], P['hi'], P['l1'], P['d1'], P['d2']) + T(cx + w / 2, cy + 12, c, 10.5, P['ink'], anchor='middle')
        cx += w + 6
    for j, l in enumerate(p['desc']):
        s += T(24, cy + 38 + j * 16, l, 12, P['dk'])
    txt, kind = p['st']
    s += sunk(16, 198, 190, 22, P['paper']) + R(24, 205, 9, 9, P['mint'] if kind == 'now' else P['lime'], ' class="pulse"' if kind == 'now' else '')
    s += T(40, 213, txt, 11.5, P['d2'], True)

    def lab(dx):
        return T(337 + dx, 213 + dx, "Abrir repositório", 12, P['dk'], True, 'middle')
    bx, by, bw, bh = 262, 196, 150, 26
    s += '<g class="up" style="%s">%s</g>' % (d, btn(bx, by, bw, bh, lab)) + \
         '<g class="dn" opacity="0" style="%s">%s</g>' % (d, btn(bx, by, bw, bh, lab, True))
    cur = '<g class="cm" style="%s"><g class="ar" opacity="0" style="%s">%s</g>' % (d, d, cursor_arrow(0, 0, 2))
    cur += '<g class="hg" opacity="0" style="%s">%s</g></g>' % (d, ''.join(
        [pmap(HG, {'k': '#000000', 'w': '#FFFFFF'}, -8, -2, 2)]))
    css = (kf('pop', [("0%", "opacity:0;transform:scale(.92)"), ("100%", "opacity:1;transform:scale(1)")]) + PULSE +
           '.win{animation:pop .5s ease-out both;animation-delay:%gs}' % (i * 0.35) +
           kf('up', [("0%,9.9%", "opacity:1"), ("10%,10.8%", "opacity:0"), ("10.9%,11.5%", "opacity:1"), ("11.6%,12.4%", "opacity:0"), ("12.5%,100%", "opacity:1")]) +
           kf('dn', [("0%,9.9%", "opacity:0"), ("10%,10.8%", "opacity:1"), ("10.9%,11.5%", "opacity:0"), ("11.6%,12.4%", "opacity:1"), ("12.5%,100%", "opacity:0")]) +
           kf('cm', [("0%", "transform:translate(420px,60px)"), ("9%,19%", "transform:translate(345px,204px)"), ("19.1%,100%", "transform:translate(420px,60px)")]) +
           kf('ar', [("0%,13%", "opacity:1"), ("13.1%,100%", "opacity:0")]) +
           kf('hg', [("0%,13%", "opacity:0"), ("13.1%,19%", "opacity:1"), ("19.1%,100%", "opacity:0")]) +
           ''.join('.%s{animation:%s %ds linear infinite}' % (k, k, TT) for k in ('up', 'dn', 'cm', 'ar', 'hg')))
    # o cursor so aparece na janela ativa (1/4 do ciclo); fora disso opacity 0 via 'ar'/'hg'
    body = '<g class="win pop">%s</g>%s' % (s, cur)
    return doc(430, 236, body, css, "janela do explorador: projeto %s" % p['name'], " ".join(p['desc']))


# ---------------------------------------------------------------- contato
def _grid(rows, cols):
    return [list(r) for r in rows]


def _icons():
    inner = ["gggggggggggg"] * 12
    inner[1] = inner[2] = "gwwggggggggg"
    inner[4] = inner[5] = "gwwgwwwwwwgg"
    for r in range(6, 11):
        inner[r] = "gwwgwwggwwgg"
    li = ["................", ".kkkkkkkkkkkkkk."] + [".k" + r + "k." for r in inner] + [".kkkkkkkkkkkkkk.", "................"]
    g = [['g'] * 16 for _ in range(12)]
    for c in range(16):
        g[0][c] = g[11][c] = 'k'
    for r in range(12):
        g[r][0] = g[r][15] = 'k'
    for r in range(1, 7):
        g[r][r] = g[r][15 - r] = 'k'
    em = [''.join(r) for r in g]
    b = [['.'] * 16 for _ in range(14)]
    for c in range(5, 11):
        b[0][c] = 'k'
    for r in (1, 2):
        b[r][5] = b[r][10] = 'k'
    for r in range(3, 14):
        for c in range(16):
            b[r][c] = 'k' if r in (3, 13) or c in (0, 15) else 'm'
    for c in range(16):
        b[7][c] = 'k'
    b[7][7] = b[7][8] = b[8][7] = b[8][8] = 'w'
    pf = [''.join(r) for r in b]
    return li, em, pf


def contato(k):
    TT = 9
    W, H = 900, 146
    li, em, pf = _icons()
    maps = [(li, {'k': P['ink'], 'g': P['lime'], 'w': P['hi']}, 8),
            (em, {'k': P['ink'], 'g': P['l1']}, 12),
            (pf, {'k': P['ink'], 'm': P['mint'], 'w': P['hi']}, 9)]
    s, _ = window(6, 6, 888, 134, "ENVIAR PARA...", tb='A')
    s += T(450, 54, "para onde você quer enviar uma mensagem?", 13, anchor='middle')
    css = kf('up', [("0%,10%", "opacity:1"), ("10.1%,15%", "opacity:0"), ("15.1%,100%", "opacity:1")]) + \
        kf('dn', [("0%,10%", "opacity:0"), ("10.1%,15%", "opacity:1"), ("15.1%,100%", "opacity:0")]) + \
        '.up,.dn{animation:up 9s linear infinite}.dn{animation-name:dn}'
    for b, (lab, sub) in enumerate((("LinkedIn", "/in/d-olivr"), ("E-mail", "[SEU E-MAIL]"), ("Portfólio", "[SEU PORTFÓLIO]"))):
        x, y = 35 + b * 300, 68
        d = dly(b, 3, TT)
        rows, cols, oy = maps[b]

        def inner(dx, lab=lab, sub=sub, rows=rows, cols=cols, oy=oy, x=x, y=y):
            return pmap(rows, cols, x + 12 + dx, y + oy + dx, 2) + \
                T(x + 56 + dx, y + 23 + dx, lab, 16, P['dk'], True) + T(x + 56 + dx, y + 40 + dx, sub, 12, P['sh'])
        s += '<g class="up" style="%s">%s</g><g class="dn" opacity="0" style="%s">%s</g>' % (
            d, btn(x, y, 230, 48, inner), d, btn(x, y, 230, 48, inner, True))
    v = doc(W, H, s, css, "janela enviar para: botões de contato linkedin, e-mail e portfólio")
    return v.replace('viewBox="0 0 900 146"', 'viewBox="%d 0 300 146"' % (k * 300))


# ---------------------------------------------------------------- rodape
def rodape():
    s = R(0, 0, 880, 76, '#000000')
    s += '<text class="m" x="440" y="40" font-size="18" fill="%s" text-anchor="middle" textLength="396" lengthAdjust="spacing">agora é seguro desligar o computador</text>' % P['lime']
    s += T(440, 62, "obrigada por passar por aqui :)", 12, P['mint'], anchor='middle', cls='m')
    s += cozy.plant(28, 36, 3) + cozy.plant(824, 36, 3)
    s += raised(0, 80, 880, 40)
    s += raised(4, 85, 78, 30) + R(12, 92, 7, 7, P['d1']) + R(20, 92, 7, 7, P['mint']) + R(12, 100, 7, 7, P['lime']) + R(20, 100, 7, 7, P['tb2'])
    s += T(32, 106, "Iniciar", 13, P['dk'], True)
    s += R(88, 87, 2, 26, P['sh']) + R(90, 87, 1, 26, P['hi'])
    s += sunk(96, 86, 210, 28, P['lt']) + R(104, 94, 12, 12, P['dk']) + R(105, 95, 10, 10, P['hi']) + R(105, 95, 10, 3, P['d1'])
    s += T(122, 105, "d-olivr · readme.md", 12, P['dk'], True)
    s += panel(770, 86, 106, 28) + T(823, 105, "23:59", 12, P['dk'], anchor='middle')
    s += R(779, 93, 8, 14, P['lime']) + R(781, 95, 4, 4, P['hi'])
    return doc(880, 120, s, BLINK, "barra de tarefas: agora é seguro desligar o computador")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    files = {'typing.svg': typing(), 'banner.svg': banner(), 'ficha.svg': ficha(), 'arsenal.svg': arsenal(),
             'tecnologias.svg': tecnologias(), 'jornada.svg': jornada(), 'certificacoes.svg': certificacoes(), 'rodape.svg': rodape()}
    for i in range(4):
        files['projeto-%d.svg' % (i + 1)] = projeto(i)
    for k in range(3):
        files['contato-%d.svg' % (k + 1)] = contato(k)
    files['heatmap.svg'] = gen_heatmap.render(*gen_heatmap.demo(), user=USER)
    for name, svg in files.items():
        (OUT / name).write_text(svg, encoding='utf-8')
        print('%-18s %6.1f KB' % (name, len(svg.encode()) / 1024))


if __name__ == '__main__':
    main()
