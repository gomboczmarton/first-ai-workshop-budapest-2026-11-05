#!/usr/bin/env python3
"""Build presentation/ai-workshop-part-2.html: the first deck's engine and style, with these slides.

python3 presentation/src/part-2/build.py
"""
import os, re, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
PRES = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, HERE)
from ill import ILLUSTRATIONS

TITLE = 'From requirement to pull request'
shell = open(os.path.join(PRES, 'matt-pocock-skills.html'), encoding='utf-8').read()
a = shell.index('<main class="deck" id="deck" aria-live="polite">') + len('<main class="deck" id="deck" aria-live="polite">')
b = shell.index('<div class="deck-footer" id="deck-footer"')
slides = open(os.path.join(HERE, 'slides.html'), encoding='utf-8').read()
slides = re.sub(r'\{\{ILL:([a-z-]+)\}\}', lambda m: ILLUSTRATIONS[m.group(1)](), slides)
assert '{{ILL:' not in slides
out = shell[:a] + '\n\n' + slides + '\n      ' + shell[b:]
pairs = [
    ('<title>Engineering, not vibe coding</title>', f'<title>{TITLE}</title>'),
    ("How Matt Pocock's agent skills answer the team's concerns about AI-assisted development, and how we roll them out. Self-contained slide deck.",
     'AI workshop part 2: key terms, one feature from requirement to pull request in your own stack, and our own AI SDLC. Self-contained slide deck.'),
    ('<span>Engineering, not vibe coding</span>', f'<span>{TITLE}</span>'),
    ("' · Engineering, not vibe coding'", f"' · {TITLE}'"),
]
for old, new in pairs:
    assert out.count(old) == 1, old
    out = out.replace(old, new)
path = os.path.join(PRES, 'ai-workshop-part-2.html')
open(path, 'w', encoding='utf-8').write(out)
print('wrote', path, len(out), 'bytes', out.count('<section class="slide'), 'slides')
