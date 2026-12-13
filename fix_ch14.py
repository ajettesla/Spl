with open('/tmp/opencode/Spl/spl.md', 'r', encoding='utf-8') as f:
    content = f.read()

old = '''| [Chapter 14 — SPL2 Deep Dive](#chapter-14--spl2-deep-dive-reference) — **Reference

**Part VII — Practice**'''

new = '''| [Chapter 14 — SPL2 Deep Dive](#chapter-14--spl2-deep-dive-reference) — **Reference**"""

if old in content:
    content = content.replace(old, new)
    with open('/tmp/opencode/Spl/spl.md', 'w', encoding='utf-8') as f:
        f.write(content)
    print('Success!')
else:
    print('Not found!')
    idx = content.find('| [Chapter 14 — SPL2 Deep Dive')
    if idx >= 0:
        print(repr(content[idx:idx+200]))