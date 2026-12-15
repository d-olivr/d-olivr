#!/usr/bin/env python3
"""traduz os svgs de assets/ (pt-br) para ingles e grava em assets/en/.
uso:  python .github/scripts/build_en.py            # todos
      python .github/scripts/build_en.py heatmap    # so um (sem a extensao)
so biblioteca padrao. os textos ficam nos dicionarios abaixo: e so editar e rodar de novo.
titulos de janela (fonte pixel) sao redesenhados com o pixelkit."""
import html
import os
import pathlib
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from xml.sax.saxutils import escape  # noqa: E402
from pixelkit import P, R, T, doc, kf, dly, window, sunk, ptext  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC, DST = ROOT / 'assets', ROOT / 'assets' / 'en'

# ---- titulos de janela (fonte pixel). o que nao esta aqui fica como esta -------------------
TITLES = {
    'banner': 'D-OLIVR - NOTEPAD', 'certificacoes': 'CERTIFICATIONS', 'jornada': 'KEY MILESTONES',
    'heatmap': 'CONTRIBUTION HEATMAP', 'linguagens': 'MOST USED LANGUAGES', 'estudando': 'NOW STUDYING',
    'projeto-1': 'INTELLIGENT TUTOR', 'contato-1': 'SEND TO...', 'contato-2': 'SEND TO...', 'contato-3': 'SEND TO...',
}

# ---- textos (<text>) comuns a varios arquivos ----------------------------------------------
COMMON = {
    'Portfólio': 'Portfolio', '[SEU E-MAIL]': '[YOUR E-MAIL]', '[SEU PORTFÓLIO]': '[YOUR PORTFOLIO]',
    'concluído': 'completed', 'concluída': 'completed', 'em desenvolvimento': 'in development',
    'em andamento...': 'in progress...', 'em preparação...': 'in preparation...',
}
TEXTS = {
    'banner': {'oi ! seja bem vindo ao meu perfil :-)': 'hi ! welcome to my profile :-)', 'pt-BR': 'en-US'},
    'certificacoes': {'previsto: 2027': 'expected: 2027',
                      '2 certificações · 1 concluída, 1 em preparação': '2 certifications · 1 completed, 1 in preparation'},
    'arsenal': {'Linguagens': 'Languages', 'Engenharia & Cloud': 'Engineering & Cloud',
                '4 categorias · 19 tecnologias': '4 categories · 19 technologies'},
    'jornada': {'instalando a carreira de d-olivr...': 'installing the career of d-olivr...',
                'aguarde enquanto os marcos são carregados. isso pode levar alguns anos.': 'please wait while the milestones load. this may take a few years.',
                'início da': 'start of', 'graduação': 'university', 'iniciação': 'undergrad', 'científica': 'research',
                'estágio em': 'data internship', 'dados (deloitte)': '(deloitte)', 'formatura': 'graduation',
                '(em breve)': '(coming soon)', 'aguardando...': 'waiting...',
                '< Voltar': '< Back', 'Avançar >': 'Next >', 'Cancelar': 'Cancel'},
    'projeto-1': {'iniciação científica': 'undergrad research',
                  'coleta e manipulação de dados do sigaa/ufrrj': 'collecting and processing sigaa/ufrrj data',
                  'para desenvolver e treinar um agente': 'to develop and train an intelligent',
                  'inteligente.': 'agent.'},
    'projeto-2': {'ciência de dados': 'data science',
                  'análise exploratória e modelagem preditiva de': 'exploratory analysis and predictive modeling of',
                  'churn para identificar clientes com risco de': 'churn to identify customers at risk of',
                  'cancelamento.': 'cancelling.'},
    'projeto-3': {'chatbot acadêmico': 'academic chatbot',
                  'chatbot do telegram para alunos de computação': 'telegram chatbot for ufrrj computer science',
                  'da ufrrj: disciplinas, matrícula e análise do': 'students: courses, enrollment and transcript',
                  'histórico com k-means.': 'analysis with k-means.'},
    'projeto-4': {'análise de dados': 'data analysis',
                  'desempenho de 4 lojas por faturamento,': 'performance of 4 stores by revenue,',
                  'avaliações e vendas por categoria para apoiar': 'reviews and sales by category to support',
                  'decisão estratégica.': 'strategic decisions.'},
    'estudando': {'tocando agora · faixa 1 de 6': 'now playing · track 1 of 6', '01  modelagem de dados': '01  data modeling',
                  'modelagem de dados': 'data modeling', 'dados': 'data', 'negócio': 'business',
                  'clf-c02 · segurança e conformidade': 'clf-c02 · security and compliance',
                  'clf-c02 · tecnologia e serviços de nuvem': 'clf-c02 · cloud technology and services',
                  'power bi · aprimorando skills': 'power bi · leveling up skills',
                  'contexto de negócio': 'business context', 'engenharia de processos': 'process engineering',
                  'foco: prova clf-c02 · dados · negócio e processos': 'focus: clf-c02 exam · data · business and processes'},
    'contato-1': {'para onde você quer enviar uma mensagem?': 'where do you want to send a message?'},
    'contato-2': {'para onde você quer enviar uma mensagem?': 'where do you want to send a message?',
                  'clique para enviar': 'click to send'},
    'contato-3': {'para onde você quer enviar uma mensagem?': 'where do you want to send a message?',
                  'EM BREVE!': 'COMING SOON!'},
    'rodape': {'Iniciar': 'Start', 'obrigado pela visita :-)': 'thanks for visiting :-)',
               'arte das plantas por: coffee beans dev / tailside': 'plant art by: coffee beans dev / tailside'},
}
for _n in ('projeto-1', 'projeto-2', 'projeto-3', 'projeto-4'):
    TEXTS[_n]['endereço'] = 'address'
    TEXTS[_n]['Abrir repositório'] = 'Open repository'

