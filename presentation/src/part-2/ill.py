"""Dead-simple illustrations: coloured outline boxes and pills on a black canvas.

Each function returns an inline SVG string. The drawing kit is deliberately tiny:
rect / pill (with a faint offset "echo" stroke for a hand-drawn feel), text, arrow.
"""

C = dict(blue='#5b9dff', orange='#ff9640', green='#3fd07f', red='#ff5c5c', purple='#b58cff',
         yellow='#ffd23f', gray='#5f5f5f', ink='#f2f1ee', dim='#8d8d8a')


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def rect(x, y, w, h, c, rx=10, sw=2.6, dash=None, opacity=1, echo=True):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    o = f' opacity="{opacity}"' if opacity != 1 else ''
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="none" stroke="{C[c]}" stroke-width="{sw}"{d}{o}/>'
    if echo:
        s += (f'<rect x="{x + 1.8}" y="{y + 1.4}" width="{w}" height="{h}" rx="{rx}" fill="none" '
              f'stroke="{C[c]}" stroke-width="1.1" opacity="{0.42 * opacity:.2f}"{d}/>')
    return s


def pill(x, y, w, h, c, **kw):
    return rect(x, y, w, h, c, rx=h / 2, **kw)


def text(x, y, s, size=17, c='ink', anchor='start', weight=500, opacity=1):
    o = f' opacity="{opacity}"' if opacity != 1 else ''
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{C[c]}" text-anchor="{anchor}" '
            f'font-weight="{weight}"{o}>{esc(s)}</text>')


def arrow(d, mid, c='dim', sw=2, dash=None):
    ds = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<path d="{d}" fill="none" stroke="{C[c]}" stroke-width="{sw}" stroke-linecap="round"{ds} marker-end="url(#{mid})"/>'


def svg(name, w, h, body, label):
    mid = 'ah-' + name
    return (f'<div class="ill"><svg viewBox="0 0 {w} {h}" role="img" aria-label="{esc(label)}">'
            f'<defs><marker id="{mid}" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="8" markerHeight="8" '
            f'orient="auto-start-reverse"><path d="M1 1 L9 5 L1 9" fill="none" stroke="{C["dim"]}" stroke-width="1.6" '
            f'stroke-linecap="round" stroke-linejoin="round"/></marker></defs>'
            + body.replace('url(#M)', f'url(#{mid})') + '</svg></div>')




def box(x, y, w, h, c, title, sub=None, size=17):
    b = rect(x, y, w, h, c) + text(x + w / 2, y + (h / 2 + 6 if not sub else h / 2 - 4), title, size, 'ink', 'middle', weight=600)
    if sub:
        b += text(x + w / 2, y + h / 2 + 18, sub, 13, 'dim', 'middle')
    return b


def agent_loop():
    b = []
    b.append(box(40, 70, 170, 70, 'yellow', 'you', 'a goal'))
    b.append(arrow('M 214 105 L 300 105', 'M'))
    b.append(box(310, 40, 210, 130, 'purple', 'model', 'thinks: next step'))
    b.append(arrow('M 524 80 L 640 80', 'M'))
    b.append(box(650, 40, 230, 80, 'blue', 'tool', 'read · edit · run · search'))
    b.append(arrow('M 690 124 C 690 215, 415 215, 415 176', 'M'))
    b.append(text(550, 236, 'the result goes back into the context', 14, 'dim', 'middle'))
    b.append(text(590, 64, 'call', 14, 'dim', 'middle'))
    b.append(text(800, 150, '+ MCP: plug in', 14, 'dim', 'middle'))
    b.append(text(800, 170, 'more tools', 14, 'dim', 'middle'))
    b.append(text(460, 268, 'repeat until done · then report', 15, 'green', 'middle'))
    return svg('loop', 920, 285, ''.join(b), 'Agent loop: you give a goal, the model picks a tool, the result goes back into the context, repeat until done.')


