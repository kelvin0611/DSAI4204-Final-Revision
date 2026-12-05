"""Insert collapsed screenshots into a part file.
python3 shots/ins_shots.py parts/<page> shots/notes_<X>.txt shots/map_<X>.json
notes: 'KEY|page|title' line followed by 2-4 point lines.
map:   [[anchor_text, 'concept'|'after'|'before', [[KEY,page],...]], ...]
       concept = insert just before the closing </div> of the .concept card containing anchor."""
import re, sys, html, json
part, notes, mapf = sys.argv[1:4]
s = open(part).read()
shots = {}; cur = None
for l in open(notes):
    l = l.rstrip('\n')
    if not l.strip(): continue
    m = re.match(r'^([A-Za-z0-9]+)\|(\d+)\|(.*)$', l)
    if m: cur = (m[1], m[2]); shots[cur] = [m[3]]
    else: shots[cur].append(l.strip())
PAPER = {'PP22': '2022 期考原題', 'PP23': '2023 期考原題', 'PP24': '2024 期考原題', 'PP25': '2025 期考原題',
         'MX': '2026 期中 Paper X（附答案）', 'MY': '2026 期中 Paper Y（附答案）',
         'Q0': 'Mock Quiz 0', 'Q1': 'Quiz 1', 'Q2': 'Quiz 2', 'Q3': 'Quiz 3', 'Q4': 'Quiz 4', 'Q5': 'Quiz 5'}
def label(k, p):
    if k in PAPER: return f'{PAPER[k]} 第 {p} 頁', True
    m = re.match(r'^T(\d)(A?)$', k)
    if m: return f'Tutorial T{m[1]} FAQ{"（答案）" if m[2] else "（題目）"} 第 {p} 頁', True
    names = {'DP': 'Data Preprocessing', 'DW1': 'Data Warehouse 1', 'DW2': 'Data Warehouse 2', 'RC': 'Revision Class',
             'FDW': 'FAQ-DW', 'FDWA': 'FAQ-DW 答案', 'FDP': 'FAQ-Preprocessing', 'FDPA': 'FAQ-Preprocessing 答案'}
    return f'{names.get(k, k)} slide {p}', False
def block(k, p):
    t = shots[(k, p)]; pts = t[1:]
    assert 2 <= len(pts) <= 4, (k, p, len(pts))
    lab, paper = label(k, p)
    li = ''.join(f'<li>{x}</li>' for x in pts)
    cls = 'shot paper' if paper else 'shot'
    return (f'<details class="{cls}"><summary>📷 {lab}：{html.escape(t[0], quote=False)}</summary><figure>'
            f'<img src="img/{k}/p{p}.jpg" loading="lazy" alt="{lab}"><ul>{li}</ul></figure></details>\n')
mp = json.load(open(mapf)); used = set(); ops = []
for anchor, kind, items in mp:
    i = s.find(anchor); assert i >= 0, ("anchor not found", anchor)
    assert s.find(anchor, i + 1) < 0, ("anchor not unique", anchor)
    if kind == 'concept':
        st = s.rfind('<div class="concept"', 0, i); depth = 0
        for m in re.finditer(r'<div\b|</div>', s[st:]):
            depth += 1 if m[0] == '<div' else -1
            if depth == 0: pos = st + m.start(); break
    elif kind == 'after': pos = s.find('\n', i) + 1
    elif kind == 'before': pos = s.rfind('\n', 0, i) + 1
    b = ''
    for k, p in items:
        assert (k, str(p)) not in used, ("duplicate", k, p); used.add((k, str(p))); b += block(k, str(p))
    ops.append((pos, b))
for pos, b in sorted(ops, reverse=True): s = s[:pos] + b + s[pos:]
open(part, 'w').write(s)
print('inserted', len(used), '| unused notes:', sorted(set(shots) - used))