# ---- padroes com numeros (heatmap/linguagens: o texto muda a cada rodada da action) -------------
def _dias(n):
    return '%s day%s' % (n, '' if n == '1' else 's')


REGEX = [
    (r'desfragmentando contribuições de (.+)\.\.\. \(1 bloco = 1 dia\)', lambda m: "defragmenting %s's contributions... (1 block = 1 day)" % m.group(1)),
    (r'legenda:', lambda m: 'legend:'), (r'menos', lambda m: 'less'), (r'mais', lambda m: 'more'),
    (r'total no último ano: (.+)', lambda m: 'total, last year: %s' % m.group(1)),
    (r'maior sequência: (\d+) dias', lambda m: 'longest streak: %s' % _dias(m.group(1))),
    (r'sequência atual: (\d+) dias', lambda m: 'current streak: %s' % _dias(m.group(1))),
    (r'dia mais ativo: (\d\d)/(\d\d) \((\d+)\)', lambda m: 'most active day: %s/%s (%s)' % (m.group(2), m.group(1), m.group(3))),
    (r'commits \(último ano\): (.+)', lambda m: 'commits (last year): %s' % m.group(1)),
    (r'repositórios: (.+)', lambda m: 'repositories: %s' % m.group(1)),
    (r'estrelas: (.+)', lambda m: 'stars: %s' % m.group(1)),
    (r'analisando o código de (.+)\.\.\. \(1 bloco = ([\d.]+)% do total\)', lambda m: "analyzing %s's code... (1 block = %s%% of total)" % (m.group(1), m.group(2))),
    (r'outros', lambda m: 'other'),
    (r'(\d+) linguagens · (\d+) repositórios analisados', lambda m: '%s languages · %s repositories analyzed' % (m.group(1), m.group(2))),
    (r'atualizado em (\d\d)/(\d\d)/(\d{4})', lambda m: 'updated on %s-%s-%s' % (m.group(3), m.group(2), m.group(1))),
    (r'grade de contribuições do github gerada em (\S+); total (\S+)', lambda m: 'github contribution grid generated on %s; total %s' % (m.group(1), m.group(2))),
    (r'Mapa de calor: contribuições de (.+) no último ano', lambda m: "Heatmap: %s's contributions in the last year" % m.group(1)),
    (r'Linguagens mais usadas por (.+) nos repositórios do github', lambda m: "Most used languages by %s across github repositories" % m.group(1)),
]

# ---- <title>/<desc>/aria-label ---------------------------------------------------------------
META = {
    'banner': ('notepad window with the name d-olivr', 'computer science student at ufrrj'),
    'certificacoes': ('certifications: oracle one tech foundation g9 data science and aws cloud practitioner',
                      'oracle one tech foundation g9 - data science (completed); aws cloud practitioner (in preparation)'),
    'arsenal': ('tech stack: technologies by category, with pixel icons',
                'Languages: Python, Go, C, Java, HTML, CSS, JavaScript; Data & Analytics: Pandas, NumPy, Power BI; Machine Learning: Scikit-learn, PyTorch, LangChain, Keras; Engineering & Cloud: Docker, Git, SQL, MySQL, Databricks'),
    'jornada': ('key milestones: progress bar of the journey and career milestones',
                'milestones: start of university, undergrad research, data internship (current), graduation'),
    'projeto-1': ('explorer window: project Intelligent Tutor', 'collecting and processing sigaa/ufrrj data to develop and train an intelligent agent.'),
    'projeto-2': ('explorer window: project Telecom X', 'exploratory analysis and predictive modeling of churn to identify customers at risk of cancelling.'),
    'projeto-3': ('explorer window: project CompBot UFRRJ', 'telegram chatbot for ufrrj computer science students: courses, enrollment and transcript analysis with k-means.'),
    'projeto-4': ('explorer window: project AluraStore', 'performance of 4 stores by revenue, reviews and sales by category to support strategic decisions.'),
    'estudando': ('now studying player: topics d-olivr is studying',
                  '1. data modeling (now playing); 2. clf-c02 · security and compliance; 3. clf-c02 · cloud technology and services; 4. power bi · leveling up skills; 5. business context; 6. process engineering'),
    'contato-1': ('send to window: contact buttons for linkedin, e-mail and portfolio', ''),
    'contato-2': ('send to window: contact buttons for linkedin, e-mail and portfolio', ''),
    'contato-3': ('send to window: contact buttons for linkedin, e-mail and portfolio', ''),
    'rodape': ('taskbar: thanks for visiting', ''),
}