def context_window():
    b = []
    parts = [('system prompt', 'gray', 130), ('AGENTS.md', 'yellow', 110), ('skill', 'purple', 70), ('files read', 'blue', 170),
             ('tool results', 'blue', 150), ('chat', 'green', 110)]
    x = 30
    for label, c, w in parts:
        b.append(rect(x, 60, w - 8, 64, c, rx=8))
        b.append(text(x + (w - 8) / 2, 98, label, 14, 'ink', 'middle'))
        x += w
    b.append(rect(x, 60, 930 - x, 64, 'gray', rx=8, dash='5 6', opacity=.8))
    b.append(text(x + (930 - x) / 2, 98, 'free', 14, 'dim', 'middle'))
    b.append(text(30, 40, 'the context window: everything the model sees in this session', 15, 'dim'))
    b.append(text(30, 160, 'Fuller window → less focus ("context rot"). Fresh session per task.', 15, 'dim'))
    return svg('ctx', 960, 180, ''.join(b), 'The context window holds the system prompt, AGENTS.md, skills, files read, tool results and the chat. The fuller it gets, the less focused the model.')


def skill_subagent():
    b = []
    b.append(rect(16, 100, 190, 110, 'yellow'))
    b.append(text(111, 150, 'main', 22, 'ink', 'middle', weight=700))
    b.append(text(111, 178, 'agent', 22, 'ink', 'middle', weight=700))
    b.append(rect(300, 20, 200, 80, 'purple'))
    b.append(text(400, 58, 'skill', 22, 'ink', 'middle', weight=700))
    b.append(text(400, 84, 'SKILL.md', 15, 'dim', 'middle'))
    b.append(arrow('M 296 70 L 212 120', 'M'))
    b.append(text(250, 76, 'loaded', 15, 'dim', 'middle'))
    b.append(rect(300, 200, 200, 80, 'blue'))
    b.append(text(400, 238, 'subagent', 22, 'ink', 'middle', weight=700))
    b.append(text(400, 264, 'own context', 15, 'dim', 'middle'))
    b.append(arrow('M 212 180 L 296 222', 'M'))
    b.append(arrow('M 296 262 L 212 205', 'M'))
    b.append(text(160, 268, 'summary back', 15, 'dim', 'middle'))
    b.append(text(258, 184, 'task', 15, 'dim', 'middle'))
    return svg('skill', 520, 300, ''.join(b), 'A skill is a recipe loaded into the main agent. A subagent is a fresh helper with its own context that returns only a summary.')


def harness():
    b = []
    b.append(rect(14, 14, 532, 300, 'blue', rx=150))
    b.append(text(280, 62, 'harness', 24, 'blue', 'middle', weight=700))
    b.append(box(200, 138, 160, 64, 'purple', 'model', size=24))
    for label, x, y in [('AGENTS.md', 110, 120), ('skills', 110, 230), ('tools · MCP', 450, 120),
                        ('checks · CI', 450, 230), ('review · you', 280, 270)]:
        b.append(text(x, y, label, 20, 'ink', 'middle', weight=600))
    return svg('harness', 560, 328, ''.join(b), 'The harness surrounds the model: AGENTS.md, skills, tools and MCP, checks and CI, and human review.')


def verify_eval():
    b = []
    b.append(text(30, 34, 'verification · deterministic', 15, 'green', weight=600))
    b.append(box(30, 50, 150, 56, 'gray', 'same input'))
    b.append(arrow('M 184 78 L 236 78', 'M'))
    b.append(box(246, 50, 190, 56, 'green', 'check', 'test · build · lint'))
    b.append(arrow('M 440 78 L 492 78', 'M'))
    b.append(box(502, 50, 120, 56, 'green', 'pass/fail'))
    b.append(text(30, 154, 'evaluation · measured', 15, 'orange', weight=600))
    for i in range(5):
        b.append(rect(30 + i * 28, 170, 22, 56, 'gray', rx=5))
    b.append(text(100, 246, 'many runs', 13, 'dim', 'middle'))
    b.append(arrow('M 184 198 L 236 198', 'M'))
    b.append(box(246, 170, 190, 56, 'orange', 'judge', 'rubric · LLM judge'))
    b.append(arrow('M 440 198 L 492 198', 'M'))
    b.append(box(502, 170, 120, 56, 'orange', '87 %'))
    return svg('ve', 660, 260, ''.join(b), 'Verification: the same input always gets the same pass or fail. Evaluation: many runs are scored by a rubric or a judge into a rate.')


