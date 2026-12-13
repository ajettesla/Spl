with open('/tmp/opencode/Spl/spl.md', 'r') as f:
    content = f.read()

old = '''### Part VI — Performance & Optimization
- [Chapter 7 — Performance, Reference & Cheat Sheets](#chapter-7--performance-reference--cheat-sheets) — **Reference**'''

new = '''### Part VI — Performance & Optimization
- [Chapter 7 — Performance, Reference & Cheat Sheets](#chapter-7--performance-reference--cheat-sheets) — **Reference**
- [Chapter 13 — Performance, Reference & Cheat Sheets Additions](#chapter-13--performance-reference--cheat-sheets-additions) — **Reference**
- [Chapter 14 — SPL2 Deep Dive](#chapter-14--spl2-deep-dive-reference) — **Reference'''

if old in content:
    content = content.replace(old, new)
    with open('/tmp/opencode/Spl/spl.md', 'w') as f:
        f.write(content)
    print('Success!')
else:
    print('Not found!')