def _txt_node(name, raw):
    t = html.unescape(raw.strip())
    if not t:
        return raw
    mp = re.fullmatch(r'c:\\projetos\\(.+)', t)
    if mp:
        return raw.replace('projetos', 'projects')
    new = TEXTS.get(name, {}).get(t) or COMMON.get(t)
    if new is None:
        for pat, fn in REGEX:
            m = re.fullmatch(pat, t)
            if m:
                new = fn(m)
                break
    if new is None:
        return raw
    lead = raw[:len(raw) - len(raw.lstrip())]
    trail = raw[len(raw.rstrip()):]
    return lead + escape(new) + trail


def _recenter(svg, name):
    """tspans centralizados 'na mao' (x negativo): escala o deslocamento pelo tamanho do texto novo."""
    pt = TEXTS.get(name, {})

    def fix(m):
        x, text = float(m.group(1)), html.unescape(m.group(2).strip())
        old = next((k for k, v in pt.items() if escape(v) == m.group(2).strip()), None)
        return m.group(0) if old is None else m.group(0).replace('x="%s"' % m.group(1), 'x="%.1f"' % (x * len(text) / len(old)))
    return re.sub(r'<tspan x="(-[\d.]+)"[^>]*>([^<]*)</tspan>', fix, svg)


def _title(svg, name):
    if name not in TITLES:
        return svg
    m = re.search(r'<path d="M\d+ (14|16)[^"]*" fill="(#[0-9A-Fa-f]{6})"/>', svg)
    if not m:
        print('  aviso: titulo em pixel nao encontrado em', name)
        return svg
    y0 = int(m.group(1))
    return svg[:m.start()] + ptext(TITLES[name], 34 if y0 == 16 else 30, y0, 2, m.group(2)) + svg[m.end():]


def translate(name, svg):
    if name == 'typing':
        return typing_en()
    svg = _title(svg, name)
    svg = re.sub(r'>([^<>]+)<', lambda m: '>' + _txt_node(name, m.group(1)) + '<', svg)
    svg = _recenter(svg, name)
    if name == 'rodape':  # photopea quebrou a frase em varios tspans
        svg = svg.replace('<tspan x="-179.1" y="0" class="t13">arte das plantas por: </tspan>',
                          '<tspan x="-149.9" y="0" class="t13">plant art by: </tspan>')
    # <title>/<desc>/aria-label (os dinamicos passam pelos mesmos padroes dos textos)
    def _attr_dyn(m):
        v = html.unescape(m.group(2))
        for pat, fn in REGEX:
            mm = re.fullmatch(pat, v)
            if mm:
                return m.group(1) + escape(fn(mm)) + m.group(3)
        if name == 'linguagens' and m.group(1).startswith('<desc>'):
            return m.group(1) + escape(v.replace('outros', 'other')) + m.group(3)
        return m.group(0)
    svg = re.sub(r'(aria-label=")([^"]*)(")', _attr_dyn, svg)
    svg = re.sub(r'(<title>)([^<]*)(</title>)', _attr_dyn, svg)
    svg = re.sub(r'(<desc>)([^<]*)(</desc>)', _attr_dyn, svg)
    if name in META:
        ti, de = META[name]
        svg = re.sub(r'aria-label="[^"]*"', 'aria-label="%s"' % escape(ti), svg, count=1)
        svg = re.sub(r'<title>[^<]*</title>', '<title>%s</title>' % escape(ti), svg, count=1)
        if de:
            svg = re.sub(r'<desc>[^<]*</desc>', '<desc>%s</desc>' % escape(de), svg, count=1)
    return svg


# ---- typing: precisa ser regerado (largura do texto, passos da animacao) -------------------------
def typing_en():
    lines = ["i study computer science at ufrrj", "i like understanding how things really work",
             "i love mixing creativity and technology :-)"]
    BG = '#1B2B17'
    k = len(lines)
    TT, X, PW = 7 * k, 160, 11
    u = (100.0 / k) / 25

    def pc(v):
        return '%.2f%%' % (v * u)
    BLINK = kf('bk', [("0%,49%", "opacity:1"), ("50%,100%", "opacity:0")]) + '.bk{animation:bk 1s steps(1) infinite}'
    s, _ = window(10, 8, 860, 84, "COMMAND PROMPT", tb='B')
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
    return doc(880, 100, s, css, "text typing and erasing in a command prompt: d-olivr's introduction", " | ".join(lines))


def main(names):
    DST.mkdir(parents=True, exist_ok=True)
    allnames = sorted(p.stem for p in SRC.glob('*.svg') if not p.stem.startswith('btn-') and p.stem not in ('ficha', 'tecnologias'))
    for name in (names or allnames):
        svg = (SRC / (name + '.svg')).read_text(encoding='utf-8')
        out = translate(name, svg)
        (DST / (name + '.svg')).write_text(out, encoding='utf-8')
        print('ok  assets/en/%s.svg' % name)


if __name__ == '__main__':
    main(sys.argv[1:])
