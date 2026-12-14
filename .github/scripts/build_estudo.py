#!/usr/bin/env python3
"""gera assets/estudando.svg (player 'estudando agora'). so biblioteca padrao.
edite a lista FAIXAS abaixo e rode: python .github/scripts/build_estudo.py"""
import os, pathlib, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pixelkit import P, R, T, doc, kf, dly, window, sunk, raised, panel, pmap

BG = '#1B2B17'
# (tag, titulo, estado)  estado: 'now' = tocando, 'next' = na fila, 'done' = concluido
FAIXAS = [
    ("dados", "modelagem de dados", "now"),
    ("aws", "clf-c02 · segurança e conformidade", "next"),
    ("aws", "clf-c02 · tecnologia e serviços de nuvem", "next"),
    ("dados", "power bi · aprimorando skills", "next"),
    ("negócio", "contexto de negócio", "next"),
    ("negócio", "engenharia de processos", "next"),
]
ICON = ['....ml...................', '....mnml.................', '....mmnnml...............', '...kmklmnnl..............', '...kmiiklml..............', '...kmiiiilk..............', '.lllmiiiilkgaagghh.......', 'khlnmiiiiliaaacdffhh.....', 'ljmnmiieekieaacddddfh....', 'lnnmliilkmieaacdddddbh...', '.mlkiihjnnieaaccdddbbbh..', '....hhjlnnieaacdddbbbbh..', '...hghmnmlieaafddbbbbggj.', '...hddhihgeehljgbbbdggghl', '...gcdddedgjkjjlhbbgggggk', '...fdddddfhjiiiikgggggggj', '...fdddddfjiiiiijjfdddddj', '...fdddddfjjiiiijjfdddddj', '...ggggggghjiiiikhddddddj', '...ggggggbdjjjjkjfdddddfj', '...hggggbbbdhjjeeddddddg.', '....gggbbbbdcfaaeeddcddj.', '....hgbbbbdddcaaeeedddg..', '.....gbbbddddcaaeeeeddj..', '......fbdddddcaaeeeeei...', '.......fccdddcaaeeeei....', '........hhffdcaaaii......', '...........jggjal........']
ICON_COL = {'m': '#02090B', 'l': '#0E2E2E', 'n': '#000000', 'k': '#145954', 'i': '#19887E', 'g': '#A1A1A0', 'a': '#E9F34B', 'h': '#708F8A', 'c': '#C5C4B7', 'd': '#BEC2BE', 'f': '#B8B9B3', 'j': '#4D6160', 'e': '#56E494', 'b': '#DADADA'}
TAGCOL = {"aws": '#D9A441', "dados": '#98B850', "negócio": '#8DB8A6'}
TT = 6
OUT = pathlib.Path(__file__).resolve().parents[2] / 'assets' / 'estudando.svg'

PLAY = ["k.....", "kk....", "kkk...", "kkkk..", "kkkkk.", "kkkk..", "kkk...", "kk....", "k....."]
PREV = ["k....k", "k...kk", "k..kkk", "k.kkkk", "kkkkkk", "k.kkkk", "k..kkk", "k...kk", "k....k"]
NEXT = ["k....k", "kk...k", "kkk..k", "kkkk.k", "kkkkkk", "kkkk.k", "kkk..k", "kk...k", "k....k"]
PAUSE = ["kk..kk"] * 9