def rag():
    b = []
    b.append(box(30, 70, 150, 60, 'yellow', 'question'))
    b.append(arrow('M 184 100 L 236 100', 'M'))
    b.append(box(246, 30, 170, 60, 'blue', 'retrieve', 'search our docs'))
    b.append(box(246, 120, 170, 60, 'gray', 'our docs · code', size=14))
    b.append(arrow('M 330 116 L 330 94', 'M'))
    b.append(arrow('M 420 60 L 472 90', 'M'))
    b.append(box(482, 70, 170, 60, 'purple', 'model', 'with the excerpts'))
    b.append(arrow('M 656 100 L 708 100', 'M'))
    b.append(box(718, 70, 170, 60, 'green', 'grounded answer'))
    return svg('rag', 920, 200, ''.join(b), 'RAG: retrieve relevant excerpts from our documents, put them in the context, and the model answers from them.')


def vertical_slice():
    b = []
    layers = ['UI', 'API', 'database', 'tests · verify']
    for i, l in enumerate(layers):
        y = 30 + i * 52
        b.append(text(30, y + 32, l, 15, 'dim'))
        for j in range(5):
            x = 190 + j * 140
            b.append(rect(x, y, 128, 42, 'gray', rx=6, sw=1.6, echo=False, opacity=.7))
    b.append(rect(184, 22, 140, 214, 'yellow', rx=10, sw=3))
    b.append(text(254, 262, '01 · walking skeleton', 14, 'yellow', 'middle', weight=600))
    b.append(rect(324, 22, 140, 214, 'green', rx=10, sw=2.2, dash='6 6'))
    b.append(text(394, 262, '02 …', 14, 'green', 'middle'))
    return svg('vslice', 900, 280, ''.join(b), 'Vertical slices: ticket 01, the walking skeleton, cuts through UI, API, database and tests at once; the next tickets are further slices.')


def verify_pipeline():
    b = []
    steps = [('format · lint', 'gray'), ('compile · types', 'blue'), ('unit tests', 'purple'), ('integration', 'orange'), ('end to end', 'gray')]
    x = 20
    for i, (s, c) in enumerate(steps):
        b.append(box(x, 50, 150, 60, c, s, size=15))
        if i < len(steps) - 1:
            b.append(arrow(f'M {x + 154} 80 L {x + 176} 80', 'M'))
        x += 180
    b.append(text(560, 140, 'Testcontainers: a real database in Docker', 13, 'dim', 'middle'))
    b.append(text(470, 30, './verify.sh · one command, same result every time', 15, 'green', 'middle', weight=600))
    return svg('vpipe', 920, 160, ''.join(b), 'The verify command runs format and lint, compile, unit tests, integration tests with a real database, and optionally end-to-end tests.')


ILLUSTRATIONS = {
    'agent-loop': agent_loop, 'context': context_window, 'skill-subagent': skill_subagent, 'harness': harness,
    'verify-eval': verify_eval, 'rag': rag, 'vertical-slice': vertical_slice, 'verify-pipeline': verify_pipeline,
}


def harness_benchmark():
    """LangChain, 17 Feb 2026: gpt-5.2-codex on Terminal Bench 2.0, harness tuned, model fixed."""
    b = []
    base, top = 250, 40                      # y of 0 % and of 80 %
    def y(v): return base - (base - top) * v / 80
    for v in (0, 20, 40, 60, 80):
        b.append(f'<line x1="70" y1="{y(v)}" x2="470" y2="{y(v)}" stroke="#2a2a2a" stroke-width="1"/>')
        b.append(text(58, y(v) + 5, f'{v} %', 12, 'dim', 'end'))
    for x, v, c, label in ((120, 52.8, 'gray', 'before'), (300, 66.5, 'green', 'after')):
        b.append(f'<rect x="{x}" y="{y(v)}" width="110" height="{base - y(v)}" rx="6" fill="none" stroke="{C[c]}" stroke-width="2.6"/>')
        b.append(text(x + 55, y(v) - 12, f'{v} %', 20, 'ink', 'middle', weight=700))
        b.append(text(x + 55, base + 24, label, 14, 'dim', 'middle'))
    b.append(text(270, 300, 'same model: gpt-5.2-codex · only the harness changed', 13, 'dim', 'middle'))
    return svg('hbench', 500, 315, ''.join(b), 'Terminal Bench 2.0, same model gpt-5.2-codex: 52.8 percent before and 66.5 percent after changing only the harness.')


ILLUSTRATIONS['harness-benchmark'] = harness_benchmark