def render():
    n = len(FAIXAS)
    cur = next((i for i, f in enumerate(FAIXAS) if f[2] == 'now'), 0)
    ROW = 24
    py = 142
    ph = n * ROW + 8
    sy = py + ph + 8
    wh = sy + 20 + 8 - 8
    H = wh + 8 + 8
    s, _ = window(10, 8, 860, wh, "ESTUDANDO AGORA", tb='B')
    css = ''

    # display escuro (esquerda) + equalizador (direita)
    s += sunk(14, 29, 560, 70, BG)
    # sem moldura: tons quase pretos viram claros pra nao sumir no fundo escuro
    col = {k: ('#E4EDCB' if sum(int(v[i:i + 2], 16) for i in (1, 3, 5)) < 150 else v) for k, v in ICON_COL.items()}
    s += pmap(ICON, col, 20 + (62 - len(ICON[0]) * 2) // 2, 33 + (62 - len(ICON) * 2) // 2, 2)
    TX = 98
    s += T(TX, 54, "%02d  %s" % (cur + 1, FAIXAS[cur][1]), 17, '#98B850', True)
    s += T(TX, 76, "tocando agora · faixa %d de %d" % (cur + 1, n), 12, '#60B080')
    s += R(TX, 84, 6, 6, '#98B850', ' class="pulse"') + T(TX + 12, 91, "em andamento...", 11, '#98B850')
    s += sunk(578, 29, 288, 70, BG)
    css += kf('eq', [("0%,100%", "transform:scaleY(.15)"), ("30%", "transform:scaleY(1)"), ("55%", "transform:scaleY(.4)"), ("80%", "transform:scaleY(.8)")])
    css += '.eq{transform-box:fill-box;transform-origin:center bottom;animation:eq 1.4s steps(7) infinite}'
    for k in range(25):
        x = 590 + k * 11
        col = '#98B850' if k < 17 else ('#D9A441' if k < 22 else '#C9794F')
        s += R(x, 40, 8, 48, col, ' class="eq" style="animation-delay:-%gs;animation-duration:%gs"' % (round((k * 0.37) % 1.4, 2), round(1.0 + (k % 5) * 0.17, 2)))

    # controles + barra de busca
    bx = 14
    for g, w in ((PREV, 30), (PLAY, 30), (PAUSE, 30), (NEXT, 30)):
        s += raised(bx, 106, w, 28) + pmap(g, {'k': P['dk']}, bx + (w - 12) // 2, 115, 2)
        bx += w + 4
    sx = bx + 8
    sw = 866 - sx
    s += sunk(sx, 106, sw, 28, BG)
    css += kf('sk', [("0%", "transform:translateX(0)"), ("100%", "transform:translateX(%dpx)" % (sw - 30 - 48))])
    css += '.sk{animation:sk %ds linear infinite}' % (TT * 2)
    css += kf('sw', [("0%,100%", "opacity:.35"), ("50%", "opacity:1")]) + '.sk2{animation:sw 2s ease-in-out infinite}'
    for k in range(int((sw - 8) // 12)):
        s += R(sx + 5 + k * 12, 115, 9, 10, '#2C4326')
    s += '<g class="sk">' + ''.join(R(sx + 5 + k * 12, 115, 9, 10, '#98B850' if k else '#DDF5A8') for k in range(4)) + '</g>'

    # playlist
    s += sunk(14, py, 852, ph, P['paper'])
    css += kf('pulse', [("0%,100%", "opacity:1"), ("50%", "opacity:.3")]) + '.pulse{animation:pulse 1.6s ease-in-out infinite}'
    for i, (tag, title, st) in enumerate(FAIXAS):
        y = py + 4 + i * ROW
        if st == 'now':
            s += R(18, y, 844, ROW - 2, '#DDE9B8')
        col = P['ink'] if st != 'next' else P['dk']
        # icone de estado
        if st == 'now':
            s += pmap(PLAY, {'k': '#3F5A22'}, 26, y + 5, 1) + R(26, y + 5, 0, 0, '#000')
        elif st == 'done':
            s += R(26, y + 7, 3, 3, '#60B080') + R(29, y + 10, 3, 3, '#60B080') + R(32, y + 4, 3, 9, '#60B080')
        else:
            s += R(28, y + 8, 4, 4, '#A8957A')
        s += T(48, y + 15, "%02d" % (i + 1), 12, P['sh'], cls='m')
        s += T(78, y + 15, title, 13, col, st == 'now')
        tw = int(len(tag) * 6.6 + 16)
        s += raised(850 - tw - 4, y + 2, tw, 17, TAGCOL[tag], P['hi'], '#E8E8D8', P['sh'], P['dk']) + T(850 - tw - 4 + tw / 2, y + 15, tag, 10.5, P['ink'], True, 'middle')

    # status
    s += panel(14, sy, 852, 20) + T(22, sy + 14, "foco: prova clf-c02 · dados · negócio e processos", 11.5)
    css += '@media (prefers-reduced-motion:reduce){.eq,.sk,.pulse{animation:none!important}}'
    desc = "; ".join("%d. %s%s" % (i + 1, t, " (tocando agora)" if st == 'now' else "") for i, (_, t, st) in enumerate(FAIXAS))
    return doc(880, H, s, css, "player estudando agora: temas que a d-olivr está estudando", desc)


if __name__ == '__main__':
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(render(), encoding='utf-8')
    print('ok', OUT)
